import bpy,bmesh,math,sys,os
HERE=os.path.dirname(os.path.abspath(__file__))+'/'
from mathutils import Vector,Matrix
R=math.radians
def srgb(h):
    h=h.lstrip('#'); f=lambda c:(c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4); return tuple(f(int(h[i:i+2],16)/255) for i in(0,2,4))+(1,)
C,S,Y,W,K='#1d3fd8','#cfe2ff','#ffcf3f','#ffffff','#0e1a4a'
PINK='#ffc6da'
def reset(w,h,samples=96,transparent=False,pct=100):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene; r=s.render; r.engine='CYCLES'; s.cycles.samples=samples; s.cycles.use_denoising=True; s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.02
    s.cycles.max_bounces=6; s.cycles.caustics_reflective=False; s.cycles.caustics_refractive=False
    r.resolution_x,r.resolution_y,r.resolution_percentage=w,h,pct; r.film_transparent=transparent
    s.view_settings.view_transform='Khronos PBR Neutral'; s.view_settings.look='None'
    w_=bpy.data.worlds.new('w'); s.world=w_; w_.use_nodes=True; w_.node_tree.nodes['Background'].inputs[0].default_value=(1,.96,.95,1); w_.node_tree.nodes['Background'].inputs[1].default_value=.55
    return s
_m={}
def mat(col,rough=.45,metal=0,coat=0,name=None,emit=0,alpha=1):
    m=bpy.data.materials.new(name or col); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=srgb(col); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['Coat Weight'].default_value=coat
    if emit: b.inputs['Emission Color'].default_value=srgb(col); b.inputs['Emission Strength'].default_value=emit
    return m
def tex(img,rough=.5,emit=0,coat=0):
    m=bpy.data.materials.new(img); m.use_nodes=True; n=m.node_tree; b=n.nodes['Principled BSDF']; t=n.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(img if '/' in img else HERE+f'tex/{img}.png'); t.extension='EXTEND'
    b.inputs['Roughness'].default_value=rough; b.inputs['Coat Weight'].default_value=coat
    if emit:
        b.inputs['Base Color'].default_value=(0,0,0,1); b.inputs['Specular IOR Level'].default_value=.25; n.links.new(t.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=emit
    else: n.links.new(t.outputs[0],b.inputs['Base Color'])
    return m
def slab(w,h,t,r,top,side=None,bev=.0,seg=10,bottom=None):
    """rounded slab in the XY plane, z from 0 to t, picture on its top face"""
    r=min(r,w/2-1e-4,h/2-1e-4); pts=[]
    for cx,cy,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for i in range(seg+1):
            a=R(a0+90*i/seg); pts.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    me=bpy.data.meshes.new('slab'); bm=bmesh.new(); f=bm.faces.new([bm.verts.new((x,y,0)) for x,y in pts]); 
    e=bmesh.ops.extrude_face_region(bm,geom=[f]); bmesh.ops.translate(bm,verts=[v for v in e['geom'] if isinstance(v,bmesh.types.BMVert)],vec=(0,0,t)); bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    if bev:
        ed=[x for x in bm.edges if abs(x.verts[0].co.z-x.verts[1].co.z)<1e-6]; bmesh.ops.bevel(bm,geom=ed,offset=bev,segments=3,profile=.5,affect='EDGES')
    uv=bm.loops.layers.uv.new()
    zt=max(v.co.z for v in bm.verts)
    for f in bm.faces:
        up=f.normal.z>.99 and all(abs(v.co.z-zt)<1e-5 for v in f.verts); dn=f.normal.z<-.99
        f.material_index=0 if up else (2 if dn and bottom else 1); f.smooth=not(up or dn)
        for l in f.loops: l[uv].uv=(l.vert.co.x/w+.5,l.vert.co.y/h+.5)
    bm.to_mesh(me); bm.free(); me.materials.append(top); me.materials.append(side or top)
    if bottom: me.materials.append(bottom)
    o=bpy.data.objects.new('slab',me); bpy.context.collection.objects.link(o); return o
def place(o,loc=(0,0,0),rot=(0,0,0),parent=None,scale=1):
    o.location=loc; o.rotation_euler=[R(a) for a in rot]; o.scale=(scale,)*3 if not isinstance(scale,tuple) else scale
    if parent: o.parent=parent
    return o
def empty(loc=(0,0,0),rot=(0,0,0),parent=None,scale=1):
    o=bpy.data.objects.new('e',None); bpy.context.collection.objects.link(o); return place(o,loc,rot,parent,scale)
def prim(kind,m,smooth=True,**k):
    getattr(bpy.ops.mesh,f'primitive_{kind}_add')(**k); o=bpy.context.object; o.data.materials.append(m)
    if smooth: o.data.shade_smooth()
    return o
def cyl(r,h,m,loc=(0,0,0),rot=(0,0,0),parent=None,v=64,bev=0):
    o=prim('cylinder',m,smooth=False,radius=r,depth=h,vertices=v)
    if bev:
        b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=4; b.limit_method='ANGLE'
    o.data.shade_auto_smooth() if hasattr(o.data,'shade_auto_smooth') else None
    for f in o.data.polygons: f.use_smooth=len(f.vertices)<10
    return place(o,loc,rot,parent)
def tube(pts,r,m,parent=None,closed=False,smooth=False):
    c=bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=4; c.use_fill_caps=True
    s=c.splines.new('POLY'); s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts): p.co=(*q,1)
    s.use_cyclic_u=closed; c.materials.append(m); o=bpy.data.objects.new('t',c); bpy.context.collection.objects.link(o); o.parent=parent; return o
def ring(rad,r,m,z=0,parent=None): return tube([(rad*math.cos(2*math.pi*i/96),rad*math.sin(2*math.pi*i/96),z) for i in range(96)],r,m,parent,True)
BL=[((4,-6),(-22,-16),(-58,-44),(-34,-84)),((-34,-84),(-14,-102),(38,-88),(42,-52)),((42,-52),(44,-30),(24,-14),(4,-6))]
def blade_pts(n=14):
    o=[]
    for a,b,c,d in BL:
        for i in range(n):
            t=i/n; o.append(tuple((1-t)**3*a[k]+3*(1-t)**2*t*b[k]+3*(1-t)*t*t*c[k]+t**3*d[k] for k in(0,1)))
    return [(x/100,-y/100) for x,y in o]
def mark3d(size,depth,m,hub,parent=None,bev=.02,twist=0,rot=0):
    e=empty(parent=parent,scale=size)
    for k in range(3):
        c=bpy.data.curves.new('b','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=depth/size/2; c.bevel_depth=bev; c.bevel_resolution=4
        s=c.splines.new('POLY'); P=blade_pts(); s.points.add(len(P)-1)
        for p,q in zip(s.points,P): p.co=(*q,0,1)
        s.use_cyclic_u=True; c.materials.append(m); o=bpy.data.objects.new('b',c); bpy.context.collection.objects.link(o)
        h=empty((0,0,0),(0,0,-120*k+rot),e); o.parent=h
        if twist: o.rotation_euler=(0,R(twist),0)
    if hub: cyl(.17,depth/size+.07,hub,(0,0,.02),parent=e,bev=.02)
    return e
_font={}
def text(s,size,depth,m,font='mona',bev=.0,align='CENTER',parent=None):
    c=bpy.data.curves.new('tx','FONT'); c.body=s; c.font=bpy.data.fonts.load(HERE+f'{font}.ttf'); c.size=size; c.extrude=depth/2; c.bevel_depth=bev; c.bevel_resolution=3; c.align_x=align; c.align_y='CENTER'; c.materials.append(m)
    o=bpy.data.objects.new('tx',c); bpy.context.collection.objects.link(o); o.parent=parent; return o
def cove(col,rough=.7,depth=9,width=60,back=9,height=30,rad=5):
    """seamless studio background: floor at z=0, wall at y=back"""
    m=mat(col,rough); pr=[(-40,0)]+[(back-rad+rad*math.sin(R(a)),rad-rad*math.cos(R(a))) for a in range(0,91,5)]+[(back,height)]
    v=[];f=[]
    for y,z in pr: v+=[(-width,y,z),(width,y,z)]
    for i in range(len(pr)-1): f.append((2*i,2*i+1,2*i+3,2*i+2))
    me=bpy.data.meshes.new('c'); me.from_pydata(v,[],f); me.materials.append(m); me.shade_smooth(); o=bpy.data.objects.new('cove',me); bpy.context.collection.objects.link(o); return o
def light(loc,target,size,power,col='#ffffff'):
    l=bpy.data.lights.new('l','AREA'); l.shape='DISK'; l.size=size; l.energy=power; l.color=srgb(col)[:3]; o=bpy.data.objects.new('l',l); bpy.context.collection.objects.link(o); o.location=loc
    o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def cam(loc,target,lens=70,shift=(0,0),dof=None,level=False):
    c=bpy.data.cameras.new('c'); c.lens=lens; c.shift_x,c.shift_y=shift; o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); o.location=loc
    o.rotation_euler=(R(90),0,0) if level else (Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    if dof: c.dof.use_dof=True; c.dof.focus_distance=(Vector(target)-Vector(loc)).length; c.dof.aperture_fstop=dof
    bpy.context.scene.camera=o; return o

def hindi(s,size,depth,m,parent=None,bev=.03,font='anek'):
    """Hindi in 3D. Blender does not join Hindi letters correctly, so the shapes are worked out here.
    Gives the word, centred, and the heights of the top line and of the foot of the letters."""
    import uharfbuzz as hb; from fontTools.ttLib import TTFont; from fontTools.pens.basePen import BasePen
    path=HERE+font+'.ttf'; F=TTFont(path); gs=F.getGlyphSet(); order=F.getGlyphOrder(); k=size/F['head'].unitsPerEm
    class P(BasePen):
        def __init__(z): super().__init__(gs); z.c=[]
        def _moveTo(z,p): z.c.append([p])
        def _lineTo(z,p): z.c[-1].append(p)
        def _curveToOne(z,b,c,d):
            a=z.c[-1][-1]; z.c[-1]+=[tuple((1-t)**3*a[i]+3*(1-t)**2*t*b[i]+3*(1-t)*t*t*c[i]+t**3*d[i] for i in(0,1)) for t in(j/10 for j in range(1,11))]
    def shape(x):
        b=hb.Buffer(); b.add_str(x); b.guess_segment_properties(); hb.shape(hb.Font(hb.Face(hb.Blob.from_file_path(path))),b); return b
    def outline(g): q=P(); gs[g].draw(q); return q.c
    import pathops; b=shape(s); W=sum(p.x_advance for p in b.glyph_positions); e=empty(parent=parent); x=-W/2; word=pathops.Path()
    for i,p in zip(b.glyph_infos,b.glyph_positions):
        q=word.getPen(glyphSet=gs)
        for c in outline(order[i.codepoint]):
            c=[(x+p.x_offset+u,p.y_offset+v) for u,v in(c[:-1] if c[0]==c[-1] else c)]; q.moveTo(c[0]); [q.lineTo(a) for a in c[1:]]; q.closePath()
        x+=p.x_advance
    word.simplify(fix_winding=True,keep_starting_points=False)  # join the letters along the top line
    c=bpy.data.curves.new('h','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=depth/2; c.bevel_depth=bev; c.offset=-bev/2; c.bevel_resolution=3; c.materials.append(m)
    for con in word.contours:
        pts=[a[0] for _,a in con.segments if a]
        if len(pts)<3: continue
        if pts[0]==pts[-1]: pts=pts[:-1]
        sp=c.splines.new('POLY'); sp.points.add(len(pts)-1); sp.use_cyclic_u=True
        for a,(u,v) in zip(sp.points,pts): a.co=(u*k,v*k,0,1)
    o=bpy.data.objects.new('h',c); bpy.context.collection.objects.link(o); o.parent=e
    ys=[v for g in shape('\u0915\u093e').glyph_infos[-1:] for c in outline(order[g.codepoint]) for _,v in c]
    return e,max(ys)*k,min(ys)*k
