"""3D covers for the blog, made with Blender.

  pip install bpy pillow uharfbuzz fonttools skia-pathops --break-system-packages
  python3 tools/covers/covers.py key 40 24      a quick, grainy preview
  python3 tools/covers/covers.py key 100 64     the final picture (a few minutes)

The preview only writes tools/covers/out/key.png. At 100 it also writes
img/blog/key.webp and img/blog/key.jpg. For a new cover add a block like
"if k=='key':" with a cove() in a colour that suits the article's tint,
one or two big simple objects, soft() light and a camera. Look at a preview
before the final render. Helpers are in lib.py.
Pictures inside an article work the same way. Give them a name with a dash, such as
shop-board-space: only the .webp is written. Put them in with picture() in tools/blog.py.
"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode=True; from lib import *
k,pct,smp=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); s=reset(1500,1000,smp,pct=pct); s.cycles.max_bounces=7
I,O,Yy,Wh='#1b0f4d','#ff5527','#ffc24a','#ffffff'
def rev(pr,m,v=96):
    bm=bmesh.new(); vs=[bm.verts.new((r,0,z)) for r,z in pr]
    for a,b in zip(vs,vs[1:]): bm.edges.new((a,b))
    bmesh.ops.spin(bm,geom=bm.verts[:]+bm.edges[:],cent=(0,0,0),axis=(0,0,1),angle=2*math.pi,steps=v,use_duplicate=False); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-4); bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    me=bpy.data.meshes.new('r'); bm.to_mesh(me); bm.free(); me.shade_smooth(); me.materials.append(m); o=bpy.data.objects.new('r',me); bpy.context.collection.objects.link(o); return o
def solid(polys,depth,m,bev=.05,parent=None):
    c=bpy.data.curves.new('g','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=depth/2; c.bevel_depth=bev; c.bevel_resolution=5
    for pts in polys:
        sp=c.splines.new('POLY'); sp.points.add(len(pts)-1)
        for a,b in zip(sp.points,pts): a.co=(*b,0,1)
        sp.use_cyclic_u=True
    c.materials.append(m); o=bpy.data.objects.new('g',c); bpy.context.collection.objects.link(o); o.parent=parent; return o
circ=lambda r,x=0,y=0,n=72:[(x+r*math.cos(2*math.pi*i/n),y+r*math.sin(2*math.pi*i/n)) for i in range(n)]
def tick(sz,m,parent): return tube([(-.42*sz,.02*sz,0),(-.1*sz,-.3*sz,0),(.46*sz,.34*sz,0)],.1*sz,m,parent)
def soft(lo=1): light((-9,-5,12),(0,0,1),5,1500*lo); light((9,-9,7),(0,0,1.5),7,420*lo,'#ffe9df'); light((3,5,9),(0,0,2),4,500*lo)
if k=='pin':
    cove('#a08ff0'); m=mat(O,.28,coat=.6); R0=1.55; zc=3.75
    # map pin as one flat-sided solid, rounded: head circle joined to a point
    a0=36; pts=[(R0*math.cos(R(a)),R0*math.sin(R(a))) for a in range(-a0,181+a0,4)]; tip=(0,-3.35)
    o=solid([pts+[(-.12,-3.22),tip,(.12,-3.22)],circ(.62)],.75,m,.16); o.location=(0,0,zc); o.rotation_euler=(R(90),0,R(-12))
    cyl(.7,.16,mat(Wh,.3,coat=.4),(0,.12,zc),(90,0,-12),bev=.03)
    cyl(1.0,.06,mat('#8b78e6',.6),(0,0,.03),bev=.02)
    for i,x in enumerate((-4.1,-2.6,2.6,4.1,5.6) if 0 else (-4.5,-2.55,0,2.55,4.5)):
        y=-2.3+.16*x*x*.35; e=empty((x,y if x else -2.9,.62),(78,0,-x*3)); cyl(.6,.2,mat(I,.35,coat=.5),(0,0,0),parent=e,bev=.05); t=tick(.62,mat(Yy,.35),e); t.location=(0,0,.13)
    soft(); cam((0,-15.5,5.0),(0,0,2.35),43)
if k=='key':
    cove('#ffbd38',back=40); m=mat(I,.3,coat=.6); e=empty((.2,.25,.3),(0,0,24))
    solid([circ(1.75,-3.1),circ(.95,-3.1)],.34,m,.1,e)
    sh=[(-1.6,-.34),(4.3,-.34),(4.6,0),(4.3,.34),(-1.6,.34)]; solid([sh],.34,m,.09,e)
    for x,l in((2.35,1.15),(3.35,1.5)): solid([[(x,-.2),(x+.62,-.2),(x+.62,-l),(x,-l)]],.3,m,.08,e)
    r=ring(.62,.07,mat('#e9e6f5',.2,.9),0); r.location=(-2.55,-2.72,.42); r.rotation_euler=(R(9),0,0)
    g=empty((-1.05,-3.55,.12),(0,0,-9)); tg=[(-2.0,0),(-1.35,.95),(1.9,.95),(1.9,-.95),(-1.35,-.95)]; solid([tg,circ(.2,-1.35)],.16,mat(O,.4,coat=.3),.07,g)
    t=text('.in',1.45,.1,mat(Wh,.4),font='mona',bev=.01,parent=g); t.location=(.42,.05,.15)
    soft(.8); cam((0,-10.5,13.2),(.05,-.55,0),46)
if k=='card':
    cove('#ff9fc9'); ed=mat('#ffffff',.5)
    a=place(slab(5.6,3.2,.09,.16,tex(HERE+'tex/c1.png',.35,coat=.3),mat(I,.4)),(-1.75,.9,1.72),(82,0,16)); b=place(slab(5.6,3.2,.09,.16,tex(HERE+'tex/c2.png',.45),ed),(1.75,-1.15,1.7),(80,0,-13))
    for i in range(6): place(slab(2.9,1.66,.07,.1,mat(Yy if i%2 else O,.45),ed),(-4.3,-2.3,.0+.08*i),(0,0,22+i*5))
    soft(.95); cam((0,-15.5,5.0),(-.35,0,1.65),47)
if k=='list':
    cove('#aab4f4',back=40); e=empty((-.5,.2,0),(0,0,9)); place(slab(5.5,7.0,.2,.3,mat(I,.35,coat=.5),bev=.04),(0,0,0),parent=e); place(slab(4.9,6.42,.04,.1,tex(HERE+'tex/ck.png',.6),mat(Wh,.6)),(0,-.16,.21),parent=e)
    cl=mat('#e9e6f5',.22,.85); place(slab(2.1,.62,.24,.12,cl,bev=.04),(0,3.2,.22),parent=e); place(slab(1.0,.7,.2,.3,cl,bev=.04),(0,3.55,.2),parent=e)
    p=empty((3.75,-.9,.16),(18,0,68)); cyl(.17,4.6,mat(Yy,.35,coat=.4),(0,0,0),(0,90,0),p,v=6)
    w=prim('cone',mat('#e8bd8a',.7),radius1=.17,radius2=.05,depth=.6,vertices=24); place(w,(2.6,0,0),(0,90,0),p); t=prim('cone',mat('#2a1a20',.5),radius1=.05,radius2=.006,depth=.18,vertices=16); place(t,(2.98,0,0),(0,90,0),p)
    cyl(.175,.3,mat('#cfcfd4',.25,.9),(-2.42,0,0),(0,90,0),p); cyl(.165,.3,mat('#ff8fb4',.7),(-2.7,0,0),(0,90,0),p,bev=.04)
    soft(.9); cam((0,-7.5,14.8),(.35,-.15,0),47)
if k=='star':
    cove('#2c1a78'); m=mat('#ffb81f',.25,coat=.7)
    def star(r):
        v=[(r*(1 if i%2==0 else .5)*math.cos(R(90+36*i)),r*(1 if i%2==0 else .5)*math.sin(R(90+36*i))) for i in range(10)]; o=[]
        for i in range(10):  # round the points
            a,b,c=Vector(v[i-1]),Vector(v[i]),Vector(v[(i+1)%10]); d=.3 if i%2==0 else .16; p,q=b+(a-b)*d,b+(c-b)*d
            o+=[tuple((1-t)**2*p+2*(1-t)*t*b+t*t*q) for t in(0,.2,.4,.6,.8,1)]
        return o
    for i,(x,y,r,tl) in enumerate(((-4.9,.7,1.05,10),(-2.6,.1,1.3,5),(0,-.35,1.62,0),(2.6,.1,1.3,-5),(4.9,.7,1.05,-10))):
        o=solid([star(r)],.42,m,.13); o.location=(x,y,r*.84+.05); o.rotation_euler=(R(86),R(tl),R(-x*3))
    light((-8,-8,11),(0,0,1),5,2100); light((9,-8,7),(0,0,1.5),6,900,'#ffb9d8'); light((0,6,9),(0,0,2),5,1400,'#b9a9ff'); cam((0,-15.5,4.4),(0,0,1.6),42)
if k=='board':
    cove('#5bd3a6',back=14); wh=mat(Wh,.3,coat=.5); nv=mat(I,.32,coat=.5); dk=mat('#2a1a66',.3,coat=.6)
    b=empty((.35,1.2,.62),(90,0,-7))  # the board, its own x and y are across and up
    place(slab(9.4,5.0,.36,.42,mat(O,.35,coat=.5),bev=.05),(0,2.5,-.2),parent=b); place(slab(8.9,4.5,.12,.3,nv,bev=.03),(0,2.5,.14),parent=b)
    for x in(-3.3,3.3): place(slab(.5,1.2,.3,.1,dk,bev=.04),(x,-.1,-.2),parent=b)
    a=text('Aa',5.3,.5,mat(Yy,.3,coat=.6),bev=.045,align='LEFT',parent=b); a.location=(-2.3,2.42,.55)
    for x in(-2.6,0,2.6):  # lamps over the top edge
        tube([(x,4.9,0)]+[(x,5.0+.62*math.sin(R(t)),.62-.62*math.cos(R(t))) for t in range(0,181,15)],.055,wh,b)
        h=rev([(.1,.2),(.16,.17),(.3,.05),(.42,-.16),(.39,-.16),(.27,.03),(.1,.13)],wh); h.parent=b; h.location=(x,4.92,1.24); h.rotation_euler=(R(-72),0,0)
        g=prim('uv_sphere',mat('#fff1b8',.4,emit=2.2),radius=.17,segments=24,ring_count=12); place(g,(x,4.8,1.28),parent=b)
    # tape measure standing in front, its blade run up beside the letters
    place(slab(.62,4.05,.03,.02,tex(HERE+'tex/tape.png',.4,coat=.3),mat(Yy,.4)),(-3.25,2.35,.62),parent=b)
    place(slab(.7,.1,.16,.03,mat('#e9e6f5',.22,.85),bev=.02),(-3.25,4.4,.54),parent=b)
    c=empty((-3.1,-.55,.86),(90,0,-7)); place(slab(1.75,1.65,.8,.42,mat(O,.32,coat=.6),bev=.1),(0,0,-.1),parent=c); cyl(.52,.1,wh,(0,0,.72),parent=c,bev=.03); cyl(.3,.1,nv,(0,0,.78),parent=c,bev=.03)
    soft(.95); light((7,-10,3),(1.5,0,2.5),4,260,'#fff3d6'); cam((0,-15.5,4.5),(.3,0,3.2),42.5)

# ---- Pictures that go inside an article: a dash in the name means only the .webp is written
if k=='shop-board-space':
    cove('#98a4f2',back=12); wh=mat(Wh,.4)
    for y,z,t,rim in((.9,4.55,'sb-busy',mat(Wh,.35,coat=.5)),(-.5,1.55,'sb-clean',mat(O,.35,coat=.5))):
        b=empty((0,y,z),(90,0,-3)); place(slab(9.3,2.94,.3,.2,rim,bev=.05),(0,0,-.2),parent=b); place(slab(9.0,2.7,.06,.1,tex(HERE+f'tex/{t}.png',.45,coat=.2),rim),(0,0,.1),parent=b)
        c=empty((4.45,1.22,.34),(0,0,0),b); cyl(.52,.18,mat('#c23000' if y>0 else '#1f9d6b',.35,coat=.5),(0,0,0),parent=c,bev=.05)
        if y>0:
            for a in(45,-45): tube([(-.24*math.cos(R(a)),-.24*math.sin(R(a)),.13),(.24*math.cos(R(a)),.24*math.sin(R(a)),.13)],.06,wh,c)
        else: q=tick(.56,wh,c); q.location=(-.01,0,.13)
    soft(1); cam((0,-16,4.2),(0,0,3.05),48)
if k=='hindi-letter-height':
    cove('#5bd3a6',back=12); wh=mat(Wh,.45,coat=.3); nv=mat(I,.3,coat=.6); b=empty((0,.4,.3),(90,0,0))
    place(slab(10.4,5.9,.3,.35,wh,bev=.05),(0,2.95,-.3),parent=b); y0=1.75
    w,top,base=hindi('कुर्ती',4.1,.4,nv,parent=b); w.location=(.55,y0,.34); lo,hi=y0+base,y0+top
    place(slab(9.3,hi-lo,.04,.06,mat('#ffc24a',.5)),(0,(lo+hi)/2,.02),parent=b)  # the part to measure
    o=mat(O,.35,coat=.5); x=-3.75; tube([(x,lo+.4,.3),(x,hi-.4,.3)],.13,o,b)
    for y,d in((lo,1),(hi,-1)):
        h=solid([[(0,0),(.36,.52*d),(-.36,.52*d)]],.16,o,.04,b); h.location=(x,y+.05*d,.3)
    soft(1.15); cam((-1.6,-16,3.6),(0,0,3.1),47)

if k=='chai':
    s.render.resolution_x=1600; s.render.resolution_y=1300; s.cycles.max_bounces=12; s.cycles.transmission_bounces=10
    cove('#ff8a55',back=12)
    gm=mat('#ffffff',.02); b=gm.node_tree.nodes['Principled BSDF']; b.inputs['Transmission Weight'].default_value=1; b.inputs['IOR'].default_value=1.14
    def ribbed(pr,m,amp,v=120):
        vs=[];fs=[]; n=len(pr)
        for r,z,w in pr:
            for i in range(v):
                a=2*math.pi*i/v; q=r+amp*w*(abs(math.cos(5*a))-.6); vs.append((q*math.cos(a),q*math.sin(a),z))
        for j in range(n-1):
            for i in range(v): fs.append((j*v+i,j*v+(i+1)%v,(j+1)*v+(i+1)%v,(j+1)*v+i))
        fs.append(tuple(range(v))[::-1]); fs.append(tuple((n-1)*v+i for i in range(v)))
        me=bpy.data.meshes.new('gl'); me.from_pydata(vs,[],fs); me.materials.append(m); me.shade_smooth(); o=bpy.data.objects.new('gl',me); bpy.context.collection.objects.link(o); return o
    def glass(x,y,sc):
        e=empty((x,y,0),scale=sc)
        ribbed([(.98,0,0),(1.0,.1,0),(1.03,.3,1),(1.2,1.9,1),(1.27,2.55,0),(1.34,3.5,0),(1.36,3.56,0),(1.3,3.56,0),(1.28,3.5,0),(1.2,2.55,0),(1.12,1.9,.9),(.94,.3,.9),(.9,.15,0)],gm,.09).parent=e
        ribbed([(.89,.16,0),(.93,.31,.9),(1.11,1.9,.9),(1.19,2.55,0),(1.235,2.98,0)],mat('#cd8750',.5,emit=.66),.09).parent=e
        cyl(1.235,.02,mat('#d99c66',.6,emit=.3),(0,0,2.985),parent=e)
        for i in range(17):
            a=i*2.4; q=1.17-.05*(i%3); o=prim('uv_sphere',mat('#f3d2ab',.5,emit=.35),radius=.035+.012*(i%4),segments=16,ring_count=8); place(o,(q*math.cos(a),q*math.sin(a),3.0),parent=e)
    glass(.1,.3,1.18)
    bi=mat('#dd9a4e',.75); dk=mat('#a9652a',.8)
    def biscuit(loc,rot):
        e=empty(loc,rot); place(slab(2.5,1.55,.24,.22,bi,bev=.05),parent=e); place(slab(2.16,1.22,.03,.14,mat('#e8ae66',.75),bi),(0,0,.225),parent=e)
        for i in range(5):
            for j in range(3): cyl(.045,.02,dk,(-.8+.4*i,-.36+.36*j,.258),parent=e,v=20)
    biscuit((2.35,-1.75,0),(0,0,-16)); biscuit((2.7,-1.2,.22),(0,13,12))
    light((-8,-3,10),(0,0,2),5,1700); light((8,-8,6),(0,0,2),6,420,'#ffe0cc'); light((3,8,8),(0,0,2.5),4,1100,'#ffd9b8'); cam((0,-15,6.6),(.55,0,1.75),58)
s.render.filepath=HERE+f'out/{k}.png'; bpy.ops.render.render(write_still=True)
if pct==100:
    from PIL import Image
    im=Image.open(s.render.filepath).convert('RGB'); D=HERE+'../../img/blog/'; im.save(D+k+'.webp',quality=82,method=6)
    if '-' in k: sys.exit()
    w,h=im.size; hh=int(w*630/1200); y=int((h-hh)*.57); im.crop((0,y,w,y+hh)).resize((1200,630),Image.LANCZOS).save(D+k+'.jpg',quality=84)
