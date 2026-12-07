"""Compact full-sample scatter with a clearly highlighted 14/42 subgroup.

X is always the reported sleep duration. Vertical packing is confined to
the original frequency category. It prevents marker overlap using physical
marker dimensions; no continuous measurement or response code is changed.
"""
from pathlib import Path
import os,sys,json,hashlib
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT.parents[1]/'outputs/sleep_reanalysis_20261128/python_lib'))
os.environ['MPLCONFIGDIR']=str(ROOT/'validation/matplotlib')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle
from matplotlib.legend_handler import HandlerTuple
import numpy as np
import pandas as pd
from PIL import Image
from statsmodels.stats.proportion import proportion_confint

BLUE='#355C7D';PALE_BLUE='#D7E4EB';PALE_EDGE='#66869B'
GREY='#6F8291';INK='#27343E';MUTED='#66747E'
plt.rcParams.update({'font.family':'Arial','font.size':13.5,'text.color':INK,
    'axes.labelcolor':INK,'xtick.color':INK,'ytick.color':INK,'axes.labelsize':13.5,
    'xtick.labelsize':13.5,'ytick.labelsize':13.5,'axes.edgecolor':MUTED,'axes.linewidth':.6,
    'svg.fonttype':'none','pdf.fonttype':42,'axes.unicode_minus':False})
d=pd.read_csv(ROOT/'inputs/own62.csv').sort_values('respondent_id').copy()
old=pd.read_csv(ROOT/'inputs/reference_scatter_values.csv').set_index('respondent_id')
assert len(d)==62 and d.respondent_id.is_unique
for col in ['sleep_hours','quality_bad','sleepy_ord']:
    np.testing.assert_allclose(d.set_index('respondent_id')[col],old[col].sort_index())
d['cohort']=d.sleep_hours.ge(7)&d.quality_bad.le(1)
d['weekly']=d.sleepy_ord.ge(2)
d['focus']=d.cohort&d.weekly
d['visual_group']=np.where(d.focus,'Highlighted weekly',np.where(d.cohort,'Other in cohort','Other respondents'))
assert [int(d.focus.sum()),int((d.cohort&~d.weekly).sum()),int((~d.cohort).sum())]==[14,28,20]
assert set(d.loc[d.focus,'respondent_id'])==set(old.loc[old.highlighted].index)

FIGSIZE=(7.2,2.75)
AXPOS=(.17,.22,.80,.66)
XLIM=(4.85,10.18);YLIM=(-.44,3.44)
xscale=FIGSIZE[0]*72*AXPOS[2]/(XLIM[1]-XLIM[0])
yscale=FIGSIZE[1]*72*AXPOS[3]/(YLIM[1]-YLIM[0])
d['marker_size']=np.where(d.focus,31.,np.where(d.cohort,10.,10.))
d['marker_linewidth']=np.where(d.focus,.60,np.where(d.cohort,.50,.90))
d['radius_pt']=(np.sqrt(d.marker_size)+d.marker_linewidth)/2
d['display_y']=d.sleepy_ord.astype(float)

GAP=.30
def pack_cluster(indices):
    placed=[]
    for idx in indices:
        row=d.loc[idx];xp=float(row.sleep_hours*xscale);rad=float(row.radius_pt)
        candidates=[0.]
        for _,px,py,pr in placed:
            reach=rad+pr+GAP;dx=abs(xp-px)
            if dx<reach:
                dy=np.sqrt(max(0,reach*reach-dx*dx))+.005
                candidates.extend([py-dy,py+dy])
        chosen=None
        for yp in sorted(candidates,key=lambda v:(abs(v),v)):
            if all(np.hypot(xp-px,yp-py)>=rad+pr+GAP-1e-8 for _,px,py,pr in placed):
                chosen=yp;break
        assert chosen is not None
        placed.append((idx,xp,float(chosen),rad))
    low=min(y-r for _,x,y,r in placed);high=max(y+r for _,x,y,r in placed)
    shift=(low+high)/2
    assert (high-low)/2 < .49*yscale,(high-low,yscale)
    for idx,x,y,r in placed:
        d.loc[idx,'display_y']=float(d.loc[idx,'sleepy_ord'])+(y-shift)/yscale

for category,g in d.groupby('sleepy_ord',sort=True):
    # Connected intervals detect both exact ties and nearby measured x values.
    g=g.sort_values(['sleep_hours','respondent_id'])
    cluster=[];right=-np.inf
    for idx,row in g.iterrows():
        x=float(row.sleep_hours*xscale);left=x-row.radius_pt-GAP/2
        if cluster and left>right:
            pack_cluster(cluster);cluster=[];right=-np.inf
        cluster.append(idx);right=max(right,x+row.radius_pt+GAP/2)
    if cluster:pack_cluster(cluster)

# Meaningful layout checks: every glyph stays in its category and avoids overlaps.
extent=abs(d.display_y-d.sleepy_ord)+d.radius_pt/yscale
assert extent.max()<.49
assert ((d.display_y>1.5)==d.weekly).all()
clearances=[]
records=d.to_dict('records')
for i,u in enumerate(records):
    for v in records[i+1:]:
        dx=(u['sleep_hours']-v['sleep_hours'])*xscale
        dy=(u['display_y']-v['display_y'])*yscale
        clearance=np.hypot(dx,dy)-u['radius_pt']-v['radius_pt']
        clearances.append(float(clearance))
assert min(clearances)>=GAP-1e-7

fig=plt.figure(figsize=FIGSIZE,facecolor='none')
ax=fig.add_axes(AXPOS,facecolor='none')
ax.set(xlim=XLIM,ylim=YLIM,xticks=[5,6,7,8,9,10],yticks=[0,1,2,3],
       yticklabels=['Never','<1/week','1-2/week','≥3/week'])
for side in ['top','right']:ax.spines[side].set_visible(False)
ax.spines['left'].set_color('#C4CCD2');ax.spines['left'].set_linewidth(.45)
ax.tick_params(axis='both',length=2.5,width=.5,pad=4)
ax.add_patch(Rectangle((7,1.5),XLIM[1]-7,YLIM[1]-1.5,
                       facecolor='#537F99',alpha=.05,edgecolor='none',zorder=0))
ax.axvline(7,color='#9BA7B0',lw=.65,ls=(0,(3,3)),zorder=1)
ax.axhline(1.5,color='#9BA7B0',lw=.65,ls=(0,(3,3)),zorder=1)
for group,face,edge,z in [('Other respondents','none',GREY,2),
                          ('Other in cohort',PALE_BLUE,PALE_EDGE,3),
                          ('Highlighted weekly',BLUE,INK,4)]:
    g=d.loc[d.visual_group.eq(group)]
    points=ax.scatter(g.sleep_hours,g.display_y,s=g.marker_size,facecolors=face,
                       edgecolors=edge,linewidths=g.marker_linewidth,zorder=z)
    np.testing.assert_allclose(np.asarray(points.get_offsets())[:,0],g.sleep_hours)
    np.testing.assert_allclose(np.asarray(points.get_offsets())[:,1],g.display_y)

# A short reading cue directs attention to the highlighted respondents. The
# fraction, percentage and interval remain in the caption rather than the plot.
cue=ax.annotate('Good sleep,\nstill sleepy',xy=(8.20,2.12),xytext=(9.12,2.35),
    ha='center',va='center',size=14,weight='bold',color=BLUE,linespacing=1.1,
    arrowprops=dict(arrowstyle='-',color=BLUE,lw=.75,shrinkA=4,shrinkB=3))
cue.set_gid('sleepiness_callout');cue.arrow_patch.set_gid('sleepiness_callout_leader')
fig.text(.025,.52,'Daytime sleepiness',rotation=90,ha='center',va='center',size=13.5,weight='bold')
fig.text(.57,.062,'Reported sleep duration (h)',ha='center',va='center',size=13.5,weight='bold')
fig.text(.17,.95,'n = 62',ha='left',va='center',size=13.5)
cohort_handle=(Line2D([],[],ls='none',marker='o',ms=3.6,mfc=PALE_BLUE,mec=PALE_EDGE,mew=.35),
               Line2D([],[],ls='none',marker='o',ms=4.6,mfc=BLUE,mec=INK,mew=.5))
other_handle=Line2D([],[],ls='none',marker='o',ms=3.6,mfc='none',mec=GREY,mew=.7)
fig.legend(handles=[cohort_handle,other_handle],
           labels=['≥7 h and good sleep quality','Other respondents'],
           handler_map={tuple:HandlerTuple(ndivide=None,pad=.25)},
           loc='center right',bbox_to_anchor=(.985,.95),ncol=2,frameon=False,fontsize=13,
           handlelength=1.65,handletextpad=.5,columnspacing=1.1,borderaxespad=0)

fig.canvas.draw();renderer=fig.canvas.get_renderer();w,h=fig.canvas.get_width_height()
for t in fig.findobj(match=matplotlib.text.Text):
    if t.get_visible() and t.get_text():
        b=t.get_window_extent(renderer)
        assert b.x0>=-.5 and b.y0>=-.5 and b.x1<=w+.5 and b.y1<=h+.5,t.get_text()
assert len(ax.texts)==1
cue_box=cue.get_window_extent(renderer)
for _,row in d.iterrows():
    x,y=ax.transData.transform([row.sleep_hours,row.display_y]);r=row.radius_pt*fig.dpi/72
    assert not (cue_box.x0-r<=x<=cue_box.x1+r and cue_box.y0-r<=y<=cue_box.y1+r)

stem='Figure_4_Focused_Scatter'
for ext in ['svg','pdf','png']:
    fig.savefig(ROOT/f'figures/{stem}_transparent.{ext}',dpi=600,transparent=True,
                facecolor='none',edgecolor='none')
svg_path=ROOT/f'figures/{stem}_transparent.svg'
svg_path.write_text('\n'.join(line.rstrip() for line in svg_path.read_text().splitlines())+'\n')
fig.savefig(ROOT/f'figures/{stem}_preview.png',dpi=180,facecolor='white')
fig.savefig(ROOT/f'validation/{stem}_background.png',dpi=150,facecolor='#EDF4FA')
plt.close(fig)
im=Image.open(ROOT/f'figures/{stem}_transparent.png')
assert im.mode=='RGBA' and im.getchannel('A').getextrema()==(0,255)
assert im.getpixel((0,0))[3]==0
d[['respondent_id','sleep_hours','quality_bad','sleepy_ord','cohort','weekly','focus',
   'visual_group','display_y','marker_size','marker_linewidth','radius_pt']].to_csv(
    ROOT/'tables/Figure_4_Observed_Values.csv',index=False)
props=[]
for label,mask in [('All respondents',pd.Series(True,index=d.index)),
                   ('Good quality',d.quality_bad.le(1)),('>=7 h and good quality',d.cohort)]:
    n=int(mask.sum());k=int((mask&d.weekly).sum());lo,hi=proportion_confint(k,n,method='wilson')
    props.append(dict(group=label,n=n,k=k,proportion=k/n,ci_low=lo,ci_high=hi,CI_method='Wilson 95%'))
pd.DataFrame(props).to_csv(ROOT/'tables/Figure_4_Proportions.csv',index=False)
a=pd.read_csv(ROOT/'inputs/own_results_frozen.csv')
a.loc[a.family.isin(['O2_extended','O7_adjusted'])&a.predictor.isin(['quality_bad','stress'])
      &a.outcome.eq('sleepy_ord')].to_csv(ROOT/'tables/Figure_4_Original_Associations.csv',index=False)
audit=dict(n=62,highlighted=14,other_in_cohort=28,outside_cohort=20,cohort_n=42,
    source_sha256=hashlib.sha256((ROOT/'inputs/own62.csv').read_bytes()).hexdigest(),
    focal_ids_identical_to_previous_scatter=True,all_measured_hours_unchanged=True,
    no_horizontal_jitter=True,only_categorical_display_packing=True,
    all_marker_extents_within_frequency_category=True,
    minimum_marker_clearance_pt=min(clearances),labels_cover_zero_points=True,
    floating_count_annotation_removed=True,subgroup_count_reported_in_caption=True,
    qualitative_annotation='Good sleep, still sleepy',annotation_covers_zero_points=True,
    canvas_inches=FIGSIZE,old_scatter_canvas_inches=[7.2,4.25],
    old_category_spacing_inches=4.25*.655/(3.4-(-.4)),
    new_category_spacing_inches=FIGSIZE[1]*AXPOS[3]/(YLIM[1]-YLIM[0]),
    transparent_background=True,no_new_hypothesis_tests=True)
(ROOT/'validation/figure_4_checks.json').write_text(json.dumps(audit,indent=2))
print(json.dumps(audit,indent=2))
