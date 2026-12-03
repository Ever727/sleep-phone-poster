"""Small editable cartoon pictograms, drawn identically in PPTX and print PDF.

These are conceptual icons, never data charts. All components use native shapes.
"""

def cartoon_icon(geom, line, name, kind, cx, cy, scale=1):
    navy='#355C7D'; blue='#B5D8ED'; light='#F7FBFF'; gold='#EBCB8D'
    pink='#E7BFC5'; teal='#A5D5CE'; peach='#F4DBC8'
    def shape(s, k, x, y, w, h, fill=light, stroke=navy, weight=.42):
        geom(name+' '+s,k,cx+x*scale,cy+y*scale,w*scale,h*scale,
             fill,stroke,weight*scale)
    def rule(s,x,y,x2,y2,color=navy,weight=.4):
        line(name+' '+s,cx+x*scale,cy+y*scale,cx+x2*scale,cy+y2*scale,color,weight*scale)
    def dot(s,x,y,r=.55,color=navy):
        shape(s,'ellipse',x-r,y-r,2*r,2*r,color,None,0)
    def face(y=0,sleepy=False):
        if sleepy:
            rule('left closed eye',-3,y,-1.3,y+.4)
            rule('right closed eye',1.3,y+.4,3,y+.4)
            shape('yawn','ellipse',-.8,y+2,1.6,2.2,navy,None,0)
        else:
            dot('left eye',-2.2,y);dot('right eye',2.2,y)
            shape('smile','ellipse',-.75,y+1.5,1.5,.9,navy,None,0)
        shape('left cheek','ellipse',-4,y+.8,1.8,.9,pink,None,0)
        shape('right cheek','ellipse',2.2,y+.8,1.8,.9,pink,None,0)
    if kind in ['phone','activity']:
        shape('phone','roundRect',-5.5,-8,11,16,blue)
        shape('screen','roundRect',-4.1,-6.1,8.2,11.7,light,None,0)
        rule('speaker',-1.7,-6.9,1.7,-6.9,navy,.35)
        dot('home',0,6.7,.55)
        if kind=='activity':
            for j,(x,y,c) in enumerate([(-3,-4.7,gold),(.5,-4.7,teal),(-3,-1,pink),(.5,-1,blue)]):
                shape('app '+str(j),'roundRect',x,y,2.8,2.8,c,None,0)
            face(3)
        else:face(-.5)
    elif kind=='bed':
        shape('headboard','roundRect',-8,-5.5,2.5,12,blue)
        shape('mattress','roundRect',-6.2,-1.8,14.5,7.5,blue)
        shape('pillow','roundRect',-5.7,-5.8,7.1,4.8,light)
        shape('blanket','roundRect',1,-3.4,7.7,8.6,teal)
        rule('left leg',-6,5.6,-6,7.8,navy,.65)
        rule('right leg',7.5,5.2,7.5,7.8,navy,.65)
        dot('pillow eye 1',-4.4,-3.5,.38);dot('pillow eye 2',-2.4,-3.5,.38)
    elif kind=='quality':
        shape('moon','ellipse',-7.2,-7.2,14.4,14.4,gold)
        face(-.3)
        dot('sparkle',6.7,-6.8,1,light)
        rule('sparkle horizontal',5.2,-6.8,8.2,-6.8,navy,.35)
        rule('sparkle vertical',6.7,-8.3,6.7,-5.3,navy,.35)
    elif kind=='stress':
        for j,(x,y,w,h) in enumerate([(-7,-3.5,8,8),(-4,-7,9,10),(1,-4,7,8)]):
            shape('cloud '+str(j),'ellipse',x,y,w,h,light)
        shape('cloud middle','roundRect',-5,-3.5,11,7,light,None,0)
        face(-.8)
        shape('drop','ellipse',5.2,-7.5,2,3.7,blue,None,0)
    elif kind=='caffeine':
        shape('handle','ellipse',3.5,-3.5,6,7.5,light)
        shape('handle hole','ellipse',5,-2,3,4.5,blue,None,0)
        shape('cup','roundRect',-6,-5,12,11,light)
        shape('coffee','ellipse',-5.5,-5.7,11,2.5,gold)
        shape('saucer','ellipse',-8,5.3,16,2.1,teal)
        face(-.4)
        rule('steam 1',-2.6,-8.2,-2.6,-6.8,navy,.4)
        rule('steam 2',1.8,-9,1.8,-7,navy,.4)
    elif kind=='latework':
        shape('laptop','roundRect',-7,-5,14,10,blue)
        shape('display','roundRect',-5.5,-3.8,11,7.3,light,None,0)
        shape('base','roundRect',-9,5,18,2.3,teal)
        face(-.6)
        shape('night moon','ellipse',5,-9,5,5,gold)
    elif kind=='sleepiness':
        shape('head','ellipse',-7,-7,14,14,peach)
        shape('hair','roundRect',-5.5,-7.5,11,3,blue,None,0)
        face(-.6,True)
    elif kind=='clock':
        shape('left bell','ellipse',-8,-8,6,4.5,teal)
        shape('right bell','ellipse',2,-8,6,4.5,teal)
        shape('clock rim','ellipse',-7,-6.8,14,14,gold)
        shape('clock face','ellipse',-5.6,-5.4,11.2,11.2,light,None,0)
        rule('hand up',0,-3.9,0,0,navy,.6)
        rule('hand right',0,0,3.3,0,navy,.6)
        dot('pin',0,0,.7)
        dot('left cheek',-3.1,2.5,.7,pink);dot('right cheek',3.1,2.5,.7,pink)
        rule('left foot',-4.5,5.7,-4.5,8,navy,.7)
        rule('right foot',4.5,5.7,4.5,8,navy,.7)
    elif kind=='clipboard':
        shape('board','roundRect',-6.6,-8,13.2,16,blue)
        shape('paper','roundRect',-5.2,-6.3,10.4,12.8,light,None,0)
        shape('clip','roundRect',-3,-9,6,3,gold)
        for j in range(2):
            yy=-3.7+j*3.2
            shape('box '+str(j),'roundRect',-3.7,yy,2,2,teal,None,0)
            rule('row '+str(j),-.3,yy+.9,3.6,yy+.9,navy,.35)
        face(3)
    elif kind=='coding':
        shape('sheet','roundRect',-7,-8,14,16,blue)
        shape('paper','roundRect',-5.8,-6.7,11.6,13.4,light,None,0)
        for row,c in enumerate([teal,gold,pink]):
            for col in range(3):
                shape('cell '+str(row)+' '+str(col),'roundRect',-4.5+col*3.3,-5.1+row*3.2,2.5,2.4,c,None,0)
        face(4.2)
    elif kind=='context':
        for j,(x,y,c) in enumerate([(-7,-3,blue),(2,-3,teal)]):
            shape('body '+str(j),'roundRect',x,y,5,10,c)
            shape('head '+str(j),'ellipse',x-.5,y-5.5,6,6,peach)
            dot('eye a '+str(j),x+1,y-3,.35)
            dot('eye b '+str(j),x+3,y-3,.35)
    else:raise ValueError(kind)
