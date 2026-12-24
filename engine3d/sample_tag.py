import sys,time,glob; import kit; from kit import *
from PIL import Image,ImageDraw,ImageFont
out=sys.argv[1]; smp=int(sys.argv[2]); pct=float(sys.argv[3]); reset(); S=kit.S
def eyes(x,y,z,e,gap,look,lid=0,skin=None,tilt=0):
    for s in(-1,1):
        ex=x+s*gap; R=Vector((e,e*.8,e*1.12)); d=Vector((look[0],-1,look[1])).normalized()
        at=lambda k:(ex+d.x*R.x*k,y+d.y*R.y*k,z+d.z*R.z*k)
        ball((ex,y,z),(e,e*.8,e*1.12),mat('#fbf8f2',.12,coat=.8)); ball(at(.80),(e*.56,e*.25,e*.58),mat('#3a1d10',.15,coat=1),n=32); ball(at(.93),(e*.32,e*.16,e*.34),mat('#0b0605',.08,coat=1),n=28)
        ball((at(1.0)[0]-e*.2,at(1.0)[1]-.02,at(1.0)[2]+e*.28),e*.12,mat('#ffffff',.1,emit=2),n=16)
def texmat(img,rough=.8,bump=.0):
    m=bpy.data.materials.new('t'); m.use_nodes=True; nt=m.node_tree; b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); im=nt.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(img); nt.links.new(im.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough
    n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=60; bb=nt.nodes.new('ShaderNodeBump'); bb.inputs['Strength'].default_value=.12; nt.links.new(n.outputs[0],bb.inputs['Height']); nt.links.new(bb.outputs[0],b.inputs['Normal']); return m
def slab(pts,y0,y1,m,uv=None,bev=.02):
    n=len(pts); v=[(x,y0,z) for x,z in pts]+[(x,y1,z) for x,z in pts]; f=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]
    o=obj('slab',v,f,m,smooth=False)
    if uv:
        l=o.data.uv_layers.new(); x0,x1,z0,z1=uv
        for p in o.data.polygons:
            for li in p.loop_indices: c=o.data.vertices[o.data.loops[li].vertex_index].co; l.data[li].uv=((c.x-x0)/(x1-x0),(c.z-z0)/(z1-z0))
    if bev: q=o.modifiers.new('b','BEVEL'); q.width=bev; q.segments=3; q.limit_method='ANGLE'
    return o
# the price tag: craft paper, prices printed on it
W,H=900,1300; im=Image.new('RGB',(W,H),'#d9ab6c'); d=ImageDraw.Draw(im); import random as R; R.seed(2)
for i in range(9000): x,y=R.random()*W,R.random()*H; k=R.randint(-16,16); d.line((x,y,x+R.randint(-14,14),y+R.randint(-5,5)),fill=(217+k,171+k,108+k),width=1)
D='node_modules/@fontsource/anek-devanagari/files/anek-devanagari-latin-800-normal.woff'; E=D.replace('latin-800','latin-ext-800')
def price(y,num,size,col):
    a=ImageFont.truetype(E,size); b=ImageFont.truetype(D,size); w1=d.textlength('₹',font=a); w2=d.textlength(num,font=b); x=(W-w1-w2)/2
    d.text((x,y),'₹',font=a,fill=col,anchor='ls'); d.text((x+w1,y),num,font=b,fill=col,anchor='ls'); return x,x+w1+w2
x0,x1=price(925,'20,000',170,'#4a2a18'); d.line((x0-25,900,x1+25,840),fill='#de3526',width=22); price(1165,'10,000',225,'#de3526'); im.save('work/tag.png')
p=[(-.9,-1.35),(.9,-1.35),(.9,.85),(.45,1.35),(-.45,1.35),(-.9,.85)]
tag=slab(p,-.04,.04,texmat(__import__('os').path.abspath('work/tag.png')),(-.9,.9,-1.35,1.35),.015)
tag.location=(-.25,0,1.40); tag.rotation_euler=(-.10,0,.10)
eyes(-.25,-.12,1.78,.27,.31,(.55,.02)); b=mat('#2a1710',.5,bump=.4)
for s in(-1,1): tube([(-.25+s*.12,-.30,2.20+(.10 if s else 0)),(-.25+s*.33,-.32,2.22),(-.25+s*.56,-.24,2.10)],[.035,.055,.02],b)
ball((-.25,-.13,1.36),(.13,.06,.15),mat('#3a0f0f',.4)); ball((-.25,-.16,1.30),(.08,.05,.06),mat('#e8604f',.4))
ring=[(-.25+.13*math.cos(a),-.05,2.55+.13*math.sin(a)) for a in [2*math.pi*j/16 for j in range(17)]]; tube(ring,.03,mat('#d9a441',.25,metal=1),res=3)
tube([(-.25,-.05,2.55),(-.32,-.25,2.95),(-.10,.1,3.5),(-.2,.3,4.6)],[.022]*4,mat('#de3526',.8,bump=.6,bscale=80))
# arms and hands thrown up
for s in(-1,1):
    tube([(-.25+s*.88,-.02,1.25),(-.25+s*1.18,-.18,1.30),(-.25+s*1.22,-.30,1.72)],[.045,.045,.045],b); ball((-.25+s*1.22,-.31,1.80),(.12,.09,.12),mat('#fffaf0',.6))
    for k in range(4): tube([(-.25+s*1.22,-.31,1.84),(-.25+s*1.22+(k-1.5)*.10,-.33,2.03-.03*abs(k-1.5))],[.045,.032],mat('#fffaf0',.6))
# scissors coming from the right
st=mat('#cfd3da',.16,metal=1,bump=.05); rd=mat('#c9271c',.3,coat=.8)
def blade(sg,ang):
    q=slab([(0,-.10),(1.75,-.02),(1.78,.0),(1.70,.05),(0,.13)],-.02,.02,st,bev=.012); hl=[]
    a1=tube([(0,0,0),(-.35,0,-.10*sg),(-.62,0,-.30*sg)],[.10,.10,.10],rd); rr=[(-1.02+.40*math.cos(a),0,-.40*sg+.27*math.sin(a)) for a in [2*math.pi*j/20 for j in range(21)]]; a2=tube(rr,.085,rd,res=3)
    return group([q,a1,a2],(1.16,-.38+.045*sg,.86),(0,math.pi+ang,0) if False else (0,ang,0),.78)
for sg,a in((1,.36),(-1,-.36)):
    g=blade(sg,a); g.rotation_euler=(0,a+.62,math.pi)
ball((1.16,-.47,.86),(.09,.05,.09),mat('#d9a441',.2,metal=1))
# chai glass
prof=[(.0,.0),(.40,.0),(.43,.05),(.44,.5),(.50,1.05),(.52,1.10),(.48,1.10),(.40,.52),(.385,.14),(0,.12)]
def lathe(prof,c,m,rib=0):
    n=96; v=[];f=[]
    for r,z in prof:
        for i in range(n):
            a=2*math.pi*i/n; k=r*(1+(rib*math.cos(a*12) if .04<z<.75 and r>.42 else 0)); v.append((c[0]+k*math.cos(a),c[1]+k*math.sin(a),c[2]+z))
    for j in range(len(prof)-1):
        for i in range(n): f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    return obj('l',v,f,m)
lathe(prof,(1.22,1.5,0),mat('#ffffff',.02,trans=1,ior=1.45),.03); lathe([(0,.13),(.375,.15),(.39,.52),(.45,.90),(0,.90)],(1.22,1.5,0),mat('#b5713a',.25,sss=.4)); lathe([(.30,.90),(.45,.915),(.44,.90)],(1.22,1.5,0),mat('#e2b98a',.5))
# parle-style biscuit stack without any brand
for i in range(3): o=slab([(-.42,-.26),(.42,-.26),(.42,.26),(-.42,.26)],-.045,.045,mat('#d99a4e',.8,bump=.5,bscale=25),bev=.03); o.rotation_euler=(math.pi/2,0,.2*i-.1); o.location=(-1.75,1.3,.06+.10*i)
# counter and wall
m=bpy.data.materials.new('wood'); m.use_nodes=True; nt=m.node_tree; b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.6,7,7); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=2.4; n.inputs['Detail'].default_value=8; n.inputs['Distortion'].default_value=.6; cr=nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color=lin('#4a2410'); cr.color_ramp.elements[1].color=lin('#a8622e'); cr.color_ramp.elements[0].position=.3; cr.color_ramp.elements[1].position=.72
for a,c in((tc.outputs['Object'],mp.inputs[0]),(mp.outputs[0],n.inputs['Vector']),(n.outputs[0],cr.inputs[0]),(cr.outputs[0],b.inputs['Base Color'])): nt.links.new(a,c)
b.inputs['Roughness'].default_value=.32; b.inputs['Coat Weight'].default_value=.3
obj('table',[(-9,-6,0),(9,-6,0),(9,7,0),(-9,7,0)],[(0,1,2,3)],m,smooth=False)
obj('wall',[(-12,7,-2),(12,7,-2),(12,7,12),(-12,7,12)],[(0,1,2,3)],mat('#0c5f58',.8,bump=.3,bscale=3),smooth=False)
R.seed(5)
for sh in range(3):
    obj('shelf',[(-7,5.2,1.6+1.9*sh),(7,5.2,1.6+1.9*sh),(7,6.9,1.6+1.9*sh),(-7,6.9,1.6+1.9*sh)],[(0,1,2,3)],m,smooth=False)
    for i in range(12): X=-5.4+i*.98; lathe([(0,0),(.36,0),(.38,.1),(.38,.95),(.26,1.1),(.27,1.28),(0,1.28)],(X,5.8,1.6+1.9*sh),mat(R.choice(['#de3526','#f5a81c','#0e8a63','#fff4dd','#19a7b8','#e07b2a']),.3,coat=.6))
for i in range(16): ball((-5+i*.68,4.4,5.9-.5*math.sin(i*.8)**2),.07,mat('#ffcf7a',.3,emit=22),n=12)
area((-3.4,-3.6,4.8),(0,0,1.1),1.8,420,'#fff1dc'); area((3.8,-2.5,2.8),(0,0,1),2.6,120,'#ffd2a8'); area((2.2,2.8,4.2),(0,0,1.3),1.4,300,'#ffc98a')
camera((-.02,-10.4,2.3),(-.02,0,1.42),64,focus=10.4,f=1.1)
EV=False
t=time.time(); kit.EV=EV; render(out,int(1080*pct),int(1920*pct),smp,world='#ffd9b0',ws=.12); print('SECONDS',round(time.time()-t,1))
