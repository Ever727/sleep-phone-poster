"""Survey-only, compact scientific figures. All 62 respondents are retained."""
from pathlib import Path
import hashlib, json, os, sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT.parents[1]/'outputs/sleep_reanalysis_20261128/python_lib'))
os.environ['MPLCONFIGDIR']=str(ROOT/'validation/matplotlib')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Patch, Rectangle, PathPatch
from matplotlib.textpath import TextPath
from matplotlib.transforms import Affine2D
from matplotlib.colors import LinearSegmentedColormap, Normalize
from matplotlib.colorbar import ColorbarBase
from matplotlib.cbook import boxplot_stats
import numpy as np
import pandas as pd
from PIL import Image
from scipy.stats import spearmanr
from statsmodels.stats.multitest import multipletests
from statsmodels.stats.proportion import proportion_confint

BLUE='#537F99'; DEEP_BLUE='#355C7D'; GREY='#E4E8EC'; GREY_POINT='#84929C'
WARM='#C29B87'; DEEP_WARM='#9C5A4D'; INK='#27343E'; MUTED='#66747E'; LINE='#46515A'
PALETTE=dict(primary=BLUE,reference=GREY,very_good=DEEP_BLUE,fairly_good=BLUE,
             fairly_poor=WARM,very_poor=DEEP_WARM,ink=INK,outline=LINE)
(ROOT/'code/palette.json').write_text(json.dumps(PALETTE,indent=2))
plt.rcParams.update({'font.family':'Arial','font.size':13.5,'text.color':INK,
    'axes.labelcolor':INK,'xtick.color':INK,'ytick.color':INK,'axes.labelsize':13.5,
    'xtick.labelsize':13.5,'ytick.labelsize':13.5,'axes.edgecolor':LINE,'axes.linewidth':.65,
    'svg.fonttype':'none','pdf.fonttype':42,'axes.unicode_minus':False,'mathtext.fontset':'cm'})
d=pd.read_csv(ROOT/'inputs/own62.csv')
results=pd.read_csv(ROOT/'inputs/own_results_frozen.csv')
a=results
assert len(d)==62 and d.respondent_id.is_unique
assert set(results.dataset)=={'own62'}
for family in ['B1_budget','O1_phone_quality','O2_extended','O3_activities',
               'O4_stage_global','O6_stage_correlations','O7_adjusted']:
    r=results.loc[results.family.eq(family)]
    np.testing.assert_allclose(multipletests(r.p,method='fdr_bh')[1],r.q_bh)

def check_bounds(fig):
    fig.canvas.draw(); renderer=fig.canvas.get_renderer(); w,h=fig.canvas.get_width_height()
    for t in fig.findobj(match=matplotlib.text.Text):
        if t.get_visible() and t.get_text():
            b=t.get_window_extent(renderer)
            assert b.x0>=-.5 and b.y0>=-.5 and b.x1<=w+.5 and b.y1<=h+.5,t.get_text()
    return renderer

def save(fig,name):
    check_bounds(fig)
    for ext in ['svg','pdf','png']:
        fig.savefig(ROOT/f'figures/{name}_transparent.{ext}',dpi=600,transparent=True,
                    facecolor='none',edgecolor='none')
    svg_path=ROOT/f'figures/{name}_transparent.svg'
    svg_path.write_text('\n'.join(line.rstrip() for line in svg_path.read_text().splitlines())+'\n')
    fig.savefig(ROOT/f'figures/{name}_preview.png',dpi=180,facecolor='white')
    fig.savefig(ROOT/f'validation/{name}_background.png',dpi=110,facecolor='#EDF4FA')
    plt.close(fig)
    im=Image.open(ROOT/f'figures/{name}_transparent.png')
    assert im.mode=='RGBA' and im.getchannel('A').getextrema()==(0,255)
    assert im.getpixel((0,0))[3]==0

# 1. Accepted participant-bar form; tighten margins and put the legend above.
gap=d.sleep_min+d.latency_min+d.postbed_min-d.time_in_bed_min
np.testing.assert_allclose(gap,d.discrepancy_min)
ordered=d.assign(gap_minutes=gap).sort_values(['gap_minutes','respondent_id'])
assert [(gap>0).sum(),(gap<0).sum(),(gap==0).sum()]==[45,16,1]
fig=plt.figure(figsize=(7.2,2.75),facecolor='none')
ax=fig.add_axes([.115,.14,.865,.635],facecolor='none')
colors=[DEEP_BLUE,BLUE,WARM,DEEP_WARM]
bars=ax.bar(np.arange(62),ordered.gap_minutes,width=.88,
            color=[colors[int(q)] for q in ordered.quality_bad],edgecolor='none',zorder=3)
ax.axhline(0,color=INK,lw=1,zorder=4)
z=int(np.flatnonzero(ordered.gap_minutes.to_numpy()==0)[0])
ax.plot(z,0,'o',mfc='none',mec=colors[int(ordered.quality_bad.iloc[z])],mew=1,ms=3.7,zorder=5)
ax.set(xlim=(-.8,61.8),ylim=(-165,255),xticks=[],yticks=[-120,-60,0,60,120,180,240],
       xlabel=r'Respondents, ordered by $D$',ylabel=r'Difference, $D$ (min)')
ax.xaxis.label.set_weight('bold');ax.yaxis.label.set_weight('bold')
ax.xaxis.labelpad=3;ax.yaxis.labelpad=7
ax.xaxis.label.set_size(14.5);ax.yaxis.label.set_size(14.5)
# Outline only these mixed text/math labels in SVG so the native PowerPoint
# conversion preserves the Computer Modern D without a math-font dependency.
def outline_math_label(label,gid):
    label.set_gid(gid)
    original_draw=label.draw
    def draw(renderer):
        with matplotlib.rc_context({'svg.fonttype':'path'}):
            return original_draw(renderer)
    label.draw=draw
outline_math_label(ax.xaxis.label,'xaxis_math_D')
outline_math_label(ax.yaxis.label,'yaxis_math_D')
for s in ['top','right','bottom']:ax.spines[s].set_visible(False)
ax.spines['left'].set_color('#AFBBC3');ax.spines['left'].set_linewidth(.5)
ax.tick_params(axis='y',length=3,width=.5)
fig.text(.115,.935,'Sleep quality',size=13,color=INK,va='center',weight='bold')
# Computer Modern math is emitted as vector outlines, preserving italic symbols
# and roman subscripts in both the independent figure and the editable poster.
formula=TextPath((0,0),r'$D = S_{\mathrm{reported}} - S_{\mathrm{calculated}}$',size=16,usetex=False)
fb=formula.get_extents()
ft=Affine2D().translate(.55*7.2*72-fb.x0-fb.width/2,.825*2.75*72-fb.y0-fb.height/2).scale(1/72)+fig.dpi_scale_trans
formula_patch=PathPatch(formula,transform=ft,facecolor=INK,edgecolor='none',clip_on=False)
formula_patch.set_gid('time_difference_equation');fig.add_artist(formula_patch)
quality_legend=fig.legend(handles=[Patch(facecolor=c,edgecolor='none',label=l) for c,l in zip(colors,
    ['Very good','Fairly good','Fairly poor','Very poor'])],loc='center left',
    bbox_to_anchor=(.295,.935),ncol=4,frameon=False,fontsize=13,handlelength=.8,
    handletextpad=.35,columnspacing=.8,borderaxespad=0)
np.testing.assert_allclose([x.get_height() for x in bars],ordered.gap_minutes)
renderer=check_bounds(fig)
formula_bounds=formula_patch.get_window_extent(renderer)
legend_bounds=quality_legend.get_window_extent(renderer)
assert ax.get_window_extent(renderer).y1<formula_bounds.y0
assert formula_bounds.y1<legend_bounds.y0
assert formula_bounds.x0>0 and formula_bounds.x1<fig.bbox.width
(ROOT/'validation/figure_1_layout.json').write_text(json.dumps({
    'order_top_to_bottom':['sleep-quality legend','difference equation','participant bars','x-axis title'],
    'formula_bounds_px':list(formula_bounds.extents),
    'legend_bounds_px':list(legend_bounds.extents),
    'axes_bounds_px':list(ax.get_window_extent(renderer).extents),
    'axis_title_size_pt':14.5,'equation_size_pt':16,'xaxis_label_pad_pt':3,
    'axis_variable_style':'Computer Modern mathematical italic D; vector SVG labels',
    'data_heights_verified':62},indent=2))
save(fig,'Figure_1_Time_Budget')
ordered[['respondent_id','gap_minutes','quality_bad']].to_csv(ROOT/'tables/Figure_1_Values.csv',index=False)
results.loc[results.family.eq('B1_budget')].to_csv(ROOT/'tables/Figure_1_Statistics.csv',index=False)
quality_summary=[]
for label,mask in [('Very/fairly good',d.quality_bad.le(1)),('Fairly/very poor',d.quality_bad.ge(2))]:
    n=int(mask.sum());k=int((mask&gap.gt(0)).sum())
    quality_summary.append(dict(quality_group=label,n=n,positive_D=k,proportion_positive_D=k/n))
assert [(r['positive_D'],r['n']) for r in quality_summary]==[(36,46),(9,16)]
pd.DataFrame(quality_summary).to_csv(ROOT/'tables/Figure_1_Positive_D_by_Quality.csv',index=False)

# A scoped redraw avoids rewriting already accepted figures and statistics.
if '--figure-1-only' in sys.argv:
    raise SystemExit(0)

# 2. Five activity rows, all observed points; new range contains every survey value.
points=pd.read_csv(ROOT/'inputs/activity_display_values.csv')
summaries=pd.read_csv(ROOT/'inputs/activity_group_descriptives.csv')
assert len(points)==310 and len(summaries)==10
assert points.minutes.max()==240
fig=plt.figure(figsize=(7.2,2.75),facecolor='none')
ax=fig.add_axes([.34,.22,.635,.66],facecolor='none')
ax.set(xlim=(0,252),ylim=(.12,4.48),yticks=[],xticks=[0,60,120,180,240],
       xlabel='Phone time in bed (min)')
ax.xaxis.label.set_weight('bold')
ax.xaxis.labelpad=8
for s in ['top','right','left']:ax.spines[s].set_visible(False)
ax.tick_params(axis='x',length=3,width=.65)
fig.legend(handles=[Patch(facecolor=matplotlib.colors.to_rgba(BLUE,.48),edgecolor=LINE,lw=.7,
                          label='Selected activity'),
                    Patch(facecolor=GREY,edgecolor=LINE,lw=.7,label='Not selected')],
           loc='center',bbox_to_anchor=(.65,.920),ncol=2,frameon=False,fontsize=13.5,
           handlelength=1.1,handletextpad=.5,columnspacing=1.3)
row_labels=[]; n_labels=[]; sizes=[]
for activity,label,y in [('video','Video',4),('work','Study/work',3.15),
                         ('read','Read/browse',2.3),('social','Socialize/chat',1.45),
                         ('game','Play games',.6)]:
    row_labels.append(fig.text(.018,.22+.66*(y-.12)/4.36,label,ha='left',va='center',size=13.5))
    for present,off in [(1,.155),(0,-.155)]:
        q=points.loc[points.activity.eq(activity)&points.with_activity.eq(present)]
        vals=q.minutes.to_numpy(); ys=q.display_y.to_numpy()-1
        # Each stored point is an actual respondent value, not a generated observation.
        original=d.loc[d[activity].eq(present)].set_index('respondent_id').postbed_min
        np.testing.assert_allclose(q.set_index('unit_id').minutes.sort_index(),original.sort_index())
        b=boxplot_stats(vals,whis=1.5)[0]
        old=summaries.loc[summaries.activity.eq(activity)&summaries.with_activity.eq(present)].iloc[0]
        np.testing.assert_allclose([b['q1'],b['med'],b['q3'],b['whislo'],b['whishi']],
                                   [old.q1_minutes,old.median_minutes,old.q3_minutes,
                                    old.whisker_low_minutes,old.whisker_high_minutes])
        assert np.all(np.abs(ys-y-off)<=.0751)
        ax.bxp([b],positions=[y+off],widths=.225,orientation='horizontal',manage_ticks=False,
               patch_artist=True,showfliers=False,
               boxprops=dict(facecolor=matplotlib.colors.to_rgba(BLUE,.48) if present else GREY,
                             edgecolor=LINE,linewidth=.75),
               whiskerprops=dict(color=LINE,linewidth=.7),capprops=dict(color=LINE,linewidth=.7),
               medianprops=dict(color=INK,linewidth=1.5,zorder=10))
        dots=ax.scatter(vals,ys,s=6.4,color=BLUE if present else GREY_POINT,alpha=.45,
                        edgecolors='none',zorder=3,clip_on=False)
        np.testing.assert_allclose(np.asarray(dots.get_offsets())[:,0],vals)
        n_labels.append(ax.annotate(f'n = {len(q)}',xy=(0,y+off),xytext=(-8,0),
                         textcoords='offset points',ha='right',va='center',fontsize=13.5,
                         color=LINE,annotation_clip=False))
        sizes.append(len(q))
renderer=check_bounds(fig)
for i,label in enumerate(row_labels):
    for n in n_labels[2*i:2*i+2]:
        assert label.get_window_extent(renderer).x1+5<n.get_window_extent(renderer).x0
save(fig,'Figure_2_Activities')
points.assign(display_y=points.display_y-1).to_csv(ROOT/'tables/Figure_2_Values.csv',index=False)
summaries.to_csv(ROOT/'tables/Figure_2_Descriptives.csv',index=False)
pd.read_csv(ROOT/'inputs/activity_statistics.csv').to_csv(ROOT/'tables/Figure_2_Statistics.csv',index=False)


def luminance(color):
    c=np.asarray(matplotlib.colors.to_rgb(color))
    c=np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
    return float(c@np.array([.2126,.7152,.0722]))

# Figure 3: every overall and stage-window correlation, same theoretical scale.
CMAP=LinearSegmentedColormap.from_list('sleep_correlations',[DEEP_BLUE,'#F7F6F2',WARM],N=257)
NORM=Normalize(vmin=-1,vmax=1)
fig=plt.figure(figsize=(7.2,2.75),facecolor='none')
ax=fig.add_axes([.31,.175,.53,.69],facecolor='none')
ax.set(xlim=(0,3),ylim=(4,0),xticks=[.5,1.5,2.5],yticks=[.5,1.5,2.5,3.5],
       xticklabels=['All day','Before bed','In bed'],
       yticklabels=['overall (n = 62)','undergraduate (n = 12)','master (n = 13)','doctor (n = 37)'])
ax.xaxis.tick_top();ax.tick_params(axis='both',length=0,pad=6,labelsize=13.5)
for spine in ax.spines.values():spine.set_visible(False)
ax.get_yticklabels()[0].set_weight('bold')
for label in ax.get_xticklabels():label.set_weight('bold')
fig.text(.575,.105,'Phone use duration',ha='center',va='center',size=13.5,weight='bold')
fig.text(.31,.005,'Positive ρ = longer phone use with poorer sleep',ha='left',va='bottom',size=11.5)
rows=[]
for i,stage in enumerate([None,'Undergraduate','Master','Doctoral']):
    g=d if stage is None else d.loc[d.stage.eq(stage)]
    for j,window in enumerate(['daily_min','prebed_min','postbed_min']):
        z=results.loc[a.family.eq('O1_phone_quality' if stage is None else 'O6_stage_correlations')
                &a.predictor.eq(window)]
        if stage is not None:z=z.loc[z.analysis.eq(stage)]
        assert len(z)==1
        r=z.iloc[0].to_dict();v=float(r['estimate'])
        np.testing.assert_allclose(spearmanr(g[window],g.quality_bad).statistic,v)
        assert int(r['n'])==len(g)
        color=CMAP(NORM(v))
        rect=Rectangle((j+.006,i+.008),.988,.984,facecolor=color,edgecolor='none')
        ax.add_patch(rect)
        np.testing.assert_allclose(rect.get_facecolor(),color)
        contrast=(luminance(color)+.05)/(luminance(INK)+.05)
        assert contrast>=4.5,contrast
        label='0.00' if abs(v)<.005 else f'{v:+.2f}'
        ax.text(j+.5,i+.5,label,ha='center',va='center',size=15,color=INK,
                weight='bold' if stage is None else 'normal')
        r.update(display_group='Overall' if stage is None else stage,
                 display_window=['Daily','Before bed','After going to bed'][j],display_value=label,
                 scale_min=-1,scale_max=1,color_encodes='Spearman estimate, not significance',
                 text_contrast=contrast)
        rows.append(r)
# A slightly wider seam distinguishes the pooled row from subgroup rows.
ax.axhline(1,color='white',lw=2.6)
cax=fig.add_axes([.878,.175,.023,.69],facecolor='none')
cb=ColorbarBase(cax,cmap=CMAP,norm=NORM,orientation='vertical',ticks=[-1,-.5,0,.5,1])
cb.solids.set_rasterized(False)
cb.solids.set_edgecolor('face')
cb.outline.set_visible(False);cax.tick_params(length=2,width=.5,pad=3,labelsize=13)
cax.set_yticklabels(['-1','-0.5','0','+0.5','+1'])
cax.set_title('Spearman ρ',fontsize=12,pad=6,weight='bold')
assert len(rows)==12 and all(r['q_bh']>.05 for r in rows)
save(fig,'Figure_3_Correlation_Heatmap')
pd.DataFrame(rows).to_csv(ROOT/'tables/Figure_3_Heatmap_Statistics.csv',index=False)
results.loc[a.family.eq('I1_omnibus')].to_csv(ROOT/'tables/Figure_3_Interaction_Test.csv',index=False)

