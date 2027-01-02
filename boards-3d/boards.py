import sys,os,random; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib import *
k,pct,smp=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); s=reset(1080,1350,smp,pct=pct)
random.seed(4)
# ---- boondi laddoo: many small drops packed on a ball
def laddoo_mesh(cols,n=430,r=.118):
    bm=bmesh.new(); ga=math.pi*(3-math.sqrt(5))
    for i in range(n):
        z=1-2*(i+.5)/n; q=math.sqrt(1-z*z); a=ga*i; d=.93+random.uniform(-.035,.04); rr=r*random.uniform(.82,1.15)
        res=bmesh.ops.create_icosphere(bm,subdivisions=2,radius=rr,matrix=Matrix.Translation((d*q*math.cos(a),d*q*math.sin(a),d*z)))
        mi=random.choices(range(len(cols)),[5,4,2])[0]
        for v in res['verts']:
            for f in v.link_faces: f.material_index=mi; f.smooth=True
    bmesh.ops.create_icosphere(bm,subdivisions=3,radius=.93)
    me=bpy.data.meshes.new('ld'); bm.to_mesh(me); bm.free()
    for c in cols: me.materials.append(c)
    return me
LM=laddoo_mesh([mat('#ffa818',.3,coat=.5),mat('#ff9205',.3,coat=.5),mat('#ffc23c',.3,coat=.5)])
def laddoo(loc,r,parent=None,nut=True):
    e=empty(loc,(random.uniform(-25,25),random.uniform(-25,25),random.uniform(0,360)),parent,r); o=bpy.data.objects.new('l',LM); bpy.context.collection.objects.link(o); o.parent=e; return e
def word(t,font,width,depth,m,loc,parent,bev=.02,maxh=None,track=1):
    c=bpy.data.curves.new('tx','FONT'); c.body=t; c.font=bpy.data.fonts.load(HERE+font+'.ttf'); c.size=2; c.extrude=depth/2; c.bevel_depth=bev; c.bevel_resolution=3; c.space_character=track; c.materials.append(m)
    o=bpy.data.objects.new('tx',c); bpy.context.collection.objects.link(o); bpy.context.view_layer.update()
    bb=[Vector(v) for v in o.bound_box]; x0,x1=min(v.x for v in bb),max(v.x for v in bb); y0,y1=min(v.y for v in bb),max(v.y for v in bb)
    f=width/(x1-x0)
    if maxh: f=min(f,maxh/(y1-y0))
    o.scale=(f,f,1); o.parent=parent; o.location=(loc[0]-f*(x0+x1)/2,loc[1]-f*(y0+y1)/2,loc[2]); return o,f,(x0,x1,y0,y1)
def board(frame,face,leg,tilt=-6,W=7.3,H=4.3):
    e=empty((0,.9,3.75),(90,0,tilt)); place(slab(W,H,.4,.4,frame,bev=.06),(0,0,-.3),parent=e); place(slab(W-.42,H-.42,.1,.28,face,bev=.03),(0,0,.1),parent=e)
    for x in(-2.5,2.5): cyl(.16,1.9,leg,(x,-H/2-.75,-.12),(90,0,0),e,bev=.02)
    return e
def plate(x,y,rr=1.15,pile=3):
    st=mat('#dfe0ea',.2,.95); cyl(rr,.07,st,(x,y,.05),bev=.03); ring(rr,.05,st,.12).location=(x,y,0)
    r=.47
    for i in range(3):
        a=R(90+120*i+12); laddoo((x+.53*math.cos(a),y+.53*math.sin(a),.09+r),r)
    laddoo((x,y,.09+r+.76),r)
def soft(lo=1,c2='#ffe9df'): light((-8,-8,12),(0,0,2.5),5,1500*lo); light((9,-9,7),(0,0,2.5),7,420*lo,c2); light((3,5,11),(0,0,3),4,600*lo)
BG=dict(bhoot='#ffcb3a',bank='#ffc1dc',shaadi='#b9adf7',app='#7fdcc0',sahi='#2d1b7c')[k]
cm=cove(BG,back=9).data.materials[0].node_tree.nodes['Principled BSDF']; cm.inputs['Emission Color'].default_value=srgb(BG); cm.inputs['Emission Strength'].default_value=.22
if k=='bhoot':
    dk=mat('#1a1420',.5,coat=.2); b=board(mat('#3a2a3f',.55),dk,dk,-6); m=mat('#e3122b',.22,coat=.9)
    word('Laddoo','Creepster_400Regular',5.0,.32,m,(0,.66,.38),b,maxh=1.6); word('House','Creepster_400Regular',4.3,.32,m,(0,-.98,.38),b,maxh=1.4)
    wb=mat('#ffffff',.6)  # cobweb in two corners
    for cx,cy,a0 in((-3.35,1.85,-90),(3.35,1.85,180)):
        for j in range(5): a=R(a0+22.5*j); tube([(cx,cy,.24),(cx+1.05*math.cos(a),cy+1.05*math.sin(a),.24)],.013,wb,b)
        for q in(.35,.62,.9):
            P=[]
            for j in range(4):
                for t in range(6):
                    u=t/6; a=R(a0+22.5*(j+u)); rr=q*(1-.16*math.sin(math.pi*u)); P.append((cx+rr*math.cos(a),cy+rr*math.sin(a),.24))
            a=R(a0+90); P.append((cx+q*math.cos(a),cy+q*math.sin(a),.24)); tube(P,.011,wb,b)
if k=='bank':
    nv=mat('#12265c',.35,coat=.4); b=board(mat('#c9a24b',.28,.95),nv,mat('#c9a24b',.28,.95),-6); m=mat('#e9c877',.24,.95)
    word('LADDOO','Cinzel_700Bold',5.6,.2,m,(0,.95,.3),b,bev=.015,track=1.05); word('HOUSE','Cinzel_700Bold',4.1,.2,m,(0,-.42,.3),b,bev=.015,track=1.05)
    for x in(-1.9,1.9): pass
    place(slab(5.4,.05,.05,.02,m),(0,.25,.2),parent=b); word('SINCE THIS MORNING','Cinzel_700Bold',5.0,.06,m,(0,-1.38,.24),b,bev=.0,track=1.15)
if k=='shaadi':
    mr=mat('#8a1030',.4,coat=.4); gd=mat('#f0c35a',.22,.95); b=board(gd,mr,gd,-6)
    word('Laddoo','GreatVibes_400Regular',5.0,.16,gd,(-.35,.42,.3),b,bev=.022,maxh=1.75); word('House','GreatVibes_400Regular',3.7,.16,gd,(.7,-1.16,.3),b,bev=.022,maxh=1.3)
    fl=[mat('#ff8a1e',.6),mat('#ffc22e',.6)]  # marigold string over the top edge
    def mari(x,y,z,r,m):
        for L,(q,n) in enumerate(((1,14),(.72,11),(.42,7))):
            for i in range(n):
                a=2*math.pi*i/n+L*.3; o=prim('uv_sphere',m,radius=r*.34,segments=12,ring_count=8); place(o,(x+r*q*.7*math.cos(a),y+r*q*.7*math.sin(a),z+r*.22*L),parent=b)
    for i in range(23):
        t=i/22; x=-3.6+7.2*t; u=(t*3)%1 if i<22 else 1; y=2.12-.5*math.sin(math.pi*u); mari(x,y,.42,.2,fl[i%2])
if k=='app':
    bk=mat('#0c1512',.25,coat=.6); b=board(mat('#26332f',.4,.3),bk,mat('#26332f',.4,.3),-6); g=mat('#3dff8b',.5,emit=1.6)
    word('LADDOO','PressStart2P_400Regular',5.9,.1,g,(0,.78,.26),b,bev=0); word('HOUSE','PressStart2P_400Regular',4.9,.1,g,(0,-.38,.26),b,bev=0)
    dim=mat('#1f5c3c',.5,emit=.3)
    for i in range(12): place(slab(.38,.36,.06,.03,g if i<8 else dim),(-2.7+.49*i,-1.45,.2),parent=b)
if k=='sahi':
    cr=mat('#fff3da',.45,coat=.3); rd=mat('#c2185b',.3,coat=.6); b=board(mat('#ffc24a',.35,coat=.5),cr,mat('#1b0f4d',.35,coat=.4),-6)
    m=rd
    o,f,bb=word('Ladd','Baloo2_800ExtraBold',3.45,.4,m,(-1.2,.78,.36),b,bev=.05); base=.78-f*(bb[3]-bb[2])/2
    laddoo((1.2,base+.63,.5),.63,b); laddoo((2.4,base+.63,.5),.63,b)
    word('House','Baloo2_800ExtraBold',4.3,.4,mat('#1b0f4d',.3,coat=.6),(0,-1.05,.36),b,bev=.05)
    plate(1.9,-2.7)
else: plate(1.9,-2.7)
soft(.9); cam((0,-16,4.5),(0,0,4.08),50)
s.render.filepath=HERE+f'out/{k}.png'; bpy.ops.render.render(write_still=True)
