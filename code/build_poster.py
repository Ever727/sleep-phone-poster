"""Revise the original single-slide poster without resampling its artwork.

A shared layout drives native DrawingML and LaTeX. Original raster crops stay
byte-identical; original header icons are translated, not reconstructed.
"""
from native_utils import *
import hashlib

ROOT=Path(__file__).resolve().parents[1]
for name in ['analysis','validation','build','exports','latex','delivery','assets']:
    (ROOT/name).mkdir(exist_ok=True,parents=True)
SRC=ROOT/'sources/sleep_phone_poster_editable (1).pptx'
TITLE='Smartphone Use Before Bedtime and Sleep Quality'
AUTHORS='Huang Chenyu, Qin Tieying, Luo Shichen, Cai Zixi'
BLUE='#355C7D';NAVY='#203B5D';INK='#243B50';LIGHT='#F4F8FC';LINE='#91ADC4'
BODY_FONT='Times New Roman'
SERIF_FONTS={b:ImageFont.truetype(findfont(FontProperties(family=BODY_FONT,weight='bold' if b else 'normal'),fallback_to_default=False),1000) for b in [False,True]}
W,H=900,1200
items=[];geometries=[];header_specs=[];checks=[]

def rich_runs(txt,bold=False):
    return [(part.replace('**',''),True if part.startswith('**') else bold) for part in re.split(r'(\*\*.*?\*\*)',txt) if part]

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

def bullets(name,paragraphs,x,y,w,maxh,size=30,gap=5):
    wrapped=[wrap(t,w-9,size,False) for t in paragraphs]
    lh=size*25.4/72*1.12
    height=sum(len(t.split('\n'))*lh for t in wrapped)+gap*(len(wrapped)-1)+3
    assert height<=maxh,(name,height,maxh,wrapped)
    v=dict(kind='bullets',name=name,paragraphs=wrapped,x=x,y=y,w=w,h=height,size=size,bold=False,color=INK,align='l',gap=gap,indent=9)
    items.append(v);checks.append(dict(name=name,size_pt=size,native_bullets=len(wrapped),height_mm=height,max_height_mm=maxh))
    return v

def geom(name,kind,x,y,w,h,fillcolor=None,stroke=BLUE,weight=.7,alpha=1,arrow=False):
    geometries.append(dict(name=name,kind=kind,x=x,y=y,w=w,h=h,fill=fillcolor,stroke=stroke,weight=weight,alpha=alpha,arrow=arrow))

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
item('Group','Group 1',180,115,540,32,True,BLUE,'ctr',manual=True)
LOGO=dict(x=700,y=55,w=78)
MASCOTS=[dict(asset='whale_girl_phone.png',x=805,y=357,w=72,h=72*1378/1142),dict(asset='whale_girl_sleep.png',x=490,y=840,w=105,h=105*897/1752)]

section('intro','Introduction',180,179)
section('methods','Methods',615,179)
section('results','Results',454,434)
section('discussion','Discussion',308,900)
section('conclusion','Key insight',748,900)

item('Introduction question','Does phone time tell the whole story?',42,207,282,35,True,NAVY,maxh=32)
item('Introduction background','Bedtime smartphone use has been linked to poorer sleep in observational research [1].',42,241,282,31,False,INK,maxh=32)
bullets('Introduction body',[
    '**Question.** Do activity type and study stage add context?',
    '**Approach.** Explore 62 student questionnaires across four linked views.',
    '**Finding.** Overall quality links were weak; good sleep reports could coexist with daytime sleepiness.'
],42,281,282,82,size=30,gap=4)

# The method diagram follows the supplied plan and the collected item wording.
# The two phone windows are shown separately; the pre-bed item has no 1 h cap.
item('Method design','Cross-sectional questionnaire · 62 university students',377,207,478,34,True,NAVY,'ctr',manual=True)
item('Method cohort','12 undergraduates · 13 master’s students · 37 doctoral students',377,226,478,26,False,INK,'ctr',manual=True)
item('Method exposure','Phone timing',377,251,96,29,True,BLUE,manual=True)
item('Method daily total','Daily total\nalso recorded',377,269,96,24,False,INK,manual=True)
line('Pre-bed time window',481,254,620,254,BLUE,1.1)
line('In-bed time window',620,254,850,254,'#537F99',1.1)
line('Bedtime marker',620,249,620,278,BLUE,.6)
line('Morning marker',850,249,850,261,BLUE,.6)
# Small native phone and bed symbols clarify the temporal anchors.
geom('Methods phone','roundRect',542,237,8,14,None,BLUE,.5)
line('Methods phone speaker',544,239,548,239,BLUE,.3)
geom('Methods phone home','ellipse',545.1,248.2,1.8,1.8,BLUE,None,0)
geom('Methods bed pillow','roundRect',614,238,5,4,None,BLUE,.45)
geom('Methods bed mattress','roundRect',614,242,17,4,None,BLUE,.45)
line('Methods bed head',613,235,613,249,BLUE,.6)
line('Methods bed foot',632,240,632,249,BLUE,.6)
item('Method before-bed window','Before bed',481,261,139,27,False,INK,'ctr',manual=True)
item('Method in-bed window','In bed until getting up',634,261,210,27,False,INK,'ctr',manual=True)
item('Method bedtime label','Getting into bed',568,279,104,23,False,INK,'ctr',manual=True)
line('Method association connector',609,289,609,295,BLUE,.55,True)
item('Method sleep outcomes','Sleep quality (0–3) · Actual sleep · Daytime sleepiness',377,298,478,29,True,BLUE,'ctr',manual=True)
item('Method analysis','Spearman associations · Activity contrasts · Stage interaction',377,316,478,27,False,INK,'ctr',manual=True)
item('Method inference','95% CIs · BH-FDR [3] · Adjustment for stress, caffeine and late work',377,333,478,25,False,INK,'ctr',manual=True)
item('Method definition','Quality: 0 = very good, 3 = very poor. Project-specific items; no PSQI total score.',377,351,478,23,False,INK,'ctr',manual=True)

# Four unnumbered figure + caption units within the original phone.
figures=[
 dict(stem='Figure_1_Time_Budget',x=72,y=450,w=360),
 dict(stem='Figure_2_Activities',x=478,y=450,w=360),
 dict(stem='Figure_3_Correlation_Heatmap',x=72,y=637,w=360),
 dict(stem='Figure_4_Focused_Scatter',x=478,y=637,w=360)]
for x,y,title,caption in [
 (72,588,'Time budgets often exceed time in bed',
  'Sleep + latency + phone in bed exceeded time in bed in 45/62.\nQuality association: ρ = −.26, q = .066 (not FDR-significant).'),
 (478,588,'Video accompanies longer use after bedtime',
  'Median 60 vs 12.5 min; q = .016. Other activity contrasts\ndid not pass FDR. The video–quality association was near zero.'),
 (72,775,'Weak overall links; different subgroup directions',
  'All 12 correlations: q > .05. The adjusted study-stage\ninteraction was inconclusive (p = .171).'),
 (478,775,'Good sleep reports can coexist with sleepiness',
  '14/42 with ≥7 h and very/fairly good quality were sleepy ≥1/week:\n33.3% (95% CI 21.0–48.4%).')]:
    item('Caption heading '+title,title,x+5,y+2,350,32,True,NAVY,manual=True)
    item('Interpretation '+title,caption,x+5,y+17,350,28,False,INK,manual=True,maxh=25)
# Light/dark paired rules echo the existing phone frame without new card borders.
line('Results horizontal highlight',73,632,838,632,'#EFF6FC',.9)
line('Results horizontal rule',73,632.6,838,632.6,LINE,.35)
for top,bottom in [(456,625),(641,817)]:
    line('Results vertical highlight '+str(top),453,top,453,bottom,'#EFF6FC',.9)
    line('Results vertical rule '+str(top),453.6,top,453.6,bottom,LINE,.35)

for x,y,title,body in [
 (43,934,'Interpreting the time mismatch',
  'Recall, overlapping reports and shared duration terms can contribute to the mismatch. Sleep-duration adjustment weakened the quality association.'),
 (318,934,'Duration captures engagement',
  'Video and more activities accompanied longer phone use. Video itself showed little association with perceived sleep quality.'),
 (43,1018,'Stage patterns remain exploratory',
  'Small, unequal groups produced different directions. The interaction did not establish a clear stage effect.'),
 (318,1018,'Alertness needs separate attention',
  'Stress correlated with sleepiness, but the adjusted result did not pass FDR. This does not explain why the highlighted subgroup felt sleepy.')]:
    item('Discussion heading '+title,title,x+7,y+7,245,31,True,NAVY,maxh=15)
    line('Discussion rule '+title,x+7,y+22,x+252,y+22,LINE,.25)
    item('Discussion text '+title,body,x+7,y+27,245,30,False,INK,maxh=46)

for y,title,body in [
 (934,'Validate reported time','Pair recall with sleep diaries\nor device logs.'),
 (990,'Go beyond total minutes','Record activity type\nand study context.'),
 (1046,'Include daytime function','Assess alertness alongside\nduration and quality [2].')]:
    item('Insight heading '+title,title,645,y+6,202,31,True,BLUE,manual=True)
    item('Insight text '+title,body,646,y+21,200,29,False,INK,manual=True,maxh=25)

item('References heading','References',45,1141,810,20,True,'#FFFFFF','ctr',manual=True)
references=[
 '[1] Christensen MA et al. Direct Measurements of Smartphone Screen-Time: Relationships with Demographics and Sleep. PLoS ONE. 2016;11:e0165331.',
 '[2] Buysse DJ. Sleep Health: Can We Define It? Does It Matter? Sleep. 2014;37:9–17. doi:10.5665/sleep.3298.',
 '[3] Benjamini Y, Hochberg Y. Controlling the False Discovery Rate: A Practical and Powerful Approach to Multiple Testing. JRSS B. 1995;57:289–300.'
]
for j,txt in enumerate(references):
    item('Reference '+str(j+1),txt,45,1151+j*7,810,16,False,'#FFFFFF',manual=True,maxh=9)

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
    pg=el('a:prstGeom',pr,prst=g['kind']);av=el('a:avLst',pg)
    if g['kind']=='roundRect':el('a:gd',av,name='adj',fmla='val '+str(round(2/min(g['w'],g['h'])*100000)))
    fill(pr,g['fill'],g['alpha']);ln=el('a:ln',pr,w=round(g['weight']*MM),cap='rnd');fill(ln,g['stroke'])
    if g['arrow']:el('a:tailEnd',ln,type='triangle',w='sm',len='sm')

for v in items:
    if v['kind']=='text':
        s=text(tree,v['name'],v['text'],v['x']*MM,v['y']*MM,v['w']*MM,v['h']*MM,v['size'],v['color'],v['bold'],v['align'])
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
            p=el('a:p',body);pp=el('a:pPr',p,algn='l',marL=9*MM,marR=0,indent=-6*MM)
            sp=el('a:lnSpc',pp);el('a:spcPts',sp,val=round(v['size']*1.12*100))
            after=el('a:spcAft',pp);el('a:spcPts',after,val=round(v['gap']*72/25.4*100) if j+1<len(v['paragraphs']) else 0)
            el('a:buSzPct',pp,val=110000);el('a:buFont',pp,typeface=BODY_FONT);el('a:buChar',pp,char='•')
            for k,line_text in enumerate(paragraph.split('\n')):
                if k:el('a:br',p)
                for phrase,isbold in rich_runs(line_text,v['bold']):
                    run=el('a:r',p);rp=el('a:rPr',run,lang='en-US',sz=round(v['size']*100),b='1' if isbold else '0',dirty='0');fill(rp,v['color'])
                    for key in ['latin','ea','cs']:el('a:'+key,rp,typeface=BODY_FONT)
                    el('a:t',run).text=phrase
            el('a:endParaRPr',p,lang='en-US',sz=round(v['size']*100))
for f in figures:svg_native(tree,ROOT/f"figures/{f['stem']}_transparent.svg",f['x'],f['y'],f['w'])
svg_native(tree,ROOT/'assets/tsinghua_official_transparent.svg',LOGO['x'],LOGO['y'],LOGO['w'],is_figure=False)

# Two independent transparent illustrations interact with the original frames.
rels=E.fromstring(files['ppt/slides/_rels/slide1.xml.rels'])
for index,art in enumerate(MASCOTS):
    rid='rIdWhale18_'+str(index)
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
notes_text='Group 1. This exploratory cross-sectional student survey uses 62 responses. The four plots retain the previously verified data, tests and original multiplicity families. Quality is an ordinal score from very good to very poor. Before-bed use has no one-hour restriction in the collected questionnaire. A positive time-budget difference indicates a self-report inconsistency with shared arithmetic components, not a validated estimation error. The adjusted study-stage interaction is inconclusive. Fourteen of forty-two students reporting at least seven hours and good quality report weekly difficulty staying awake. References: Christensen et al. 2016, doi:10.1371/journal.pone.0165331; Buysse 2014, doi:10.5665/sleep.3298; Benjamini and Hochberg 1995, doi:10.1111/j.2517-6161.1995.tb02031.x. Logo: Tsinghua official VIS manual, page 5. The whale-girl decorations are newly generated from the user-requested community reference, not official university mascots. Original illustration pixels are preserved without resampling. Original source artwork is 1086 by 1448 pixels, not an infinitely scalable vector illustration.'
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
tex=[r'\documentclass{article}',r'\usepackage[paperwidth=900mm,paperheight=1200mm,margin=0mm]{geometry}',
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
    at=f"([xshift={g['x']}mm,yshift=-{g['y']}mm]current page.north west)"
    if g['kind']=='line':
        if g['arrow']:options+=['->','>=stealth']
        tex.append('\\draw['+','.join(options)+'] '+at+f" -- ++({g['w']}mm,-{g['h']}mm);")
    elif g['kind']=='ellipse':
        center=f"([xshift={g['x']+g['w']/2}mm,yshift=-{g['y']+g['h']/2}mm]current page.north west)"
        tex.append('\\draw['+','.join(options)+'] '+center+f" ellipse [x radius={g['w']/2}mm,y radius={g['h']/2}mm];")
    else:
        if g['kind']=='roundRect':options.append('rounded corners=2mm')
        tex.append('\\draw['+','.join(options)+'] '+at+f" rectangle ++({g['w']}mm,-{g['h']}mm);")
for f in figures:
    tex.append(f"\\node[anchor=north west,inner sep=0pt] at ([xshift={f['x']}mm,yshift=-{f['y']}mm]current page.north west) {{\\includegraphics[width={f['w']}mm]{{../figures/{f['stem']}_transparent.pdf}}}};")

def tex_text(txt,x,y,w,size,bold,color,align='l',center=False,h=0):
    tex.append(f"\\definecolor{{txtcol}}{{HTML}}{{{color[1:]}}}")
    weight=r'\bfseries' if bold else r'\mdseries';alignment='center' if align=='ctr' else 'left'
    content=esc(txt).replace('\n',r'\\')
    content=re.sub(r'\*\*(.*?)\*\*',lambda m:r'\textbf{'+m.group(1)+'}',content)
    if center:
        anchor='center';x+=w/2;y+=h/2
        metrics=f",text height={size*.75:.3f}bp,text depth={size*.22:.3f}bp"
    else:
        anchor='north west';y+=size*.10;metrics=''
    tex.append(f"\\node[anchor={anchor},inner sep=0pt,text=txtcol,align={alignment},text width={w}mm{metrics},font=\\fontsize{{{size}bp}}{{{size*1.12:.3f}bp}}\\selectfont{weight}] at ([xshift={x}mm,yshift=-{y:.3f}mm]current page.north west) {{{content}}};")
for v in items:
    if v['kind']=='text':tex_text(v['text'],v['x'],v['y'],v['w'],v['size'],v['bold'],v['color'],v['align'],v['vcenter'],v['h'])
    else:
        yy=v['y'];lh=v['size']*25.4/72*1.12
        for paragraph in v['paragraphs']:
            tex_text('•',v['x']+2,yy,5,v['size'],False,v['color'])
            tex_text(paragraph,v['x']+9,yy,v['w']-9,v['size'],False,v['color'])
            yy+=len(paragraph.split('\n'))*lh+v['gap']
tex.append(f"\\node[anchor=north west,inner sep=0pt] at ([xshift={LOGO['x']}mm,yshift=-{LOGO['y']}mm]current page.north west) {{\\includegraphics[width={LOGO['w']}mm]{{../assets/tsinghua_official_logo_source_excerpt.pdf}}}};")
for art in MASCOTS:
    tex.append(f"\\node[anchor=north west,inner sep=0pt] at ([xshift={art['x']}mm,yshift=-{art['y']}mm]current page.north west) {{\\includegraphics[width={art['w']}mm,height={art['h']}mm]{{../assets/{art['asset']}}}}};")
tex.extend([r'\end{tikzpicture}',r'\end{document}'])
(ROOT/'latex/poster.tex').write_text('\n'.join(tex))
(ROOT/'analysis/layout.json').write_text(json.dumps(dict(canvas_mm=[W,H],title=TITLE,text=items,geometries=geometries,headers=header_specs,figures=figures,logo=LOGO,mascots=MASCOTS),ensure_ascii=False,indent=2))
visible='\n'.join(n.text or '' for n in slide.findall('.//a:t',NS))
for forbidden in ['limitation','figshare','mendeley','course project','key message']:
    assert forbidden not in visible.lower(),forbidden
assert AUTHORS in visible and TITLE in visible and 'Group 1' in visible
assert COUNT['figure_groups']==4
ids=[c.get('id') for c in slide.findall('.//p:cNvPr',NS)];assert len(ids)==len(set(ids))
(ROOT/'validation/poster_text.txt').write_text(visible)
audit=dict(canvas_mm=[W,H],source_sha256=hashlib.sha256(SRC.read_bytes()).hexdigest(),source_file_unchanged=True,
 original_picture_count=7,original_picture_xml_preserved=True,original_image_bytes_preserved=True,original_icon_shapes=65,
 icon_changes='Translation only, ahead of centered section labels',icon_moves=icon_moves,all_body_text_native_editable=True,
 chart_marks_are_editable_native_shapes=True,figure_count=4,methods_graphic_native_editable=True,
 native_bullet_count=sum(len(x['paragraphs']) for x in items if x['kind']=='bullets'),logo_original_vector_paths=True,
 body_font=dict(family=BODY_FONT,size_pt=30,bold=False,color=INK),chart_font='Arial',font_basis='User-supplied academic poster reference: serif prose with sans-serif scientific plots',optional_illustration='Two newly generated whale-girl transparent cutouts, separate editable pictures interacting with original frames',background_lossless_export_required=True,shape_counts=COUNT,text_fit=checks)
(ROOT/'validation/native_editability.json').write_text(json.dumps(audit,indent=2))
print(out)
print('Editable elements:',COUNT)
print('Native bullets:',audit['native_bullet_count'])
