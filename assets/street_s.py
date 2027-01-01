import sys; sys.path.insert(0,'/tmp/w'); from lib import *
import random; random.seed(3)
pct,smp=int(sys.argv[1]),int(sys.argv[2]); ON=sys.argv[3]=='on'; s=reset(1080,1920,smp,pct=pct); s.cycles.max_bounces=7
bg=s.world.node_tree.nodes['Background']; bg.inputs[0].default_value=srgb('#6a64d8'); bg.inputs[1].default_value=.62
GZ=0
# wet street: dark, glossy, softly uneven
m=mat('#1a1440',.16); n=m.node_tree; nz=n.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=1.3; nz.inputs['Detail'].default_value=5; rr=n.nodes.new('ShaderNodeMapRange'); rr.inputs[3].default_value=.05; rr.inputs[4].default_value=.42; n.links.new(nz.outputs[0],rr.inputs[0]); n.links.new(rr.outputs[0],n.nodes['Principled BSDF'].inputs['Roughness'])
bp=n.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.05; n2=n.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=6; n.links.new(n2.outputs[0],bp.inputs['Height']); n.links.new(bp.outputs[0],n.nodes['Principled BSDF'].inputs['Normal'])
place(slab(80,40,.01,.01,m),(0,-18,-.011))
wall=mat('#5a3fa0',.8); trim=mat('#4a3390',.6); step=mat('#54469c',.7)
def box(w,d,h,x,y,z,mt,bev=.03): return place(slab(w,d,h,.02,mt,bev=bev,seg=2),(x,y,z))
def shutter(x,w,h,z,col,letter=None):
    mt=mat(col,.42,.15); pr=[]; k=int(h/.13)
    for i in range(k):
        for a in range(7): pr.append((-.05*math.sin(math.pi*a/7),z+.13*(i+a/7)))
    v=[];f=[]
    for y,zz in pr: v+=[(x-w/2,.25+y,zz),(x+w/2,.25+y,zz)]
    for i in range(len(pr)-1): f.append((2*i,2*i+1,2*i+3,2*i+2))
    me=bpy.data.meshes.new('s'); me.from_pydata(v,[],f); me.materials.append(mt); o=bpy.data.objects.new('s',me); bpy.context.collection.objects.link(o)
    box(w,.12,.16,x,.2,z,mat('#b9b6d8',.3,.8)); cyl(.09,.12,mat('#d8d4ee',.25,.9),(x,.1,z+.08),(90,0,0))
# one long building: bays at these centres, widths
OX,OW,OH,SZ=4.15,8.3,4.95,.34      # the open shop
bays=[(-3.55,5.6,'#e8a51e'),(-10.0,5.6,'#d93a6a'),(-16.4,5.6,'#169a8c'),(11.8,5.6,'#169a8c'),(18.2,5.6,'#e8a51e')]
edges=[]
for x,w,c in bays:
    shutter(x,w,3.7,SZ,c); box(w+.5,.5,.9,x,.1,4.12,mat(c,.5),.04)     # board
    box(w+.9,1.0,.1,x,-.25,5.06,trim)
xs=sorted([(x-w/2,x+w/2) for x,w,_ in bays]+[(OX-OW/2,OX+OW/2)])
for (a,b),(c,d) in zip(xs,xs[1:]): box(c-b,.7,15,(b+c)/2,.35,0,wall,.02)
for x,w,_ in bays: box(w+.1,.5,11,x,.45,4.0,wall,0)
box(OW+.1,.5,11,OX,.45,SZ+OH,wall,0)
box(60,2.2,SZ,0,-.4,0,step,.04)
box(60,.9,.16,0,-.05,7.15,trim)
for x in():
    lit=x in(11.2,); g=mat('#ffb36b' if lit else '#2b2370',.2,emit=1.0 if lit else 0); box(1.35,.1,1.8,x,.18,7.75,g); box(1.55,.16,.1,x,.1,7.66,trim)
# the open shop: frame, glowing window, neon line, sign
pk=mat('#ff8fc0',.4,emit=5) if ON else mat('#8a6a94',.3,coat=.4)
fr=mat('#ff4a1c',.3,coat=.5)
for X in(OX-OW/2+.09,OX+OW/2-.09): box(.18,.6,OH,X,-.02,SZ,fr)
box(OW,.6,.18,OX,-.02,SZ+OH-.18,fr)
if ON:
    em=mat('#fff1dc',.5,emit=3.1); w=slab(OW-.36,OH-.18,.02,.01,em); place(w,(OX,.0,SZ+(OH-.18)/2),(90,0,0))
else: shutter(OX,OW-.3,OH-.2,SZ,'#ff6a3d')
sg=slab(OW+.7,1.12,.34,.2,mat('#2a0a3c',.3,coat=.6),mat('#ff4a1c',.35,coat=.3),bev=.03); place(sg,(OX,.0,SZ+OH+.74),(90,0,0))
def neon(w,h,z,y,m,r=.035):
    R_=.22; p=[]
    for cx,cz,a0 in((w/2-R_,h/2-R_,0),(-w/2+R_,h/2-R_,90),(-w/2+R_,-h/2+R_,180),(w/2-R_,-h/2+R_,270)):
        p+=[(OX+cx+R_*math.cos(R(a0+t)),y,z+cz+R_*math.sin(R(a0+t))) for t in range(0,91,15)]
    tube(p,r,m,None,True)
neon(OW+.42,.86,SZ+OH+.74,-.40,pk)
# awning lamps washing the sign
# street furniture, kept quiet
pot=mat('#ff8fb4',.5); lf=mat('#1fa37a',.5)
def plant(x,y,sc=1):
    e=empty((x,y,SZ),scale=sc); cyl(.3,.55,pot,(0,0,.27),parent=e,bev=.03)
    for i in range(19):
        a=i*137.5; tl=14+i*3; g=empty((0,0,.52),(0,0,a),e); L=slab(.17,.95,.015,.08,lf,seg=6); place(L,(0,.46*math.cos(R(90-tl))+.03,.46*math.sin(R(90-tl))),(90-tl,0,0),g)
plant(OX-OW/2-.45,-1.05,1.05); plant(OX+OW/2+.45,-1.05,.9)
st=mat('#ffcf3f',.35,coat=.4)
for x in(-1.9,-1.15):
    cyl(.3,.07,st,(x,-1.05,SZ+.62),bev=.02)
    for a in(45,135,225,315): tube([(x+.2*math.cos(R(a)),-1.05+.2*math.sin(R(a)),SZ+.6),(x+.3*math.cos(R(a)),-1.05+.3*math.sin(R(a)),SZ)],.025,st)
# light: spill from the window, moon from the left, soft pink from the right
if ON: light((OX,-1.0,3.0),(OX,-9,-1.5),4,520,'#ffb27a'); light((OX,-5,2.2),(OX-.1,0,6.2),3,150,'#ff9a6b')
light((-17,-20,15),(-5,0,2.5),8,4600,'#b9b4ff'); light((17,-10,8),(9,0,3),6,620,'#ff6fae')
FW=10.3; X0,Z0=OX,3.35; D=46; cz=2.6
cam((X0,-D,Z0+cz),None,36*D/FW*(1080/1920),(0,-cz/(FW*1.77778)),level=True)
from bpy_extras.object_utils import world_to_camera_view as wv
bpy.context.view_layer.update(); c=s.camera
for nm,a,b in(('WIN',(OX-OW/2+.18,-.02,SZ+OH-.18),(OX+OW/2-.18,-.02,SZ)),('SIGN',(OX-OW/2-.2,-.34,SZ+OH+1.2),(OX+OW/2+.2,-.34,SZ+OH+.28))):
    p,q=wv(s,c,Vector(a)),wv(s,c,Vector(b)); print('SCREEN',nm,'left:%.3f%%;top:%.3f%%;width:%.3f%%;height:%.3f%%'%(p.x*100,(1-p.y)*100,(q.x-p.x)*100,(p.y-q.y)*100))
s.render.filepath=f'/tmp/ig/st-{sys.argv[3]}.png'; bpy.ops.render.render(write_still=True)
