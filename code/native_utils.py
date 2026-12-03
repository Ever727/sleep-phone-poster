"""Patch the supplied native PPTX, preserving its canvas and all decorations.

All poster text and all plotted chart elements become native editable PowerPoint
objects. Scientific SVG figures are decomposed only within each figure group.
No full-slide rasterization or full-slide SVG is used.
"""
from pathlib import Path
import zipfile,copy,math,re,sys,json,os
import xml.etree.ElementTree as E
R=Path(__file__).resolve().parents[1];B=R.parents[1]/'outputs/sleep_reanalysis_20261128';sys.path.insert(0,str(B/'python_lib'))
os.environ.setdefault('MPLCONFIGDIR',str(R/'validation/matplotlib'))
from fontTools.svgLib.path import parse_path
from fontTools.pens.recordingPen import RecordingPen
from PIL import ImageFont
A='http://schemas.openxmlformats.org/drawingml/2006/main';P='http://schemas.openxmlformats.org/presentationml/2006/main';REL='http://schemas.openxmlformats.org/officeDocument/2006/relationships';PKG='http://schemas.openxmlformats.org/package/2006/relationships'
NS={'a':A,'p':P,'r':REL}
for pre,url in NS.items():E.register_namespace(pre,url)
def el(tag,parent=None,**attrs):
    pre,local=tag.split(':');e=E.Element('{'+NS[pre]+'}'+local,{k:str(v) for k,v in attrs.items()})
    if parent is not None:parent.append(e)
    return e
def q(n):return '{'+A+'}'+n
def package_xml(root,namespace):
    # Office package-level parsers require the package namespace as the default.
    E.register_namespace('',namespace)
    return E.tostring(root,encoding='utf-8',xml_declaration=True)
ID=1000;COUNT={'text':0,'path':0,'figure_groups':0}
def nid():
    global ID;ID+=1;return ID
def rgb(v):return v.replace('#','').upper()
def fill(parent,color,alpha=1):
    if color in [None,'none']:return el('a:noFill',parent)
    sf=el('a:solidFill',parent);c=el('a:srgbClr',sf,val=rgb(color))
    if alpha<1:el('a:alpha',c,val=int(100000*alpha))
def xfrm(parent,x,y,w,h,rot=0):
    t=el('a:xfrm',parent)
    if rot: t.set('rot',str(round((rot%360)*60000)))
    el('a:off',t,x=round(x),y=round(y));el('a:ext',t,cx=max(1,round(w)),cy=max(1,round(h)))
def shape(parent,name):
    s=el('p:sp',parent);nv=el('p:nvSpPr',s);el('p:cNvPr',nv,id=nid(),name=name);el('p:cNvSpPr',nv);el('p:nvPr',nv);return s
def rect(parent,name,x,y,w,h,color,stroke=None,radius=False):
    s=shape(parent,name);pr=el('p:spPr',s);xfrm(pr,x,y,w,h);geo=el('a:prstGeom',pr,prst='roundRect' if radius else 'rect');el('a:avLst',geo);fill(pr,color)
    ln=el('a:ln',pr,w=18000);fill(ln,stroke)
    return s
def text(parent,name,txt,x,y,w,h,size,color='#203B5D',bold=False,align='l',rot=0):
    size=round(size*2)/2
    s=shape(parent,name);pr=el('p:spPr',s);xfrm(pr,x,y,w,h,rot);geo=el('a:prstGeom',pr,prst='rect');el('a:avLst',geo);el('a:noFill',pr);ln=el('a:ln',pr);el('a:noFill',ln)
    body=el('p:txBody',s);el('a:bodyPr',body,wrap='none',lIns=0,rIns=0,tIns=0,bIns=0,anchor='t');el('a:lstStyle',body)
    for line in txt.split('\n'):
        p=el('a:p',body);pp=el('a:pPr',p,algn=align,marL=0,marR=0,indent=0);lns=el('a:lnSpc',pp);el('a:spcPct',lns,val=104000);sp=el('a:spcAft',pp);el('a:spcPts',sp,val=0)
        r=el('a:r',p);rp=el('a:rPr',r,lang='en-US',sz=round(size*100),b='1' if bold else '0',dirty='0');fill(rp,color);el('a:latin',rp,typeface='Arial');el('a:ea',rp,typeface='Arial');el('a:cs',rp,typeface='Arial');el('a:t',r).text=line
        el('a:endParaRPr',p,lang='en-US',sz=round(size*100))
    COUNT['text']+=1
    return s
MM=36000
def box(parent,name,txt,x,y,w,h,mmfont=7.4,color='#203B5D',bold=False,align='l'):
    return text(parent,name,txt,x*MM,y*MM,w*MM,h*MM,mmfont*72/25.4,color,bold,align)
def group(parent,name,x,y,w,h):
    g=el('p:grpSp',parent);nv=el('p:nvGrpSpPr',g);el('p:cNvPr',nv,id=nid(),name=name);el('p:cNvGrpSpPr',nv);el('p:nvPr',nv)
    pr=el('p:grpSpPr',g);t=el('a:xfrm',pr);el('a:off',t,x=round(x),y=round(y));el('a:ext',t,cx=round(w),cy=round(h));el('a:chOff',t,x=0,y=0);el('a:chExt',t,cx=round(w),cy=round(h));return g
def style(s):
    d={}
    for part in (s or '').split(';'):
        if ':' in part:
            k,v=part.split(':',1);d[k.strip()]=v.strip()
    return d
def matmul(a,b):return [[sum(a[i][k]*b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
I=[[1,0,0],[0,1,0],[0,0,1]]
def transform(v):
    m=copy.deepcopy(I)
    for op,args in re.findall(r'(translate|rotate|scale|matrix)\s*\(([^)]*)\)',v or ''):
        z=[float(i) for i in re.findall(r'[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?',args)]
        if op=='translate':a=[[1,0,z[0]],[0,1,z[1] if len(z)>1 else 0],[0,0,1]]
        elif op=='scale':a=[[z[0],0,0],[0,z[1] if len(z)>1 else z[0],0],[0,0,1]]
        elif op=='matrix':a=[[z[0],z[2],z[4]],[z[1],z[3],z[5]],[0,0,1]]
        else:
            t=math.radians(z[0]);cx,cy=z[1:] if len(z)==3 else [0,0];co,si=math.cos(t),math.sin(t)
            a=[[co,-si,cx-co*cx+si*cy],[si,co,cy-si*cx-co*cy],[0,0,1]]
        m=matmul(m,a)
    return m
def pt(p,m):return (p[0]*m[0][0]+p[1]*m[0][1]+m[0][2],p[0]*m[1][0]+p[1]*m[1][1]+m[1][2])
from matplotlib.font_manager import FontProperties, findfont
FONT=findfont(FontProperties(family='Arial'),fallback_to_default=False)
BOLD=findfont(FontProperties(family='Arial',weight='bold'),fallback_to_default=False)
FONTS={False:ImageFont.truetype(FONT,1000),True:ImageFont.truetype(BOLD,1000)}
def svg_native(parent,path,xmm,ymm,wmm,is_figure=True):
    sv=E.parse(path).getroot();vb=[float(v) for v in sv.attrib['viewBox'].split()];S=wmm*MM/vb[2];sp=S/12700
    g=group(parent,path.stem,xmm*MM,ymm*MM,wmm*MM,vb[3]*S)
    if is_figure:COUNT['figure_groups']+=1
    defs={e.attrib['id']:e for e in sv.iter() if 'id'in e.attrib}
    def draw(e,m,st):
        typ=e.tag.split('}')[-1]
        if typ in ['metadata','defs','clipPath','style']:return
        m=matmul(m,transform(e.get('transform')));sty={**st,**style(e.get('style'))}
        for k in ['fill','stroke','opacity','fill-opacity','stroke-opacity','stroke-width','stroke-dasharray']:
            if k in e.attrib:sty[k]=e.attrib[k]
        if typ=='use':
            rid=e.get('{http://www.w3.org/1999/xlink}href','').lstrip('#');mm=matmul(m,[[1,0,float(e.get('x',0))],[0,1,float(e.get('y',0))],[0,0,1]])
            draw(defs[rid],mm,sty);return
        if typ=='path':
            pen=RecordingPen();parse_path(e.get('d',''),pen);ops=[];pts=[]
            for cmd,coords in pen.value:
                out=tuple(pt(p,m) for p in coords);ops.append((cmd,out));pts.extend(out)
            if not pts:return
            xmin=min(p[0] for p in pts);ymin=min(p[1] for p in pts);w=max(.001,max(p[0] for p in pts)-xmin);h=max(.001,max(p[1] for p in pts)-ymin)
            s=shape(g,'plot::'+e.get('id',str(ID)));pr=el('p:spPr',s);xfrm(pr,xmin*S,ymin*S,w*S,h*S)
            geom=el('a:custGeom',pr)
            for k in ['avLst','gdLst','ahLst','cxnLst']:el('a:'+k,geom)
            el('a:rect',geom,l=0,t=0,r='r',b='b');pl=el('a:pathLst',geom);pa=el('a:path',pl,w=max(1,round(w*1000)),h=max(1,round(h*1000)),fill='none' if sty.get('fill')=='none' else 'norm',stroke='1')
            for cmd,coords in ops:
                tag={'moveTo':'moveTo','lineTo':'lnTo','curveTo':'cubicBezTo','qCurveTo':'quadBezTo','closePath':'close'}.get(cmd)
                if not tag:continue
                nd=el('a:'+tag,pa)
                for px,py in coords:el('a:pt',nd,x=round((px-xmin)*1000),y=round((py-ymin)*1000))
            opacity=float(sty.get('opacity',1));fill(pr,sty.get('fill','#000000'),opacity*float(sty.get('fill-opacity',1)))
            ln=el('a:ln',pr,w=max(1,round(float(sty.get('stroke-width',1))*S)),cap='flat');fill(ln,sty.get('stroke','none'),opacity*float(sty.get('stroke-opacity',1)))
            if sty.get('stroke-dasharray','none')!='none':el('a:prstDash',ln,val='dash')
            el('a:round',ln);COUNT['path']+=1
        elif typ=='text':
            txt=''.join(e.itertext());fs=float(re.search(r'[\d.]+',sty.get('font-size','14')).group());bold=sty.get('font-weight','normal') in ['bold','700'];xx=float(e.get('x',0));yy=float(e.get('y',0));anchor=sty.get('text-anchor','start');width=FONTS[bold].getlength(txt)/1000*fs
            # Extra width prevents text reflow. Anchor adjustment remains based on glyph width.
            left=xx-(width/2 if anchor=='middle' else width if anchor=='end' else 0);top=yy-fs*.915;height=fs*1.55
            cx,cy=pt((left+(width+.8)/2,top+height/2),m);angle=math.degrees(math.atan2(m[1][0],m[0][0]));text(g,'plot-label::'+txt[:55],txt,(cx-(width+.8)/2)*S,(cy-height/2)*S,(width+.8)*S,height*S,fs*sp,sty.get('fill','#000000'),bold,rot=angle)
        else:
            for child in e:draw(child,m,sty)
    draw(sv,I,{})

