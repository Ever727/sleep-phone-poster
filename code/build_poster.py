"""Revise the original single-slide poster without resampling its artwork.

A shared layout drives native DrawingML and LaTeX. Original raster crops stay
byte-identical; original header icons are translated, not reconstructed.
"""
from native_utils import *
import hashlib
from PIL import Image
from cartoon_icons import cartoon_icon

ROOT=Path(__file__).resolve().parents[1]
for name in ['analysis','validation','build','exports','latex','delivery','assets']:
    (ROOT/name).mkdir(exist_ok=True,parents=True)
SRC=ROOT/'sources/sleep_phone_poster_editable (1).pptx'
TITLE='Bedtime Smartphone Use and Sleep Quality'
AUTHORS='Huang Chenyu, Qin Tieying, Luo Shichen, Cai Zixi'
BLUE='#355C7D';NAVY='#203B5D';INK='#243B50';LIGHT='#F4F8FC';LINE='#91ADC4'
BODY_FONT='Times New Roman'
SERIF_FONTS={b:ImageFont.truetype(findfont(FontProperties(family=BODY_FONT,weight='bold' if b else 'normal'),fallback_to_default=False),1000) for b in [False,True]}
W,H=900,1200
items=[];geometries=[];header_specs=[];checks=[]

def rich_runs(txt,bold=False):
    return [(part.replace('**',''),True if part.startswith('**') else bold) for part in re.split(r'(\*\*.*?\*\*)',txt) if part]

def styled_runs(txt,bold=False,math_variables=()):
    for phrase,isbold in rich_runs(txt,bold):
        pieces=re.split(r'(\bD\b)',phrase) if 'D' in math_variables else [phrase]
        for piece in pieces:
            if piece:
                ismath=piece in math_variables
                yield piece,False if ismath else isbold,ismath

def width(txt,size,bold):
    return sum(SERIF_FONTS[b].getlength(t) for t,b in rich_runs(txt,bold))/1000*size*25.4/72

def wrap(txt,w,size,bold=True):
    lines=[]
    for paragraph in txt.split('\n'):
        line=''
        for word in paragraph.split():
            candidate=(line+' '+word).strip()
            if line and width(candidate,size,bold)>w*.965:
                lines.append(line);line=word
            else:line=candidate
        lines.append(line)
    return '\n'.join(lines)

def item(name,txt,x,y,w,size=30,bold=False,color=INK,align='l',maxh=None,manual=False,h=None,vcenter=False):
    size=round(size*2)/2
    if not manual:txt=wrap(txt,w,size,bold)
    heights=len(txt.split('\n'))*size*25.4/72*1.12
    actual_h=h if h is not None else heights+2
    assert maxh is None or actual_h<=maxh,(name,actual_h,maxh,txt)
    longest=max(width(line,size,bold) for line in txt.split('\n'))
    assert longest<=w+.2,(name,longest,w,txt)
    assert x>=0 and y>=0 and x+w<=W and y+actual_h<=H
    v=dict(kind='text',name=name,text=txt,x=x,y=y,w=w,h=actual_h,size=size,bold=bold,color=color,align=align,vcenter=vcenter)
    items.append(v);checks.append(dict(name=name,size_pt=size,max_width_mm=longest,box_width_mm=w,height_mm=actual_h))
    return v

def bullets(name,paragraphs,x,y,w,maxh,size=30,gap=5,markers=True):
    indent=9 if markers else 0
    wrapped=[wrap(t,w-indent,size,False) for t in paragraphs]
    lh=size*25.4/72*1.12
    height=sum(len(t.split('\n'))*lh for t in wrapped)+gap*(len(wrapped)-1)+3
    assert height<=maxh,(name,height,maxh,wrapped)
    v=dict(kind='bullets',name=name,paragraphs=wrapped,x=x,y=y,w=w,h=height,size=size,bold=False,color=INK,align='l',gap=gap,indent=indent,markers=markers)
    items.append(v);checks.append(dict(name=name,size_pt=size,native_bullets=len(wrapped) if markers else 0,height_mm=height,max_height_mm=maxh))
    return v

def geom(name,kind,x,y,w,h,fillcolor=None,stroke=BLUE,weight=.7,alpha=1,arrow=False,dash=None,radius=2,path=None):
    geometries.append(dict(name=name,kind=kind,x=x,y=y,w=w,h=h,fill=fillcolor,stroke=stroke,weight=weight,alpha=alpha,arrow=arrow,dash=dash,radius=radius,path=path))

def line(name,x1,y1,x2,y2,color=BLUE,weight=.6,arrow=False):
    assert x2>=x1 and y2>=y1
    geom(name,'line',x1,y1,max(.001,x2-x1),max(.001,y2-y1),stroke=color,weight=weight,arrow=arrow)

def section(prefix,title,cx,cy,size=44):
    tw=width(title,size,True)+2
    # Center the icon-heading pair, with a common optical center on the blue bar.
    total=20+7+tw
    ix=cx-total/2;tx=ix+27
    header_specs.append(dict(prefix=prefix,title=title,icon_x=ix,icon_cy=cy,text_x=tx,text_w=tw,center=[cx,cy]))
    item(title+' heading',title,tx,cy-14,tw,size,True,'#FFFFFF','ctr',manual=True,h=28,vcenter=True)

# Title and identity remain inside the original pillow.
item('Title',TITLE,75,20,750,80,True,NAVY,'ctr',manual=True)
item('Authors',AUTHORS,180,68,540,44,False,NAVY,'ctr',manual=True)
item('Affiliation','Tsinghua University',180,93,540,40,False,NAVY,'ctr',manual=True)
item('Contact','cy-huang22@mails.tsinghua.edu.cn  ·  **Group 1**',180,115,540,32,False,BLUE,'ctr',manual=True)
LOGO=dict(x=700,y=55,w=78)
MASCOTS=[]
def mascot(asset,y,w=None,h=None,x=None,cx=None,role='decoration'):
    with Image.open(ROOT/'assets'/asset) as im:
        iw,ih=im.size
        assert im.mode=='RGBA' and im.getextrema()[3][0]==0
    if w is None:w=h*iw/ih
    if h is None:h=w*ih/iw
    if x is None:x=cx-w/2
    assert x>=0 and y>=0 and x+w<=W and y+h<=H
    MASCOTS.append(dict(asset=asset,x=x,y=y,w=w,h=h,role=role))

mascot('whale_girl_phone.png',x=796,y=82,w=94)
mascot('whale_girl_reader.png',x=49,y=344,h=97)
mascot('whale_girl_sleep.png',x=455,y=822,w=140)
mascot('whale_girl_insight.png',x=809,y=829,h=94,role='insight')
mascot('whale_girl_questionnaire.png',cx=453,y=352,h=66,role='redistributed')
mascot('whale_girl_data.png',x=7,y=133,h=68,role='redistributed')
mascot('whale_girl_analysis.png',x=10,y=846,h=77,role='redistributed')

section('intro','Motivation',180,179)
section('methods','Methods',615,179)
section('results','Results',454,434)
section('discussion','Discussion',308,900)
section('conclusion','Key Insight',748,900)

bullets('Motivation body',[
    '**Background.** Bedtime phone use is linked to **poorer sleep quality** [1]. Its timing and activities may also matter.',
    '**Problem.** For **Tsinghua students**, the role of bedtime phone use in sleep health remains unclear. A focus on duration alone may miss the wider context of daily routines and how students feel during the day.'
],42,203,282,139,size=41,gap=6,markers=False)

# Questionnaire dimensions lead into four explicit analysis topics.
for x,w,h,title in [(374,133,126,'Questionnaire'),(527,333,152,'Research dimensions')]:
    geom('Method stage frame '+title,'roundRect',x,208,w,h,
         None,BLUE,1.05,dash='dash',radius=11)
item('Method step Questionnaire','Questionnaire',380,210,90,38,True,NAVY,'ctr',manual=True,h=20,vcenter=True)
item('Method questionnaire sample size','n = 62',473,210,29,26,True,NAVY,'ctr',manual=True,h=20,vcenter=True)
arrow_path=[('M',0,30),('L',58,30),('L',58,0),('L',100,50),
            ('L',58,100),('L',58,70),('L',0,70),('Z',)]
geom('Methods workflow arrow 1','path',510,274,14,13,BLUE,None,0,path=arrow_path)

CARTOONS=[]
def cartoon(name,kind,cx,cy,scale=1):
    CARTOONS.append(dict(name=name,kind=kind,cx=cx,cy=cy,scale=scale))
    cartoon_icon(geom,line,'Method cartoon '+name,kind,cx,cy,scale)

for cx,cy,kind,label,background in [
 (392,245,'phone','Phone\nuse','#E8F1FB'),(423,245,'activity','Activities','#E5F3EE'),
 (454,245,'bed','Sleep\ntiming','#E8F1FB'),(485,245,'quality','Quality','#F7EDE1'),
 (392,296,'stress','Stress','#EEE9F6'),(423,296,'caffeine','Caffeine','#F7EDE1'),
 (454,296,'latework','Late\nwork','#E5F3EE'),(485,296,'sleepiness','Sleepiness','#EEE9F6')]:
    geom('Method questionnaire icon background '+kind,'ellipse',cx-14,cy-14,28,28,background,'#9DB5C7',.3,.95)
    cartoon(label.replace('\n',' '),kind,cx,cy,1.15)
    label_width=max(width(s,22.5,False) for s in label.split('\n'))+3
    item('Method measure '+label.replace('\n',' '),label,cx-label_width/2,cy+12.5,label_width,22.5,False,INK,'ctr',manual=True)

# A shared footnote explains the q values without taking a banner-sized row.
item('Method multiple testing','Multiple-testing correction: BH-FDR [3]',379.5,340,122,20,False,BLUE,'ctr',manual=True,h=9,vcenter=True)
panels=[
 (535,212,154,72,'Phone use and sleep quality','context','#F7EDE1','#BD986B'),
 (697,212,154,72,'Bedtime activities','activity','#E5F3EE','#6D9F8F'),
 (535,289,154,67,'Sleep duration estimates','clock','#E8F1FB','#6C91B8'),
 (697,289,154,67,'Daytime sleepiness','sleepiness','#EEE9F6','#9A87B6')]
for x,y,w,h,title,kind,fc,sc in panels:
    geom('Method analysis panel '+title,'roundRect',x,y,w,h,fc,sc,.45,.93,radius=6)
    cartoon('analysis '+title,kind,x+11,y+(7.8 if title=='Sleep duration estimates' else 9),.70)
    heading_w=80 if title=='Bedtime activities' else w-30
    item('Method analysis heading '+title,title,x+24,y+2,heading_w,27,True,NAVY,manual=True,h=13,vcenter=True)

# The equation is compiled with LaTeX and imported as vector paths in PowerPoint.
# Its semantic source remains editable in latex/Methods_Sleep_Formula.tex.
formula_info=json.loads((ROOT/'validation/methods_equation.json').read_text())
METHOD_FORMULA=dict(stem='Methods_Sleep_Formula',x=567,y=304.5,w=90,
                    h=90*formula_info['height_mm']/formula_info['width_mm'])
for cx,kind,var,label,x,w in [(563,'bed','T','Time\nin bed',541,46),
                              (612,'clock','L','Time to\nfall asleep',592,39),
                              (661,'phone','P','Phone time\nin bed',633,54)]:
    cartoon('formula '+var,kind,cx,324.7,.45)
    item('Method formula label '+var,'**'+var+':** '+label,x,328.5,w,21.5,False,INK,'ctr',manual=True,h=17,vcenter=True)

# Each of the five actual multi-select answers defines a separate comparison
# of total in-bed phone time, not time spent on that activity.
item('Method activity multi-select','Multi-select',806,214,43,22,True,BLUE,'ctr',manual=True,h=13,vcenter=True)
for key,y,label in [(229,229,'Video, Study/work, Read/browse'),
                   (239,239,'Socialize/chat, Play games')]:
    item('Method activity names '+str(key),label,703,y,142,22.5,False,INK,'ctr',manual=True,h=8.5,vcenter=True)
for x,label,selected in [(703,'Selected',True),(777,'Not selected',False)]:
    y=249.5
    geom('Method activity group '+label,'roundRect',x,y,68,10,
         '#F5FBF8' if selected else '#F7F8F9','#83AA9C',.35,radius=3)
    geom('Method activity checkbox '+label,'roundRect',x+4,y+1.5,7,7,
         '#A5D5CE' if selected else '#FFFFFF',BLUE,.4,radius=1.5)
    if selected:
        geom('Method activity check mark','path',x+5.4,y+2.8,4.6,4.2,None,BLUE,.65,
             path=[('M',0,50),('L',35,90),('L',100,0)])
    item('Method activity '+label,label,x+14,y,51,22.5,True,INK,'ctr',manual=True,h=10,vcenter=True)

# Explicit strata say who contributes to each correlation. No unlabelled
# person-to-moon arrow is needed to explain the association being calculated.
geom('Method association stratum overall','roundRect',541,230,142,11,'#E6EDF4','#C3A482',.3,radius=2.5)
item('Method association group overall','overall',542,230,140,22,False,INK,'ctr',manual=True,h=11,vcenter=True)
line('Method association overall stem',612,241,612,244,'#BD986B',.45)
line('Method association stage branch',568,244,663,244,'#BD986B',.45)
for x,w,label in [(541,54,'undergraduate'),(599,40,'master'),(643,40,'doctor')]:
    line('Method association link '+label.replace('\n',' '),x+w/2,244,x+w/2,246,'#BD986B',.45)
    geom('Method association stratum '+label.replace('\n',' '),'roundRect',x,246,w,16,'#F2E2CC','#C3A482',.3,radius=2.5)
    item('Method association group '+label.replace('\n',' '),label,x+1,246,w-2,21.5,False,INK,'ctr',manual=True,h=16,vcenter=True)

# The denominator is defined first. The next operation counts weekly sleepiness
# inside that group; this is a descriptive workflow rather than a causal arrow.
for yy,hh,topic,criterion in [(306,10,'Sleep duration','At least 7 hours of sleep'),
                              (318,17,'Sleep quality','Very good or fairly good\nsleep quality')]:
    geom('Method sleepiness criterion '+topic,'roundRect',703,yy,90,hh,'#F5F1FA','#B5A4CA',.35,radius=3)
    item('Method sleepiness '+topic,criterion,705,yy,86,21.5,False,INK,'ctr',manual=True,h=hh,vcenter=True)
geom('Method sleepiness condition bracket','path',795,311,4,15.5,None,'#9A87B6',.45,
     path=[('M',0,0),('L',50,0),('L',50,100),('L',0,100),('M',50,50),('L',100,50)])
geom('Method sleepiness count arrow','path',798,315.75,3,6,'#9A87B6',None,0,path=arrow_path)
geom('Method sleepiness count box','roundRect',802,306,43,29,'#F5F1FA','#B5A4CA',.35,radius=3)
item('Method sleepiness count','Sleepy\nat least once\na week',803,306,41,21.5,True,INK,'ctr',manual=True,h=29,vcenter=True)

# Parallel action-led sentences share punctuation, type and bottom padding.
METHOD_LABELS=[]
for panel,method in zip(panels,[
    'Correlate phone time with sleep quality\nusing Spearman correlation.',
    'Compare in-bed phone time by activity\nusing Mann–Whitney U tests.',
    'Use Spearman for D and sleep quality.',
    'Estimate weekly sleepiness prevalence\nwith a Wilson 95% confidence interval.']):
    x,y,w,h,title,*_=panel
    label_h=18.5 if '\n' in method else 8.5
    v=item('Method statistic '+title,method,x+6,y+h-label_h-1.5,w-12,23,True,INK,'ctr',manual=True,h=label_h,vcenter=True)
    METHOD_LABELS.append(v['name'])

# Four unnumbered figure + caption units within the original phone.
figures=[
 dict(stem='Figure_3_Correlation_Heatmap',x=72,y=450,w=360),
 dict(stem='Figure_2_Activities',x=478,y=450,w=360),
 dict(stem='Figure_1_Time_Budget',x=72,y=637,w=360),
 dict(stem='Figure_4_Focused_Scatter',x=478,y=637,w=360)]
for x,y,name,caption in [
 (72,775,'Time-budget mismatch',
  '**Sleep duration estimates.** Positive bars mean reported sleep exceeds calculated sleep. **Positive D was more common** among respondents reporting good sleep quality.'),
 (478,588,'Bedtime activities',
  '**Bedtime activities.** Boxes compare selected and not-selected groups. Video, Study/work and Read/browse showed longer phone use; Socialize/chat and Play games differed less.'),
 (72,588,'Phone use and sleep quality',
  '**Phone use and sleep quality.** Cells show correlations in this sample. Overall values were near zero; the undergraduate group showed positive correlations and the doctor group weak negative correlations.'),
 (478,775,'Daytime sleepiness',
  '**Daytime sleepiness.** Dark dots show weekly sleepiness in 14 of 42 good sleepers (33%; 95% CI 21–48%). **Good sleep at night** can coexist with daytime sleepiness.')]:
    item('Figure caption '+name,caption,x+5,y+2,350,32,False,INK,maxh=40.2)
# Light/dark paired rules echo the existing phone frame without new card borders.
line('Results horizontal highlight',73,632,838,632,'#EFF6FC',.9)
line('Results horizontal rule',73,632.6,838,632.6,LINE,.35)
for top,bottom in [(456,625),(641,817)]:
    line('Results vertical highlight '+str(top),453,top,453,bottom,'#EFF6FC',.9)
    line('Results vertical rule '+str(top),453.6,top,453.6,bottom,LINE,.35)

# Four interpretations retain large type and use a shared, quiet row divider.
# Keep the original editable object IDs while revising the visible copy.
for x,y,key,title,body in [
 (50,929,'Phone use in context','Phone use in context',
  'The weak overall association may reflect mixed patterns of use. Study demands could shape both phone use and sleep, making phone duration a marker of broader routines.'),
 (325,929,'What students did on their phones','Activities give context',
  'Activity purpose and stopping points may shape whether phone use delays sleep. Future work could track intended sleep times and when phone use ends.'),
 (50,1024,'Reconstructing the night','Interpreting the sleep estimates',
  'D may reflect recall and perceived rest because both estimates use self-reports. Diaries and objective monitoring could help separate perception from sleep timing.'),
 (325,1024,'Daytime alertness adds a dimension','Sleep beyond the night',
  'Good sleep ratings can coexist with daytime sleepiness. Sleep timing and daily demands may contribute, so sleep health should be assessed across day and night [2].')]:
    item('Discussion heading '+key,title,x,y,245,40,True,NAVY,maxh=18)
    item('Discussion text '+key,body,x,y+23,245,37,False,INK,maxh=62)

def prose_divider(name,x,y,w):
    line(name+' highlight',x,y,x+w,y,'#E8F3FC',.65)
    line(name+' rule',x,y+.55,x+w,y+.55,LINE,.25)

prose_divider('Discussion row divider',50,1018,520)

for insight_y,key,title,body in [
 (930,'Phone duration alone gives\nan incomplete picture.','Look beyond phone duration',
  'Interpret phone use alongside its purpose, timing and study context.'),
 (992,'Consistent time reports support\nclearer interpretation.','Clarify the nightly timeline',
  'Record time in bed and separate phone use from time asleep.'),
 (1054,'Sleep health extends into the day.','Include daytime sleepiness',
  'Assess it alongside sleep duration and perceived sleep quality [2].')]:
    head=item('Insight heading '+key,title,641,insight_y,215,42,True,NAVY,maxh=20)
    para=item('Insight text '+key,body,641,insight_y+head['h']+3,215,40,False,INK,maxh=35)
    assert para['y']+para['h']<=1114,(title,para)
for i,yy in enumerate([989,1051],1):
    prose_divider('Insight divider '+str(i),641,yy,215)

references=[
 '[1] Christensen MA et al. Direct Measurements of Smartphone Screen-Time: Relationships with Demographics and Sleep. PLoS ONE. 2016;11:e0165331.',
 '[2] Buysse DJ. Sleep Health: Can We Define It? Does It Matter? Sleep. 2014;37:9–17. doi:10.5665/sleep.3298.',
 '[3] Benjamini Y, Hochberg Y. Controlling the False Discovery Rate: A Practical and Powerful Approach to Multiple Testing. JRSS B. 1995;57:289–300.'
]
for j,txt in enumerate(references):
    item('Reference '+str(j+1),txt,45,1151+j*7,810,16,False,'#FFFFFF',manual=True,maxh=9)

# Variables stay editable text in PowerPoint and use math mode in the print PDF.
for v in items:
    if v['name'] in ['Figure caption Time-budget mismatch','Discussion text Reconstructing the night']:
        v['math_variables']=['D']

# Keep the source package, layout, original artwork and original icon shapes.
with zipfile.ZipFile(SRC) as z:files={n:z.read(n) for n in z.namelist()}
slide=E.fromstring(files['ppt/slides/slide1.xml']);original=copy.deepcopy(slide)
tree=slide.find('p:cSld/p:spTree',NS)
parents={child:parent for parent in slide.iter() for child in parent}
for s in slide.findall('.//p:sp',NS):
    name=s.find('p:nvSpPr/p:cNvPr',NS).get('name','')
    if 'v3-icon-' not in name and name!='background::canvas':parents[s].remove(s)
icon_moves=[]
for hd in header_specs:
    shapes=[s for s in slide.findall('.//p:sp',NS) if ('v3-icon-'+hd['prefix']+'-') in s.find('p:nvSpPr/p:cNvPr',NS).get('name','')]
    bounds=[]
    for s in shapes:
        t=s.find('p:spPr/a:xfrm',NS);off=t.find('a:off',NS);ext=t.find('a:ext',NS)
        x,y,w,h=[int(v)/MM for v in [off.get('x'),off.get('y'),ext.get('cx'),ext.get('cy')]];bounds.append((x,y,x+w,y+h))
    xmin=min(b[0] for b in bounds);ymin=min(b[1] for b in bounds);ymax=max(b[3] for b in bounds)
    dx=hd['icon_x']-xmin;dy=hd['icon_cy']-(ymin+ymax)/2
    for s in shapes:
        off=s.find('p:spPr/a:xfrm/a:off',NS)
        off.set('x',str(round(int(off.get('x'))+dx*MM)));off.set('y',str(round(int(off.get('y'))+dy*MM)))
    icon_moves.append(dict(prefix=hd['prefix'],shapes=len(shapes),translation_mm=[dx,dy]))
assert sum(z['shapes'] for z in icon_moves)==65
for tag in ['p:pic','p:grpSpPr']:
    assert [E.tostring(x) for x in original.findall('.//'+tag,NS)]==[E.tostring(x) for x in slide.findall('.//'+tag,NS)]
# Save the exact original image resource for pixel-level PDF verification.
(ROOT/'assets/template_background_original.png').write_bytes(files['ppt/media/image.png'])
background_files=files.copy();background_files['ppt/slides/slide1.xml']=E.tostring(slide,encoding='utf-8',xml_declaration=True)
with zipfile.ZipFile(ROOT/'build/Template_Decorations.pptx','w',zipfile.ZIP_DEFLATED) as z:
    for n,b in background_files.items():z.writestr(n,b)

for g in geometries:
    s=shape(tree,g['name']);pr=el('p:spPr',s);xfrm(pr,g['x']*MM,g['y']*MM,g['w']*MM,g['h']*MM)
    if g['kind']=='path':
        pg=el('a:custGeom',pr)
        for tag in ['avLst','gdLst','ahLst','cxnLst']:el('a:'+tag,pg)
        el('a:rect',pg,l=0,t=0,r='w',b='h')
        pl=el('a:pathLst',pg);pa=el('a:path',pl,w=100000,h=100000)
        for command in g['path']:
            typ=command[0]
            node=el('a:'+{'M':'moveTo','L':'lnTo','C':'cubicBezTo','Z':'close'}[typ],pa)
            for k in range(1,len(command),2):
                el('a:pt',node,x=round(command[k]*1000),y=round(command[k+1]*1000))
    else:
        pg=el('a:prstGeom',pr,prst=g['kind']);av=el('a:avLst',pg)
        if g['kind']=='roundRect':el('a:gd',av,name='adj',fmla='val '+str(min(50000,round(g['radius']/min(g['w'],g['h'])*100000))))
    fill(pr,g['fill'],g['alpha']);ln=el('a:ln',pr,w=round(g['weight']*MM),cap='rnd');fill(ln,g['stroke'])
    if g['dash']:el('a:prstDash',ln,val=g['dash'])
    if g['arrow']:el('a:tailEnd',ln,type='triangle',w='sm',len='sm')

for v in items:
    if v['kind']=='text':
        s=text(tree,v['name'],v['text'],v['x']*MM,v['y']*MM,v['w']*MM,v['h']*MM,v['size'],v['color'],v['bold'],v['align'])
        for paragraph,line_text in zip(s.findall('p:txBody/a:p',NS),v['text'].split('\n')):
            prototype=copy.deepcopy(paragraph.find('a:r/a:rPr',NS))
            for run in paragraph.findall('a:r',NS):paragraph.remove(run)
            end=paragraph.find('a:endParaRPr',NS);paragraph.remove(end)
            for phrase,isbold,isitalic in styled_runs(line_text,v['bold'],v.get('math_variables',())):
                run=el('a:r',paragraph);rp=copy.deepcopy(prototype);rp.set('b','1' if isbold else '0');run.append(rp)
                if isitalic:rp.set('i','1')
                el('a:t',run).text=phrase
            paragraph.append(end)
        for key in ['latin','ea','cs']:
            for e in s.findall('.//a:'+key,NS):e.set('typeface',BODY_FONT)
        for e in s.findall('.//a:lnSpc',NS):
            for c in list(e):e.remove(c)
            el('a:spcPts',e,val=round(v['size']*1.12*100))
        if v['vcenter']:s.find('p:txBody/a:bodyPr',NS).set('anchor','ctr')
    else:
        s=text(tree,v['name'],'',v['x']*MM,v['y']*MM,v['w']*MM,v['h']*MM,v['size'],v['color'],True)
        body=s.find('p:txBody',NS)
        for p in body.findall('a:p',NS):body.remove(p)
        for j,paragraph in enumerate(v['paragraphs']):
            p=el('a:p',body);pp=el('a:pPr',p,algn='l',marL=v['indent']*MM,marR=0,indent=-6*MM if v['markers'] else 0)
            sp=el('a:lnSpc',pp);el('a:spcPts',sp,val=round(v['size']*1.12*100))
            after=el('a:spcAft',pp);el('a:spcPts',after,val=round(v['gap']*72/25.4*100) if j+1<len(v['paragraphs']) else 0)
            if v['markers']:
                el('a:buSzPct',pp,val=110000);el('a:buFont',pp,typeface=BODY_FONT);el('a:buChar',pp,char='•')
            else:el('a:buNone',pp)
            for k,line_text in enumerate(paragraph.split('\n')):
                if k:el('a:br',p)
                for phrase,isbold in rich_runs(line_text,v['bold']):
                    run=el('a:r',p);rp=el('a:rPr',run,lang='en-US',sz=round(v['size']*100),b='1' if isbold else '0',dirty='0');fill(rp,v['color'])
                    for key in ['latin','ea','cs']:el('a:'+key,rp,typeface=BODY_FONT)
                    el('a:t',run).text=phrase
            el('a:endParaRPr',p,lang='en-US',sz=round(v['size']*100))
for f in figures:svg_native(tree,ROOT/f"figures/{f['stem']}_transparent.svg",f['x'],f['y'],f['w'])
svg_native(tree,ROOT/'assets/Methods_Sleep_Formula.svg',METHOD_FORMULA['x'],METHOD_FORMULA['y'],METHOD_FORMULA['w'],is_figure=False)
tree[-1].find('p:nvGrpSpPr/p:cNvPr',NS).set('descr','D equals reported sleep minus calculated sleep. Calculated sleep equals time in bed minus sleep latency minus in-bed phone time. All durations are in minutes.')
svg_native(tree,ROOT/'assets/tsinghua_official_transparent.svg',LOGO['x'],LOGO['y'],LOGO['w'],is_figure=False)

# Seven independent transparent illustrations; three carry the Methods workflow.
rels=E.fromstring(files['ppt/slides/_rels/slide1.xml.rels'])
for index,art in enumerate(MASCOTS):
    rid='rIdWhale21_'+str(index)
    pic=el('p:pic',tree);nv=el('p:nvPicPr',pic)
    el('p:cNvPr',nv,id=nid(),name='Illustration::'+art['asset'])
    locks=el('p:cNvPicPr',nv);el('a:picLocks',locks,noChangeAspect=1);el('p:nvPr',nv)
    bf=el('p:blipFill',pic);bl=el('a:blip',bf);bl.set('{'+REL+'}embed',rid)
    stretch=el('a:stretch',bf);el('a:fillRect',stretch)
    pr=el('p:spPr',pic);xfrm(pr,art['x']*MM,art['y']*MM,art['w']*MM,art['h']*MM)
    geo=el('a:prstGeom',pr,prst='rect');el('a:avLst',geo)
    assert not any(n.get('Id')==rid for n in rels)
    E.SubElement(rels,'{'+PKG+'}Relationship',Id=rid,Type=REL+'/image',Target='../media/'+art['asset'])
    files['ppt/media/'+art['asset']]=(ROOT/'assets'/art['asset']).read_bytes()
files['ppt/slides/_rels/slide1.xml.rels']=package_xml(rels,PKG)

files['ppt/slides/slide1.xml']=E.tostring(slide,encoding='utf-8',xml_declaration=True)
# Ask PowerPoint to retain original image data during later edits.
presentation=E.fromstring(files['ppt/presentation.xml']);presentation.set('autoCompressPictures','0')
files['ppt/presentation.xml']=E.tostring(presentation,encoding='utf-8',xml_declaration=True)
files.pop('docProps/thumbnail.jpeg',None);rootrels=E.fromstring(files['_rels/.rels'])
for rr in list(rootrels):
    if rr.get('Type','').endswith('/thumbnail'):rootrels.remove(rr)
files['_rels/.rels']=package_xml(rootrels,PKG)
core=E.fromstring(files['docProps/core.xml']);dc='http://purl.org/dc/elements/1.1/'
for k,val in [('title',TITLE),('creator',AUTHORS)]:
    n=core.find('{'+dc+'}'+k)
    if n is not None:n.text=val
files['docProps/core.xml']=E.tostring(core,encoding='utf-8',xml_declaration=True)
notes_text='Group 1. This exploratory cross-sectional student survey uses 62 responses. The four plots retain the previously verified data, tests and original multiplicity families. Quality is an ordinal score from very good to very poor. Before-bed use has no one-hour restriction in the collected questionnaire. A positive time-budget difference indicates a self-report inconsistency with shared arithmetic components, not a validated estimation error. The adjusted study-stage interaction is inconclusive. It remains documented here as a supplementary analysis: a joint Wald test of two in-bed-phone-time-by-stage coefficients in an OLS model adjusting for stress, evening caffeine and late study or work. The joint p is 0.170676. The Methods diagram uses parallel action-led sentences: correlate phone time with sleep quality using Spearman; compare in-bed phone time by activity using Mann–Whitney U tests; relate the sleep-estimate difference D to sleep quality using Spearman; and estimate the weekly sleepiness proportion with a Wilson ninety-five-percent confidence interval. The interaction asks whether adjusted regression associations differ by stage; it is a distinct analysis, not a second name for Spearman. T means the interval from bedtime to getting up, L the time needed to fall asleep after stopping phone use and other activities, and P total phone time in bed. Fourteen of forty-two students reporting at least seven hours and good quality report weekly difficulty staying awake. References: Christensen et al. 2016, doi:10.1371/journal.pone.0165331; Buysse 2014, doi:10.5665/sleep.3298; Benjamini and Hochberg 1995, doi:10.1111/j.2517-6161.1995.tb02031.x. Logo: Tsinghua official VIS manual, page 5. The whale-girl decorations are newly generated from the user-requested community reference, not official university mascots. Original illustration pixels are preserved without resampling. Original source artwork is 1086 by 1448 pixels, not an infinitely scalable vector illustration.'
if 'ppt/notesSlides/notesSlide1.xml' in files:
    notes=E.fromstring(files['ppt/notesSlides/notesSlide1.xml'])
    for j,n in enumerate(notes.findall('.//a:t',NS)):n.text=notes_text if j==0 else ''
    files['ppt/notesSlides/notesSlide1.xml']=E.tostring(notes,encoding='utf-8',xml_declaration=True)
out=ROOT/'exports/Sleep_Poster_Editable.pptx'
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
    for n,b in files.items():z.writestr(n,b)

# Matching LaTeX. The background PDF is generated with lossless image export.
def esc(s):
    s=s.replace('\\',r'\textbackslash{}')
    for a,b in [('&',r'\&'),('%',r'\%'),('_',r'\_'),('#',r'\#')]:s=s.replace(a,b)
    return s
tex=[r'\RequirePackage{fix-cm}',r'\documentclass{article}',r'\usepackage[paperwidth=900mm,paperheight=1200mm,margin=0mm]{geometry}',
 r'\usepackage{fontspec,graphicx,xcolor,tikz}',r'\setmainfont{Times New Roman}',r'\pagestyle{empty}',r'\setlength{\parindent}{0pt}',
 r'\hyphenpenalty=10000',r'\exhyphenpenalty=10000',r'\begin{document}',r'\null',r'\begin{tikzpicture}[remember picture,overlay]',
 r'\node[anchor=north west,inner sep=0pt] at (current page.north west) {\includegraphics[width=900mm,height=1200mm]{../assets/template_decorations_lossless.pdf}};']
for j,g in enumerate(geometries):
    options=[]
    for prop,key in [('fill','fill'),('stroke','draw')]:
        if g[prop]:
            cname=f'g{j}{prop}';tex.append(f"\\definecolor{{{cname}}}{{HTML}}{{{g[prop][1:]}}}");options.append(key+'='+cname)
        else:options.append(key+'=none')
    options += [f"line width={g['weight']}mm",'line cap=round']
    if g['alpha']<1:options.append(f"fill opacity={g['alpha']}")
    if g['dash']:options.append(f"dash pattern=on {4*g['weight']}mm off {3*g['weight']}mm")
    at=f"([xshift={g['x']}mm,yshift=-{g['y']}mm]current page.north west)"
    if g['kind']=='path':
        def point(u,v):
            return f"([xshift={g['x']+u*g['w']/100}mm,yshift=-{g['y']+v*g['h']/100}mm]current page.north west)"
        commands=[]
        for command in g['path']:
            typ=command[0]
            if typ=='M':commands.append(point(*command[1:]))
            elif typ=='L':commands.append('-- '+point(*command[1:]))
            elif typ=='C':commands.append('.. controls '+point(*command[1:3])+' and '+point(*command[3:5])+' .. '+point(*command[5:7]))
            else:commands.append('-- cycle')
        tex.append('\\draw['+','.join(options)+'] '+' '.join(commands)+';')
    elif g['kind']=='line':
        if g['arrow']:options+=['->','>=stealth']
        tex.append('\\draw['+','.join(options)+'] '+at+f" -- ++({g['w']}mm,-{g['h']}mm);")
    elif g['kind']=='ellipse':
        center=f"([xshift={g['x']+g['w']/2}mm,yshift=-{g['y']+g['h']/2}mm]current page.north west)"
        tex.append('\\draw['+','.join(options)+'] '+center+f" ellipse [x radius={g['w']/2}mm,y radius={g['h']/2}mm];")
    else:
        if g['kind']=='roundRect':options.append('rounded corners='+str(min(g['radius'],g['w']/2,g['h']/2))+'mm')
        tex.append('\\draw['+','.join(options)+'] '+at+f" rectangle ++({g['w']}mm,-{g['h']}mm);")
for f in figures:
    tex.append(f"\\node[anchor=north west,inner sep=0pt] at ([xshift={f['x']}mm,yshift=-{f['y']}mm]current page.north west) {{\\includegraphics[width={f['w']}mm]{{../figures/{f['stem']}_transparent.pdf}}}};")
tex.append(f"\\node[anchor=north west,inner sep=0pt] at ([xshift={METHOD_FORMULA['x']}mm,yshift=-{METHOD_FORMULA['y']}mm]current page.north west) {{\\includegraphics[width={METHOD_FORMULA['w']}mm]{{../assets/Methods_Sleep_Formula.pdf}}}};")

def tex_text(txt,x,y,w,size,bold,color,align='l',center=False,h=0,math_variables=()):
    tex.append(f"\\definecolor{{txtcol}}{{HTML}}{{{color[1:]}}}")
    weight=r'\bfseries' if bold else r'\mdseries';alignment='center' if align=='ctr' else 'right' if align=='r' else 'left'
    content=esc(txt).replace('\n',r'\\')
    content=re.sub(r'\*\*(.*?)\*\*',lambda m:r'\textbf{'+m.group(1)+'}',content)
    if 'D' in math_variables:content=re.sub(r'\bD\b',lambda m:r'\ensuremath{D}',content)
    if center:
        anchor='center';x+=w/2;y+=h/2
        metrics='' if '\n' in txt else f",text height={size*.75:.3f}bp,text depth={size*.22:.3f}bp"
    else:
        anchor='north west';y+=size*.10;metrics=''
    tex.append(f"\\node[anchor={anchor},inner sep=0pt,text=txtcol,align={alignment},text width={w}mm{metrics},font=\\fontsize{{{size}bp}}{{{size*1.12:.3f}bp}}\\selectfont{weight}] at ([xshift={x}mm,yshift=-{y:.3f}mm]current page.north west) {{{content}}};")
for v in items:
    if v['kind']=='text':tex_text(v['text'],v['x'],v['y'],v['w'],v['size'],v['bold'],v['color'],v['align'],v['vcenter'],v['h'],v.get('math_variables',()))
    else:
        yy=v['y'];lh=v['size']*25.4/72*1.12
        for paragraph in v['paragraphs']:
            if v['markers']:tex_text('•',v['x']+2,yy,5,v['size'],False,v['color'])
            tex_text(paragraph,v['x']+v['indent'],yy,v['w']-v['indent'],v['size'],False,v['color'])
            yy+=len(paragraph.split('\n'))*lh+v['gap']
tex.append(f"\\node[anchor=north west,inner sep=0pt] at ([xshift={LOGO['x']}mm,yshift=-{LOGO['y']}mm]current page.north west) {{\\includegraphics[width={LOGO['w']}mm]{{../assets/tsinghua_official_logo_source_excerpt.pdf}}}};")
for art in MASCOTS:
    tex.append(f"\\node[anchor=north west,inner sep=0pt] at ([xshift={art['x']}mm,yshift=-{art['y']}mm]current page.north west) {{\\includegraphics[width={art['w']}mm,height={art['h']}mm]{{../assets/{art['asset']}}}}};")
tex.extend([r'\end{tikzpicture}',r'\end{document}'])
(ROOT/'latex/poster.tex').write_text('\n'.join(tex))
(ROOT/'analysis/layout.json').write_text(json.dumps(dict(canvas_mm=[W,H],title=TITLE,text=items,geometries=geometries,headers=header_specs,figures=figures,formula=METHOD_FORMULA,method_labels=METHOD_LABELS,cartoons=CARTOONS,logo=LOGO,mascots=MASCOTS),ensure_ascii=False,indent=2))
visible='\n'.join(n.text or '' for n in slide.findall('.//a:t',NS))
for forbidden in ['limitation','figshare','mendeley','course project','key message','references','introduction']:
    assert forbidden not in visible.lower(),forbidden
assert AUTHORS in visible and TITLE in visible and 'cy-huang22@mails.tsinghua.edu.cn' in visible and 'Motivation' in visible and 'Key Insight' in visible
assert COUNT['figure_groups']==4
ids=[c.get('id') for c in slide.findall('.//p:cNvPr',NS)];assert len(ids)==len(set(ids))
(ROOT/'validation/poster_text.txt').write_text(visible)
audit=dict(canvas_mm=[W,H],source_sha256=hashlib.sha256(SRC.read_bytes()).hexdigest(),source_file_unchanged=True,
 original_picture_count=7,original_picture_xml_preserved=True,original_image_bytes_preserved=True,original_icon_shapes=65,
 icon_changes='Translation only, ahead of centered section labels',icon_moves=icon_moves,all_body_text_native_editable=True,
 chart_marks_are_editable_native_shapes=True,figure_count=4,methods_graphic_native_editable=True,
 native_bullet_count=sum(len(x['paragraphs']) for x in items if x['kind']=='bullets' and x['markers']),logo_original_vector_paths=True,
 body_font=dict(family=BODY_FONT,size_pt=37,bold=False,color=INK),chart_font='Arial',font_basis='User-supplied academic poster reference: serif prose with sans-serif scientific plots',optional_illustration='Seven generated whale-girl transparent cutouts: three redistributed to Motivation/Discussion upper-left corners and Results upper center, three original frame decorations and a magnifying-glass pose at the Key Insight edge',methods_cartoon_icons='Twelve native editable cartoon pictograms: eight questionnaire dimensions and four analysis topics',methods_grouping='Questionnaire panel plus four analysis panels; explicit time-difference formula, activity-selection comparisons, stage correlations and adjusted interaction, and daytime-sleepiness proportions',methods_mascot_placement='Questionnaire lower-left; laptop upper-right; presenter lower-middle of the analysis panel',insight_mascot_change='Preserved v24 placement and size',motivation_font_size_pt=41,contact='cy-huang22@mails.tsinghua.edu.cn · Group 1',references_heading_removed=True,reference_entries_retained=3,background_lossless_export_required=True,shape_counts=COUNT,text_fit=checks)
audit.update(methods_cartoon_icons=f'{len(CARTOONS)} native editable cartoon pictograms: questionnaire dimensions, topic headers and analytical diagrams',
             methods_formula='LaTeX vector outlines grouped in PPTX; vector PDF in print export; edit the LaTeX source to change the equation',
             methods_grouping='Two 154 by 72 mm cards above two 154 by 67 mm cards; phone-use and sleep-quality association first; 23 pt centered method labels share 1.5 mm bottom padding',
             methods_mascot_placement='Former Methods poses: laptop at Motivation upper left (68 mm), presenter at Discussion upper left (77 mm), questionnaire at Results upper center (66 mm)',
             questionnaire_icon_backgrounds=8,questionnaire_frame_mm=[133,126],
             spacing_revision='Mathematical italic D in the Results axis labels and caption and Discussion; all wording, font sizes, geometry, characters and numerical values retained',
             study_stage_labels=['overall','undergraduate','master','doctor'],
             bedtime_activity_labels=['Video','Study/work','Read/browse','Socialize/chat','Play games'],
             multiple_testing_note='Small shared Methods footnote below the Questionnaire; q values refer to the original correlation and activity test families',
             methods_safe_inset_mm=[370,205,867,362],
             sleepiness_criteria=['At least 7 hours of sleep','Very good or fairly good sleep quality'])
(ROOT/'validation/native_editability.json').write_text(json.dumps(audit,indent=2))
print(out)
print('Editable elements:',COUNT)
print('Native bullets:',audit['native_bullet_count'])
