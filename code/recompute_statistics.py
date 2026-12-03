"""Recompute the survey statistics used in the poster.

Original functions and RNG order retained from the 28/30 Nov analyses.
The input is the de-identified, previously validated 62-row survey table.
The script writes only validation/recomputed/ and never changes frozen results.
"""
from pathlib import Path
import sys,os,json,warnings
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT.parents[1]/'outputs/sleep_reanalysis_20261128/python_lib'))
import numpy as np,pandas as pd
from scipy import stats
import statsmodels.formula.api as smf
from statsmodels.stats.multitest import multipletests
from statsmodels.stats.proportion import proportion_confint
OUT=ROOT/'validation/recomputed';OUT.mkdir(parents=True,exist_ok=True)
rng=np.random.default_rng(20261128)
RESULTS=[];MODELS=[];SUM={}
def boot_corr(x,y,cluster=None,B=2000):
    x=np.asarray(x,float);y=np.asarray(y,float);out=[]
    if cluster is not None:
        groups=[np.where(np.asarray(cluster)==k)[0] for k in pd.unique(cluster)]
    for _ in range(B):
        idx=rng.integers(0,len(x),len(x)) if cluster is None else np.concatenate([groups[j] for j in rng.integers(0,len(groups),len(groups))])
        if np.std(x[idx]) and np.std(y[idx]):out.append(stats.spearmanr(x[idx],y[idx]).statistic)
    return np.quantile(out,[.025,.975]) if out else [np.nan,np.nan]
def corr(ds,d,x,y,fam,label='',permutation=False,B=2000):
    z=d[[x,y]].dropna(); n=len(z)
    if n<4 or z[x].nunique()<2 or z[y].nunique()<2:return
    r,p=stats.spearmanr(z[x],z[y]); lo,hi=boot_corr(z[x],z[y],B=B)
    if permutation:
        a=stats.rankdata(z[x]);b=stats.rankdata(z[y]);a=(a-a.mean())/np.linalg.norm(a-a.mean());b=(b-b.mean())/np.linalg.norm(b-b.mean())
        perm=np.array([a@rng.permutation(b) for _ in range(9999)]);p=(1+(abs(perm)>=abs(r)-1e-12).sum())/10000
    RESULTS.append(dict(dataset=ds,family=fam,analysis=label or 'Spearman',outcome=y,predictor=x,estimate=r,ci_low=lo,ci_high=hi,p=p,n=n,n_groups=np.nan,effect='Spearman rho',method='paired percentile bootstrap 2000; '+('permutation 9999' if permutation else 'asymptotic two-sided p')))
def add_model(ds,d,formula,label,fam,cluster=None,mixed=False):
    caught=[]
    with warnings.catch_warnings(record=True) as ws:
        warnings.simplefilter('always')
        if mixed:
            model=smf.mixedlm(formula,d,groups=d['user_id']);fit=model.fit(reml=False,method='powell',maxiter=500,disp=False)
            pars=fit.fe_params;ci=fit.conf_int();p=fit.pvalues
        else:
            fit=smf.ols(formula,d).fit(cov_type='cluster',cov_kwds={'groups':d[cluster]}) if cluster else smf.ols(formula,d).fit(cov_type='HC3')
            pars=fit.params;ci=fit.conf_int();p=fit.pvalues
        caught=[str(w.message) for w in ws]
    MODELS.append(dict(dataset=ds,model=label,formula=formula,n=int(fit.nobs),n_groups=d.user_id.nunique() if 'user_id'in d else None,converged=getattr(fit,'converged',True),warnings='; '.join(caught),aic=float(fit.aic),r2=float(fit.rsquared) if hasattr(fit,'rsquared') else None))
    for term,val in pars.items():
        if term=='Intercept' or term.startswith('C(study_day)') or term.startswith('C(user_id)'):continue
        RESULTS.append(dict(dataset=ds,family=fam,analysis=label,outcome=formula.split('~')[0].strip(),predictor=term,estimate=float(val),ci_low=float(ci.loc[term,0]),ci_high=float(ci.loc[term,1]),p=float(p[term]),n=int(fit.nobs),n_groups=d.user_id.nunique() if 'user_id'in d else np.nan,effect='unstandardized b',method='ML random intercept Wald z' if mixed else 'OLS HC3' if not cluster else 'OLS cluster sandwich by person'))
    return fit
def cliff(a,b):return float((2*stats.mannwhitneyu(a,b,alternative='two-sided').statistic)/(len(a)*len(b))-1)
def mw(ds,d,value,group,fam,label):
    z=d[[value,group]].dropna();a=z.loc[z[group]==1,value].to_numpy();b=z.loc[z[group]==0,value].to_numpy()
    if len(a)<3 or len(b)<3:return
    delta=cliff(a,b);boots=[cliff(rng.choice(a,len(a)),rng.choice(b,len(b))) for _ in range(2000)]
    lo,hi=np.quantile(boots,[.025,.975]);p=stats.mannwhitneyu(a,b,alternative='two-sided',method='asymptotic').pvalue
    RESULTS.append(dict(dataset=ds,family=fam,analysis=label,outcome=value,predictor=group,estimate=delta,ci_low=lo,ci_high=hi,p=p,n=len(z),n_groups=2,effect='Cliff delta (group1-group0)',method=f'Mann-Whitney; bootstrap 2000; n1={len(a)}, n0={len(b)}'))
def kruskal(ds,d,value,group,fam,label):
    z=d[[value,group]].dropna();gs=[g[value].to_numpy() for _,g in z.groupby(group) if len(g)>0]
    h,p=stats.kruskal(*gs);k=len(gs);eps=max(0,(h-k+1)/(len(z)-k))
    boots=[]
    for _ in range(1000):
        bs=[rng.choice(a,len(a)) for a in gs]
        try:boots.append(max(0,(stats.kruskal(*bs).statistic-k+1)/(len(z)-k)))
        except ValueError:pass
    lo,hi=np.quantile(boots,[.025,.975])
    RESULTS.append(dict(dataset=ds,family=fam,analysis=label,outcome=value,predictor=group,estimate=eps,ci_low=lo,ci_high=hi,p=p,n=len(z),n_groups=k,effect='rank epsilon squared',method=f'Kruskal-Wallis H={h:.6f}; within-group percentile bootstrap 1000'))

d=pd.read_csv(ROOT/'inputs/own62.csv');ds='own62'
assert len(d)==62 and d.respondent_id.is_unique
for x in ['daily_min','prebed_min','postbed_min']:corr(ds,d,x,'quality_bad','O1_phone_quality',permutation=True)
pairs=[(x,y) for x in ['daily_min','prebed_min','postbed_min','stress','latework_ord','caffeine_ord','activity_count'] for y in ['sleep_hours','sleepy_ord']]
pairs += [('stress','quality_bad'),('latency_min','quality_bad'),('awaken_ord','quality_bad'),('sleep_hours','quality_bad'),('activity_count','postbed_min'),('activity_count','daily_min'),('quality_bad','sleepy_ord'),('bedtime_from18_min','sleep_hours'),('bedtime_from18_min','sleepy_ord')]
for x,y in pairs:corr(ds,d,x,y,'O2_extended',permutation=True)
for x in ['social','video','game','work','read']:
    for y in ['postbed_min','quality_bad']:mw(ds,d,y,x,'O3_activities','activity vs nonactivity')
for x in ['daily_min','prebed_min','postbed_min']:kruskal(ds,d,x,'stage','O4_stage_global','study-stage comparison')
stages=['Undergraduate','Master','Doctoral']
for i,a in enumerate(stages):
    for b in stages[i+1:]:
        sub=d[d.stage.isin([a,b])].copy();sub['group']=(sub.stage==a).astype(int)
        for x in ['daily_min','prebed_min','postbed_min']:mw(ds,sub,x,'group','O5_stage_pairwise',a+' vs '+b)
for stage,z in d.groupby('stage'):
    for x in ['daily_min','prebed_min','postbed_min']:corr(ds,z,x,'quality_bad','O6_stage_correlations',label=stage,permutation=True)
d['postbed_h']=d.postbed_min/60;d['prebed_h']=d.prebed_min/60;d['daily_h']=d.daily_min/60
for y in ['quality_bad','sleepy_ord']:
    add_model(ds,d,f'{y} ~ postbed_h + stress + caffeine_ord + latework_ord + C(stage)','adjusted '+y,'O7_adjusted')
fit=add_model(ds,d,'quality_bad ~ postbed_h*C(stage) + stress + caffeine_ord + latework_ord','stage interaction','O8_interaction_coefficients')
terms=[x for x in fit.params.index if ':'in x]
w=np.zeros((len(terms),len(fit.params)))
for j,t in enumerate(terms):w[j,list(fit.params.index).index(t)]=1
wt=fit.wald_test(w,scalar=True);SUM['own_interaction']={'wald':float(wt.statistic),'p':float(wt.pvalue),'df':len(terms),'n':62}

NEW=[];RNG=np.random.default_rng(20261130)
def rho(x,y): return float(stats.spearmanr(x,y).statistic)
def boot(x,y,controls=None,B=5000):
    x=np.asarray(x,float);y=np.asarray(y,float)
    out=[]
    for _ in range(B):
        j=RNG.integers(len(x),size=len(x))
        if controls is None:
            if np.std(x[j]) and np.std(y[j]):out.append(rho(x[j],y[j]))
        else:
            out.append(partial(x[j],y[j],np.asarray(controls)[j]))
    return np.quantile(np.asarray(out)[np.isfinite(out)],[.025,.975])
def partial(x,y,c):
    c=np.asarray(c);c=c[:,None] if c.ndim==1 else c
    X=np.column_stack([np.ones(len(x)),stats.rankdata(c,axis=0)])
    a=stats.rankdata(x);b=stats.rankdata(y)
    a=a-X@np.linalg.lstsq(X,a,rcond=None)[0]
    b=b-X@np.linalg.lstsq(X,b,rcond=None)[0]
    return float(np.corrcoef(a,b)[0,1])
def pcorr(d,x,y,family,label,controls=None):
    cols=[x,y]+(controls or []); z=d[cols].dropna();a=z[x].to_numpy();b=z[y].to_numpy()
    if controls:
        c=z[controls].to_numpy();r=partial(a,b,c)
        X=np.column_stack([np.ones(len(z)),stats.rankdata(c,axis=0)])
        ar=stats.rankdata(a);br=stats.rankdata(b)
        ar=ar-X@np.linalg.lstsq(X,ar,rcond=None)[0]
        br=br-X@np.linalg.lstsq(X,br,rcond=None)[0]
        # Freedman-Lane residual permutation on rank residuals. Exploratory.
        # Freedman-Lane: residualize each permuted reduced-model residual again.
        projection=X@np.linalg.pinv(X);perm=[]
        for _ in range(19999):
            bp=RNG.permutation(br);bp=bp-projection@bp
            perm.append(ar@bp/(np.linalg.norm(ar)*np.linalg.norm(bp)))
        perm=np.asarray(perm)
        p=(1+np.sum(np.abs(perm)>=abs(r)-1e-12))/20000
        lo,hi=boot(a,b,c)
    else:
        r=rho(a,b);ar=stats.rankdata(a);br=stats.rankdata(b)
        ar=(ar-ar.mean())/np.linalg.norm(ar-ar.mean());br=(br-br.mean())/np.linalg.norm(br-br.mean())
        perm=np.array([ar@RNG.permutation(br) for _ in range(19999)])
        p=(1+np.sum(np.abs(perm)>=abs(r)-1e-12))/20000
        lo,hi=boot(a,b)
    row=dict(dataset='own62',family=family,analysis=label,predictor=x,outcome=y,estimate=r,ci_low=lo,ci_high=hi,p=p,n=len(z),n_groups=np.nan,effect='partial Spearman rho' if controls else 'Spearman rho',method='5000 paired bootstrap; 19999 '+('rank residual permutations' if controls else 'permutations'),controls=', '.join(controls or []))
    NEW.append(row);return row

own=d.copy()
own['discrepancy_min']=-own.budget_gap_min
pcorr(own,'discrepancy_min','quality_bad','B1_budget','D vs poorer quality')
pcorr(own,'discrepancy_min','sleep_hours','B1_budget','D vs sleep duration')
pcorr(own,'discrepancy_min','postbed_min','B1_budget','D vs post-bed phone')
pcorr(own,'discrepancy_min','latency_min','B1_budget','D vs latency')
pcorr(own,'discrepancy_min','quality_bad','B1_budget','D vs quality controlling sleep',['sleep_hours'])
pcorr(own,'discrepancy_min','quality_bad','B1_budget','D vs quality controlling sleep and phone',['sleep_hours','postbed_min'])
t=stats.ttest_1samp(own.discrepancy_min,0);sem=stats.sem(own.discrepancy_min);lo,hi=stats.t.interval(.95,61,loc=own.discrepancy_min.mean(),scale=sem)
NEW.append(dict(dataset='own62',family='B1_budget',analysis='Mean discrepancy',predictor='intercept',outcome='discrepancy_min',estimate=own.discrepancy_min.mean(),ci_low=lo,ci_high=hi,p=t.pvalue,n=62,effect='mean minutes',method='one-sample t; 95% t CI'))


recomputed=pd.DataFrame(RESULTS+NEW)
for family,idx in recomputed.groupby('family').groups.items():
    recomputed.loc[idx,'q_bh']=multipletests(recomputed.loc[idx,'p'],method='fdr_bh')[1]
frozen=pd.read_csv(ROOT/'inputs/own_results_frozen.csv')
keys=['family','analysis','predictor','outcome']
z=recomputed.merge(frozen,on=keys,suffixes=('_new','_frozen'),validate='one_to_one')
assert len(z)==len(recomputed),(len(z),len(recomputed))
metrics=['estimate','ci_low','ci_high','p','q_bh','n']
errors={}
for col in metrics:
    a=z[col+'_new'].to_numpy(float);b=z[col+'_frozen'].to_numpy(float)
    errors[col]=float(np.nanmax(np.abs(a-b)))
    np.testing.assert_allclose(a,b,rtol=1e-9,atol=1e-10,equal_nan=True,err_msg=col)
i=frozen.loc[frozen.family.eq('I1_omnibus')].iloc[0]
np.testing.assert_allclose([SUM['own_interaction']['wald'],SUM['own_interaction']['p']],[i.estimate,i.p],atol=1e-10)
mask=d.sleep_hours.ge(7)&d.quality_bad.le(1);n=int(mask.sum());k=int((mask&d.sleepy_ord.ge(2)).sum())
assert (k,n)==(14,42)
lo,hi=proportion_confint(k,n,method='wilson')
recomputed.to_csv(OUT/'survey_statistics.csv',index=False)
audit=dict(rows_verified=len(z),families=sorted(recomputed.family.unique()),
    maximum_absolute_difference=errors,interaction=SUM['own_interaction'],
    highlighted_proportion=dict(k=k,n=n,value=k/n,ci_low=lo,ci_high=hi),
    original_seeds=[20261128,20261130],frozen_results_unchanged=True)
(OUT/'exact_reproduction.json').write_text(json.dumps(audit,indent=2))
print(json.dumps(audit,indent=2))
