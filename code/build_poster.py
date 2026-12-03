"""Build matching native-editable PPTX and LaTeX poster from verified figures.

The original 900 x 1200 mm canvas, seven illustration regions and every native
decorative icon are retained. Text and interior dividers are replaced with
open sections, a method flow, four unboxed figures and Discussion/Key message.
"""
from native_utils import *
import hashlib

ROOT=Path(__file__).resolve().parents[1]
for folder in ['build','exports','analysis','validation','latex']:
    (ROOT/folder).mkdir(parents=True,exist_ok=True)
SRC=ROOT/'sources/sleep_phone_poster_editable (1).pptx'
INK='#27343E';NAVY='#203B5D';BLUE='#355C7D';LINE='#B5C6D1'
W,H=900,1200
items=[];rules=[];checks=[]

def wrap(txt,width,size,bold=False):
    result=[];f=FONTS[bold]
    for para in txt.split('\n'):
        line=''
        for word in para.split():
            candidate=(line+' '+word).strip()
            if line and f.getlength(candidate)/1000*size*25.4/72>width*.95:
                result.append(line);line=word
            else:line=candidate
        result.append(line)
    return '\n'.join(result)

def item(name,txt,x,y,w,size=30,bold=False,color=INK,align='l',maxh=None,manual=False):
    size=round(size*2)/2
    if not manual:txt=wrap(txt,w,size,bold)
    lineheight=size*25.4/72*1.12
    h=len(txt.split('\n'))*lineheight+2
    if maxh is not None:assert h<=maxh,(name,h,maxh,txt)
    widths=[FONTS[bold].getlength(line)/1000*size*25.4/72 for line in txt.split('\n')]
    assert max(widths)<=w+.3,(name,max(widths),w)
    assert x>=0 and y>=0 and x+w<=W and y+h<=H,(name,x,y,w,h)
    v=dict(name=name,text=txt,x=x,y=y,w=w,h=h,size=size,bold=bold,color=color,align=align)
    items.append(v);checks.append(dict(name=name,font_pt=size,lines=len(widths),longest_mm=max(widths),box_width_mm=w))
    return v

def rule(name,x,y,w,color=LINE,weight=.45,arrow=False):
    rules.append(dict(name=name,x=x,y=y,w=w,color=color,weight=weight,arrow=arrow))

# Typography at final print size. All scientific figure labels print at >=24 pt.
item('Title','Smartphone Use and Sleep Quality',72,22,665,80,True,NAVY,'ctr',manual=True)
item('Subtitle','An Exploratory Student Survey',72,64,665,48,True,NAVY,'ctr',manual=True)
item('Authors','Huang Chenyu, Qin Tieying, Luo Shichen, Cai Zixi',72,96,665,36,True,NAVY,'ctr',manual=True)
item('Affiliation','Tsinghua University',72,117,665,32,False,NAVY,'ctr',manual=True)

item('Introduction heading','Introduction',48,165,240,44,True,'#FFFFFF')
item('Introduction body',
     'How do phone timing and activities relate to subjective sleep quality and daytime sleepiness?\n\n'
     'We examined reporting consistency, activity patterns and study-stage associations in an exploratory survey of 62 students.',
     43,213,279,30,maxh=145)

item('Methods heading','Methods',383,165,447,44,True,'#FFFFFF')
for x,title,body in [
    (377,'Participants','62 students\n12 undergraduates\n13 master’s, 37 doctoral'),
    (544,'Measures','Phone timing and activities\nSleep quality and duration\nSleepiness and stress'),
    (711,'Analysis','Spearman ρ, Cliff’s δ\nGroup contrasts, interaction\n95% CIs and BH-FDR')]:
    item('Method '+title,title,x,216,140,28,True,BLUE)
    rule('Method underline '+title,x,234,140,color=LINE,weight=.5)
    item('Method detail '+title,body,x,246,140,26,manual=True,maxh=52)
rule('Method flow 1',525,224,12,color=BLUE,weight=.6,arrow=True)
rule('Method flow 2',692,224,12,color=BLUE,weight=.6,arrow=True)
item('Method definition',
     'Sleep quality (past month): 0 (very good) to 3 (very poor).\n'
     'Sleepiness: difficulty staying awake in class, study or social activities.',
     377,326,474,24,manual=True,maxh=28)

item('Results heading','Results',82,419,705,44,True,'#FFFFFF')
figures=[
    dict(stem='Figure_1_Time_Budget',x=72,y=471,w=360),
    dict(stem='Figure_2_Activities',x=478,y=471,w=360),
    dict(stem='Figure_3_Correlation_Heatmap',x=72,y=656,w=360),
    dict(stem='Figure_4_Focused_Scatter',x=478,y=656,w=360)]

item('Finding 1','1  Self-reported time budgets',72,453,360,30,True,NAVY)
item('Finding 2','2  Activities and phone duration',478,453,360,30,True,NAVY)
item('Finding 3','3  Correlations by study stage',72,638,360,30,True,NAVY)
item('Finding 4','4  Sleepiness despite good sleep',478,638,360,30,True,NAVY)

item('Figure 1 caption',
     'Difference = sleep + latency + phone in bed − time in bed.\n'
     'Positive in 45/62 (73%). Quality: ρ = −.26, q = .066 (exploratory).',
     72,610,360,24,manual=True,maxh=23)
item('Figure 2 caption',
     'Video: median 60 vs 12.5 min (δ = .69, q = .016).\n'
     'Median/IQR boxes and respondent dots. Other contrasts: q > .05.',
     478,610,360,24,manual=True,maxh=23)
item('Figure 3 caption',
     'Positive ρ: more use, poorer quality. All cells: q > .05.\n'
     'After-bed phone × stage interaction: p = .171 (exploratory).',
     72,798,360,24,manual=True,maxh=23)
item('Figure 4 caption',
     'Good quality = very/fairly good. Dark blue: sleepy ≥1/week.\n'
     'Weekly proportion: Wilson 95% CI 21.0–48.4%.',
     478,798,360,24,manual=True,maxh=23)

item('Discussion heading','Discussion',48,886,507,44,True,'#FFFFFF')
item('Discussion body',
     'The time-budget difference is a self-report consistency check with shared arithmetic components. Its quality association weakened after sleep-duration adjustment (partial ρ = −.17) and did not pass FDR.\n\n'
     'Video related to longer phone use, with little quality association (δ = −.02, q = .916). More activities also related to longer use (ρ = .40, q = .009).\n\n'
     'Study-stage patterns remain exploratory (interaction p = .171).\n'
     'Stress correlated with sleepiness (ρ = .34, q = .041), but its adjusted result did not pass FDR (q = .102).',
     43,937,535,30,maxh=178)
item('Key message heading','Key message',648,886,182,42,True,'#FFFFFF')
item('Key message body',
     'Phone duration showed no clear overall association with subjective sleep quality.\n\n'
     'One third of respondents reporting ≥7 h and good quality still experienced weekly sleepiness.',
     642,937,215,30,maxh=131)
item('Key message implication','Assess daytime symptoms alongside sleep duration and perceived quality.',
     642,1070,215,28,True,BLUE,maxh=48)
item('Source footer',
     'Data: anonymous student survey (n = 62). Exploratory analyses. q = BH-FDR-adjusted p value.\n'
     'Method: Benjamini & Hochberg (1995), JRSS B 57:289–300. doi:10.1111/j.2517-6161.1995.tb02031.x',
     46,1147,680,22,color='#FFFFFF',manual=True,maxh=24)
item('Footer label','Course project',759,1149,94,22,color='#FFFFFF',manual=True)

with zipfile.ZipFile(SRC) as z:files={n:z.read(n) for n in z.namelist()}
slide=E.fromstring(files['ppt/slides/slide1.xml']);tree=slide.find('p:cSld/p:spTree',NS)
original=copy.deepcopy(slide)
parents={child:parent for parent in slide.iter() for child in parent}
for s in slide.findall('.//p:sp',NS):
    c=s.find('p:nvSpPr/p:cNvPr',NS);name=c.get('name','')
    if 'v3-icon-' not in name and name!='background::canvas':parents[s].remove(s)
decorations=copy.deepcopy(slide)
# All original picture crops, native icons and region transforms are unchanged.
for tag in ['p:pic','p:grpSpPr']:
    assert [E.tostring(x) for x in original.findall('.//'+tag,NS)]==[E.tostring(x) for x in decorations.findall('.//'+tag,NS)]
original_icons=[E.tostring(x) for x in original.findall('.//p:sp',NS) if 'v3-icon-' in x.find('p:nvSpPr/p:cNvPr',NS).get('name','')]
new_icons=[E.tostring(x) for x in decorations.findall('.//p:sp',NS) if 'v3-icon-' in x.find('p:nvSpPr/p:cNvPr',NS).get('name','')]
assert original_icons==new_icons
background_files=files.copy();background_files['ppt/slides/slide1.xml']=E.tostring(decorations,encoding='utf-8',xml_declaration=True)
with zipfile.ZipFile(ROOT/'build/Template_Decorations.pptx','w',zipfile.ZIP_DEFLATED) as z:
    for name,data in background_files.items():z.writestr(name,data)

for r in rules:
    s=shape(tree,r['name']);pr=el('p:spPr',s);xfrm(pr,r['x']*MM,r['y']*MM,r['w']*MM,.01*MM)
    geom=el('a:prstGeom',pr,prst='line');el('a:avLst',geom);ln=el('a:ln',pr,w=round(r['weight']*MM));fill(ln,r['color'])
    if r['arrow']:el('a:tailEnd',ln,type='triangle',w='sm',len='sm')

for v in items:
    s=text(tree,v['name'],v['text'],v['x']*MM,v['y']*MM,v['w']*MM,v['h']*MM,v['size'],v['color'],v['bold'],v['align'])
    for e in s.findall('.//a:spcPct',NS):e.set('val','112000')
for f in figures:
    svg_native(tree,ROOT/f"figures/{f['stem']}_transparent.svg",f['x'],f['y'],f['w'])

logo=el('p:pic',tree);nv=el('p:nvPicPr',logo)
el('p:cNvPr',nv,id=nid(),name='Official Tsinghua transparent emblem',descr='Official VIS manual, page 5; original vector-derived transparent image')
el('p:cNvPicPr',nv);el('p:nvPr',nv)
bf=el('p:blipFill',logo);el('a:blip',bf,**{'{'+REL+'}embed':'rIdOfficialLogo'})
st=el('a:stretch',bf);el('a:fillRect',st)
pr=el('p:spPr',logo);xfrm(pr,775*MM,74*MM,60*MM,60*MM)
geom=el('a:prstGeom',pr,prst='rect');el('a:avLst',geom)
rels=E.fromstring(files['ppt/slides/_rels/slide1.xml.rels'])
E.SubElement(rels,'{'+PKG+'}Relationship',{'Id':'rIdOfficialLogo','Type':REL+'/image','Target':'../media/tsinghua_transparent.png'})
# Preserve every original decorative picture resource and add the official logo.
used={e.get('{'+REL+'}embed') for e in slide.findall('.//a:blip',NS)}
for rel in list(rels):
    if rel.get('Type','').endswith('/image') and rel.get('Id') not in used:
        target=rel.get('Target','');files.pop('ppt/'+target.replace('../',''),None);rels.remove(rel)
files['ppt/slides/_rels/slide1.xml.rels']=package_xml(rels,PKG)
files['ppt/media/tsinghua_transparent.png']=(ROOT/'assets/tsinghua_official_transparent.png').read_bytes()
files['ppt/slides/slide1.xml']=E.tostring(slide,encoding='utf-8',xml_declaration=True)
files.pop('docProps/thumbnail.jpeg',None)
rootrels=E.fromstring(files['_rels/.rels'])
for r in list(rootrels):
    if r.get('Type','').endswith('/thumbnail'):rootrels.remove(r)
files['_rels/.rels']=package_xml(rootrels,PKG)
ctns='http://schemas.openxmlformats.org/package/2006/content-types';ct=E.fromstring(files['[Content_Types].xml'])
if not any(n.get('Extension')=='png' for n in ct):E.SubElement(ct,'{'+ctns+'}Default',{'Extension':'png','ContentType':'image/png'})
files['[Content_Types].xml']=package_xml(ct,ctns)
core=E.fromstring(files['docProps/core.xml']);dc='http://purl.org/dc/elements/1.1/'
for key,val in [('title','Smartphone Use and Sleep Quality: An Exploratory Student Survey'),('creator','Huang Chenyu, Qin Tieying, Luo Shichen, Cai Zixi')]:
    n=core.find('{'+dc+'}'+key)
    if n is not None:n.text=val
files['docProps/core.xml']=E.tostring(core,encoding='utf-8',xml_declaration=True)
note='Exploratory analysis of 62 anonymous student responses. The third figure shows 12 Spearman correlations with ordinal poorer-quality scores; none passes its original BH-FDR family. The after-bed phone by study-stage interaction uses the original adjusted HC3 joint test. The time-budget difference is a derived self-report consistency statistic with shared arithmetic components, not objective estimation error. The fourth figure highlights 14/42 reporting sleep of at least seven hours, very/fairly good quality, and difficulty staying awake at least weekly. All raw durations remain unchanged; categorical vertical packing only separates overlapping observations. Figure captions, English/Chinese interpretation, original p/q/CI tables and analysis provenance accompany this file. Official logo: https://vi.tsinghua.edu.cn/download/VisualIdentity-cn.pdf, page 5.'
if 'ppt/notesSlides/notesSlide1.xml' in files:
    notes=E.fromstring(files['ppt/notesSlides/notesSlide1.xml'])
    for j,t in enumerate(notes.findall('.//a:t',NS)):t.text=note if j==0 else ''
    files['ppt/notesSlides/notesSlide1.xml']=E.tostring(notes,encoding='utf-8',xml_declaration=True)
out=ROOT/'exports/Sleep_Poster_Editable.pptx'
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
    for n,data in files.items():z.writestr(n,data)

# A single layout manifest drives native PowerPoint and LaTeX text and placement.
def tex_escape(s):
    for old,new in [('\\',r'\textbackslash{}'),('&',r'\&'),('%',r'\%'),('_',r'\_'),('#',r'\#')]:s=s.replace(old,new)
    return s
tex=[r'\documentclass{article}',r'\usepackage[paperwidth=900mm,paperheight=1200mm,margin=0mm]{geometry}',
     r'\usepackage{fontspec,graphicx,xcolor,tikz}',r'\setmainfont{Arial}',r'\pagestyle{empty}',
     r'\setlength{\parindent}{0pt}',r'\hyphenpenalty=10000',r'\exhyphenpenalty=10000',r'\begin{document}',r'\null',
     r'\begin{tikzpicture}[remember picture,overlay]',
     r'\node[anchor=north west,inner sep=0pt] at (current page.north west) {\includegraphics[width=900mm,height=1200mm]{../assets/template_decorations.pdf}};']
for r in rules:
    color=r['color'].lstrip('#');options=f"line width={r['weight']}mm,draw={{rgb,HTML}}" # Explicit xcolor definition below.
    tex.append(f"\\definecolor{{rulecol}}{{HTML}}{{{color}}}")
    arrow=',->,>=stealth' if r['arrow'] else ''
    tex.append(f"\\draw[draw=rulecol,line width={r['weight']}mm{arrow}] ([xshift={r['x']}mm,yshift=-{r['y']}mm]current page.north west) -- ++({r['w']}mm,0);")
for f in figures:
    tex.append(f"\\node[anchor=north west,inner sep=0pt] at ([xshift={f['x']}mm,yshift=-{f['y']}mm]current page.north west) {{\\includegraphics[width={f['w']}mm]{{../figures/{f['stem']}_transparent.pdf}}}};")
for v in items:
    tex.append(f"\\definecolor{{txtcol}}{{HTML}}{{{v['color'].lstrip('#')}}}")
    txt=tex_escape(v['text']).replace('\n\n',r'\\[1.12em]').replace('\n',r'\\')
    weight=r'\bfseries' if v['bold'] else r'\mdseries'
    align='center' if v['align']=='ctr' else 'left'
    # Match PowerPoint's Arial text-frame inset using the rendered baseline.
    latex_y=v['y']+v['size']*.10
    tex.append(f"\\node[anchor=north west,inner sep=0pt,text=txtcol,align={align},text width={v['w']}mm,font=\\fontsize{{{v['size']}bp}}{{{v['size']*1.12:.3f}bp}}\\selectfont{weight}] at ([xshift={v['x']}mm,yshift=-{latex_y:.3f}mm]current page.north west) {{{txt}}};")
tex.append(r'\node[anchor=north west,inner sep=0pt] at ([xshift=775mm,yshift=-74mm]current page.north west) {\includegraphics[width=60mm]{../assets/tsinghua_official_transparent.png}};')
tex.extend([r'\end{tikzpicture}',r'\end{document}'])
(ROOT/'latex/poster.tex').write_text('\n'.join(tex))
manifest=dict(canvas_mm=[W,H],text=items,figures=figures,rules=rules,artwork='All original decoration retained',
              original_layout_changed_by='User requested simpler interior division, a methods flow and Discussion, and reaffirmed keeping original decoration',
              fonts=dict(title=80,subtitle=48,authors=36,affiliation=32,section=44,body=30,figure_titles=30,captions=24,footer=22))
(ROOT/'analysis/layout.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
texts=[t.text or '' for t in slide.findall('.//a:t',NS)]
assert not any('limitation' in t.lower() for t in texts)
assert not any('mendeley' in t.lower() or 'figshare' in t.lower() for t in texts)
assert not any('Conclusion'==t for t in texts)
ids=[int(c.get('id')) for c in slide.findall('.//p:cNvPr',NS)]
assert len(ids)==len(set(ids))
assert [f['w'] for f in figures]==[360]*4
audit=dict(canvas_mm=[W,H],source_sha256=hashlib.sha256(SRC.read_bytes()).hexdigest(),
    source_file_unchanged=True,all_original_pictures_exactly_preserved=True,all_original_icons_exactly_preserved=True,
    original_picture_count=len(original.findall('.//p:pic',NS)),original_icon_shapes=len(original_icons),
    poster_text_editable=True,chart_marks_are_editable_native_shapes=True,method_flow_native_editable=True,
    figure_count=4,one_discussion=True,logo_transparent=True,shape_counts=COUNT,text_fit=checks,
    expected_minimum_figure_label_print_pt=12.5*360/(7.2*25.4))
(ROOT/'validation/native_editability.json').write_text(json.dumps(audit,indent=2))
(ROOT/'validation/poster_text.txt').write_text('\n'.join(texts))
print(out)
print('Native editable elements:',COUNT)
