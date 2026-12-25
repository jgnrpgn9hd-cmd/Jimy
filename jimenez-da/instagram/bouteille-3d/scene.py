import bpy,math,sys,numpy as np
from mathutils import Vector
from scipy.interpolate import PchipInterpolator as PI
mode=sys.argv[1];out=sys.argv[2];res=int(sys.argv[3]);spp=int(sys.argv[4]);ROT=math.radians(float(sys.argv[5]) if len(sys.argv)>5 else -24)
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
def mat(n,**k):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF']
    for a,v in k.items():b.inputs[a.replace('_',' ')].default_value=v
    return m,b
def rev(name,pr,m,seg=160,close=True):
    V=[];F=[];n=len(pr)
    for r,z in pr:
        for i in range(seg):t=2*math.pi*i/seg;V.append((r*math.sin(t),-r*math.cos(t),z))
    for j in range(n-1):
        for i in range(seg):k=(i+1)%seg;F.append((j*seg+i,j*seg+k,(j+1)*seg+k,(j+1)*seg+i))
    F.append(tuple(range(seg))[::-1]);F.append(tuple((n-1)*seg+i for i in range(seg)))
    me=bpy.data.meshes.new(name);me.from_pydata(V,[],F);me.update();o=bpy.data.objects.new(name,me);sc.collection.objects.link(o)
    for p in me.polygons:p.use_smooth=len(p.vertices)<5
    me.materials.append(m);return o
def rnd(p,k=5):
    p=np.array(p,float);t=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];s=np.linspace(0,t[-1],len(p)*k);return list(zip(PI(t,p[:,0])(s),PI(t,p[:,1])(s)))
body=[(1.45,.05),(1.62,0),(1.8,.05),(1.93,.17),(2.0,.34),(2.02,.55),(2.02,2),(2.02,4),(2.02,6),(2.02,6.85),(2.0,7.1),(1.94,7.33),(1.82,7.55),(1.65,7.74),(1.42,7.91),(1.15,8.03),(.93,8.1),(.8,8.18),(.75,8.3),(.74,8.5),(.74,8.9)]
g,b=mat('verre',Base_Color=(.34,.52,.24,1),Roughness=.035,IOR=1.5,Transmission_Weight=1.)
nt=g.node_tree;ab=nt.nodes.new('ShaderNodeVolumeAbsorption');ab.inputs['Color'].default_value=(.22,.62,.16,1);ab.inputs['Density'].default_value=.62;nt.links.new(ab.outputs[0],nt.nodes['Material Output'].inputs['Volume'])
# impression blanche sur le verre
tc=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(tc.outputs['Object'],sp.inputs[0])
def mth(op,a,b=None):
    n=nt.nodes.new('ShaderNodeMath');n.operation=op
    for i,x in enumerate((a,b)):
        if x is None:continue
        if isinstance(x,(int,float)):n.inputs[i].default_value=x
        else:nt.links.new(x,n.inputs[i])
    return n.outputs[0]
ang=mth('ARCTAN2',sp.outputs[0],mth('MULTIPLY',sp.outputs[1],-1.));uu=mth('ADD',mth('DIVIDE',ang,2*math.pi),.5);vv=mth('DIVIDE',sp.outputs[2],10.4)
cb=nt.nodes.new('ShaderNodeCombineXYZ');nt.links.new(uu,cb.inputs[0]);nt.links.new(vv,cb.inputs[1])
im=nt.nodes.new('ShaderNodeTexImage');im.image=bpy.data.images.load(bpy.path.abspath('/tmp/claude-0/s/235209592962/scratchpad/vid/b3/lab.png'));im.image.colorspace_settings.name='Non-Color';im.interpolation='Cubic';nt.links.new(cb.outputs[0],im.inputs[0])
wh=nt.nodes.new('ShaderNodeBsdfDiffuse');wh.inputs[0].default_value=(.86,.85,.80,1);mx=nt.nodes.new('ShaderNodeMixShader');geo=nt.nodes.new('ShaderNodeNewGeometry')
nt.links.new(mth('MULTIPLY',im.outputs[0],mth('SUBTRACT',1.,geo.outputs['Backfacing'])),mx.inputs[0]);nt.links.new(b.outputs[0],mx.inputs[1]);nt.links.new(wh.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],nt.nodes['Material Output'].inputs['Surface'])
P=[];bo=rev('verre',rnd(body),g);P.append(bo)
oi,_=mat('huile',Base_Color=(1,1,1,1),Roughness=0.,IOR=1.47,Transmission_Weight=1.);n=oi.node_tree;ab=n.nodes.new('ShaderNodeVolumeAbsorption');ab.inputs['Color'].default_value=(.66,.62,.08,1);ab.inputs['Density'].default_value=.42;n.links.new(ab.outputs[0],n.nodes['Material Output'].inputs['Volume'])
P.append(rev('huile',rnd([(1.3,.22),(1.7,.25),(1.86,.42),(1.9,.7),(1.9,4),(1.9,6.8),(1.87,7.05),(1.8,7.25)]),oi))
c,b=mat('bouchon',Base_Color=(.012,.011,.010,1),Roughness=.5);nt=c.node_tree
no=nt.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=14;bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.08;nt.links.new(no.outputs[0],bu.inputs['Height']);nt.links.new(bu.outputs[0],b.inputs['Normal'])
P.append(rev('col',[(.76,8.42),(.775,8.45),(.775,9.0),(.79,9.1),(.86,9.2),(.98,9.27),(1.05,9.33),(1.08,9.42),(1.085,9.6),(1.085,10.1),(1.08,10.24),(1.05,10.33),(1.0,10.37),(.9,10.38)],c))
t,b=mat('txt',Base_Color=(.012,.011,.010,1),Roughness=.5);nt=t.node_tree;tc=nt.nodes.new('ShaderNodeTexCoord');im=nt.nodes.new('ShaderNodeTexImage');im.image=bpy.data.images.load('/tmp/claude-0/s/235209592962/scratchpad/vid/b3/cap.png');im.image.colorspace_settings.name='Non-Color';nt.links.new(tc.outputs['UV'],im.inputs[0]);mr=nt.nodes.new('ShaderNodeMix');mr.data_type='RGBA';mr.inputs[6].default_value=(.012,.011,.010,1);mr.inputs[7].default_value=(.6,.58,.54,1);nt.links.new(im.outputs[0],mr.inputs[0]);nt.links.new(mr.outputs[2],b.inputs['Base Color'])
me=bpy.data.meshes.new('d');s=.92;me.from_pydata([(s*math.cos(i*math.pi/32),s*math.sin(i*math.pi/32),10.386) for i in range(64)],[],[tuple(range(64))]);uv=me.uv_layers.new()
for l in me.loops:co=me.vertices[l.vertex_index].co;uv.data[l.index].uv=(.5+co.x/2.17,.5+co.y/2.17)
me.materials.append(t);o=bpy.data.objects.new('d',me);sc.collection.objects.link(o);P.append(o)
for o in P:o.rotation_euler[2]=ROT
# decor pour les reflets
E=[]
def box(cx,cy,cz,lx,ly,lz,col,rz):
    m,_=mat('b',Base_Color=col+(1,),Roughness=.55);bpy.ops.mesh.primitive_cube_add(size=1,location=(cx,cy,cz),rotation=(0,0,rz));o=bpy.context.object;o.scale=(lx,ly,lz);o.data.materials.append(m);E.append(o);return o
bpy.ops.mesh.primitive_plane_add(size=1);G=bpy.context.object
if mode=='ombre':
    G.scale=(200,200,1);m,_=mat('w',Base_Color=(.8,.8,.8,1),Roughness=1.);G.data.materials.append(m)
else:
    G.scale=(16,16,1);G.rotation_euler[2]=.735;m,_=mat('carton',Base_Color=(.46,.25,.12,1),Roughness=.8);G.data.materials.append(m);E.append(G)
    vt=(.10,.24,.07);R=.735;d1=Vector((math.cos(R),math.sin(R),0));d2=Vector((-math.sin(R),math.cos(R),0))
    om,_=mat('ol',Base_Color=(.33,.36,.06,1),Roughness=.3);rng=np.random.default_rng(2);bpy.ops.mesh.primitive_uv_sphere_add(radius=.55,segments=20,ring_count=12);S0=bpy.context.object;S0.data.materials.append(om)
    for p in S0.data.polygons:p.use_smooth=True
    S0.location=(0,0,-60)
    def tray(c,lx,ly,z0,h):
        for s in(-1,1):
            q=c+d1*s*lx/2;box(q.x,q.y,z0+h/2,.18,ly,h,vt,R);q=c+d2*s*ly/2;box(q.x,q.y,z0+h/2,lx,.18,h,vt,R)
        box(c.x,c.y,z0+h*.3,lx,ly,.2,vt,R)
        for i in range(260):
            q=c+d1*rng.uniform(-.46,.46)*lx+d2*rng.uniform(-.46,.46)*ly;o=S0.copy();o.location=(q.x,q.y,z0+h*.72+rng.uniform(-.3,.35));o.scale=(1,1.0,1.2);o.rotation_euler=rng.uniform(0,6,3);sc.collection.objects.link(o);E.append(o)
    tray(Vector((-4.3,3.6,0)),6.6,9.5,0,2.4);tray(Vector((5.2,8.8,0)),7.5,13,2.6,2.6)
    bpy.ops.mesh.primitive_plane_add(size=300,location=(0,0,-9));o=bpy.context.object;m,_=mat('herbe',Base_Color=(.045,.075,.015,1),Roughness=1.);o.data.materials.append(m);E.append(o)
for o in E:o.visible_camera=False
# soleil du soir : gauche, un peu devant
L=bpy.data.lights.new('s','SUN');L.energy=5.2;L.angle=.02;L.color=(1,.74,.44);o=bpy.data.objects.new('s',L);sc.collection.objects.link(o);el=math.radians(30);d=Vector((math.cos(el)*.93,math.cos(el)*.37,-math.sin(el)));o.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
A=bpy.data.lights.new('a','AREA');A.shape='RECTANGLE';A.size=5;A.size_y=16;A.energy=2600;A.color=(1,.86,.62);oa=bpy.data.objects.new('a',A);sc.collection.objects.link(oa);oa.location=(-17,-16,13);oa.rotation_euler=(Vector((0,0,5))-oa.location).to_track_quat('-Z','Y').to_euler();oa.visible_diffuse=False;oa.visible_transmission=False;oa.visible_camera=False;oa.hide_render=(mode=='ombre')
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;nt=w.node_tree;bg=nt.nodes['Background'];tc=nt.nodes.new('ShaderNodeTexCoord');no=nt.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=1.7;no.inputs['Detail'].default_value=1.2;cr=nt.nodes.new('ShaderNodeValToRGB')
e=cr.color_ramp.elements;e[0].position=.40;e[0].color=(.012,.02,.005,1);e[1].position=.70;e[1].color=(1.6,1.5,1.0,1);q=e.new(.55);q.color=(.12,.15,.03,1)
nt.links.new(tc.outputs['Generated'],no.inputs['Vector']);nt.links.new(no.outputs[0],cr.inputs[0]);nt.links.new(cr.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.8
ca=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',ca);sc.collection.objects.link(co);sc.camera=co;D=125.;ce=math.radians(27);T=Vector((0,0,5.2));co.location=T+Vector((0,-math.cos(ce)*D,math.sin(ce)*D));co.rotation_euler=(T-co.location).to_track_quat('-Z','Y').to_euler();ca.angle=2*math.atan(700/46.2/2/D);ca.clip_end=1000
sc.render.engine='CYCLES';cy=sc.cycles;cy.samples=spp;cy.use_denoising=True;cy.max_bounces=16;cy.transmission_bounces=16;cy.caustics_refractive=True;cy.sample_clamp_indirect=6;sc.render.threads_mode='AUTO'
sc.render.film_transparent=(mode!='ombre');sc.render.resolution_x=sc.render.resolution_y=res;sc.view_settings.view_transform='Standard';sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA';sc.render.image_settings.color_depth='16';sc.render.filepath=out
bpy.ops.render.render(write_still=True)
