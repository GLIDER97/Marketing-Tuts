import bpy, math, random
import numpy as np
from mathutils import Vector
S=bpy.context.scene; CLAY=False
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    global S; S=bpy.context.scene; MATS.clear()
MATS={}
def lin(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)+(1,)
def mat(col,rough=.5,sss=0,sheen=0,metal=0,coat=0,bump=0,bscale=40,emit=0,stretch=None,clay=None,trans=0,ior=1.45):
    key=(col,rough,sss,sheen,metal,coat,bump,bscale,emit,stretch,trans,CLAY)
    if key in MATS: return MATS[key]
    m=bpy.data.materials.new('m'); m.use_nodes=True; nt=m.node_tree; b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED')
    def s(n,v):
        if n in b.inputs: b.inputs[n].default_value=v
    s('Base Color',lin(col)); s('Roughness',rough); s('Metallic',metal); s('IOR',ior)
    use_clay=CLAY and not emit and clay is not False
    if use_clay:
        s('Roughness',.62); s('Metallic',0); s('Subsurface Weight',.12); s('Subsurface Radius',(.06,.04,.03)); s('Specular IOR Level',.35)
    else:
        if sss: s('Subsurface Weight',sss); s('Subsurface Radius',(.12,.05,.03)); s('Subsurface Scale',1.0)
        s('Sheen Weight',sheen); s('Coat Weight',coat); s('Coat Roughness',.08); s('Transmission Weight',trans)
    if emit: s('Emission Color',lin(col)); s('Emission Strength',emit)
    tc=nt.nodes.new('ShaderNodeTexCoord'); L=nt.links
    if use_clay:
        n1=nt.nodes.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=3.2; n1.inputs['Detail'].default_value=2
        n2=nt.nodes.new('ShaderNodeTexWave'); n2.wave_type='RINGS'; n2.inputs['Scale'].default_value=9; n2.inputs['Distortion'].default_value=9; n2.inputs['Detail'].default_value=2; n2.inputs['Detail Scale'].default_value=.6
        for n in(n1,n2): L.new(tc.outputs['Object'],n.inputs['Vector'])
        b1=nt.nodes.new('ShaderNodeBump'); b1.inputs['Strength'].default_value=.8; b1.inputs['Distance'].default_value=.14
        b2=nt.nodes.new('ShaderNodeBump'); b2.inputs['Strength'].default_value=.17; b2.inputs['Distance'].default_value=.016
        L.new(n1.outputs[0],b1.inputs['Height']); L.new(n2.outputs['Fac'] if 'Fac' in n2.outputs else n2.outputs[1],b2.inputs['Height']); L.new(b1.outputs[0],b2.inputs['Normal']); L.new(b2.outputs[0],b.inputs['Normal'])
    elif bump:
        n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=bscale; n.inputs['Detail'].default_value=4
        if stretch:
            mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=stretch; L.new(tc.outputs['Object'],mp.inputs[0]); L.new(mp.outputs[0],n.inputs['Vector'])
        else: L.new(tc.outputs['Object'],n.inputs['Vector'])
        b1=nt.nodes.new('ShaderNodeBump'); b1.inputs['Strength'].default_value=bump; b1.inputs['Distance'].default_value=.03; L.new(n.outputs[0],b1.inputs['Height']); L.new(b1.outputs[0],b.inputs['Normal'])
    MATS[key]=m; return m
def obj(name,v,f,m,smooth=True,parent=None):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(map(float,p)) for p in v],[],f); me.update()
    o=bpy.data.objects.new(name,me); S.collection.objects.link(o)
    if m: me.materials.append(m)
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if parent: o.parent=parent
    return o
def ball(c,r,m,fn=None,n=48,parent=None,name='ball'):
    r=(r,r,r) if isinstance(r,(int,float)) else r; v=[];f=[]; a=n;b=n//2
    for j in range(b+1):
        t=math.pi*j/b
        for i in range(a):
            p=2*math.pi*i/a; q=np.array([math.sin(t)*math.cos(p),math.sin(t)*math.sin(p),math.cos(t)])
            if fn: q=fn(q)
            v.append((c[0]+q[0]*r[0],c[1]+q[1]*r[1],c[2]+q[2]*r[2]))
    for j in range(b):
        for i in range(a): f.append((j*a+i,(j+1)*a+i,(j+1)*a+(i+1)%a,j*a+(i+1)%a))
    return obj(name,v,f,m,parent=parent)
def tube(pts,rad,m,res=10,parent=None,name='tube',flat=1,smooth=True):
    """smooth tapered tube through points; rad: list or number"""
    P=[Vector(p) for p in pts]; N=len(P); R=rad if isinstance(rad,(list,tuple)) else [rad]*N
    out=[];rr=[]
    for i in range(N-1):
        p0,p1,p2,p3=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,N-1)]
        for k in range(res):
            t=k/res; t2=t*t;t3=t2*t
            out.append(.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t2+(3*p1-p0-3*p2+p3)*t3)); rr.append(R[i]+(R[i+1]-R[i])*(t*t*(3-2*t)))
    out.append(P[-1]); rr.append(R[-1]); v=[];f=[];k=20
    up=Vector((0,0,1))
    for i,p in enumerate(out):
        d=(out[min(i+1,len(out)-1)]-out[max(i-1,0)]).normalized(); a=d.cross(up)
        if a.length<.05: a=d.cross(Vector((0,1,0)))
        a.normalize(); b=a.cross(d).normalized()
        for j in range(k):
            t=2*math.pi*j/k; v.append(p+a*math.cos(t)*rr[i]*flat+b*math.sin(t)*rr[i])
    for i in range(len(out)-1):
        for j in range(k): f.append((i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j))
    f.append(tuple(range(k-1,-1,-1))); f.append(tuple((len(out)-1)*k+j for j in range(k)))
    return obj(name,v,f,m,parent=parent,smooth=smooth)
def weld(objs,m,vox=.03,sm=8):
    """melt several shapes into one smooth body"""
    for o in bpy.context.selected_objects: o.select_set(False)
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active=objs[0]; bpy.ops.object.join(); o=bpy.context.active_object
    r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=vox; r.use_smooth_shade=True
    s=o.modifiers.new('s','SMOOTH'); s.factor=.5; s.iterations=sm
    o.data.materials.clear(); o.data.materials.append(m); return o
def group(objs,loc,rot=(0,0,0),k=1):
    e=bpy.data.objects.new('g',None); S.collection.objects.link(e)
    for o in objs:
        if o.parent is None: o.parent=e
    e.location=loc; e.rotation_euler=rot; e.scale=(k,k,k); return e
def area(loc,target,size,power,col='#ffffff'):
    l=bpy.data.lights.new('a','AREA'); l.size=size; l.energy=power; l.color=lin(col)[:3]
    o=bpy.data.objects.new('a',l); o.location=loc; o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(o); return o
def camera(loc,target,lens=50,focus=None,f=2.8):
    c=bpy.data.cameras.new('c'); c.lens=lens; c.sensor_fit='VERTICAL'; c.sensor_height=36
    o=bpy.data.objects.new('c',c); o.location=loc; o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(o); S.camera=o
    if focus: c.dof.use_dof=True; c.dof.focus_distance=focus; c.dof.aperture_fstop=f
def render(path,w=1080,h=1920,samples=48,world='#3a2030',ws=.5):
    W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; bg=next(n for n in W.node_tree.nodes if n.type=='BACKGROUND'); bg.inputs[0].default_value=lin(world); bg.inputs[1].default_value=ws
    r=S.render; r.engine='CYCLES'; r.resolution_x=w; r.resolution_y=h; r.resolution_percentage=100; r.filepath=path; r.image_settings.file_format='PNG'
    c=S.cycles; c.device='CPU'; c.samples=samples; c.use_denoising=True; c.max_bounces=6; c.use_adaptive_sampling=True; c.adaptive_threshold=.03
    S.view_settings.view_transform='Khronos PBR Neutral' if 'Khronos PBR Neutral' in [i.name for i in type(S.view_settings).bl_rna.properties['view_transform'].enum_items] or True else 'Standard'
    if globals().get('EV'):
        r.engine='BLENDER_EEVEE'; S.eevee.taa_render_samples=16
    bpy.ops.render.render(write_still=True)
