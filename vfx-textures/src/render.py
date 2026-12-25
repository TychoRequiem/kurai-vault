"""Run with Blender 5.3 -b --factory-startup --python render.py"""
from pathlib import Path
import bpy
import numpy as np
from numpy import sin, cos, exp, hypot, maximum as mx, pi
out=Path(__file__).resolve().parents[1]
tau=2*pi
# Procedural masks in plane space, supersampled before shading.
v=(np.arange(512,dtype=float)+.5)/256-1
x,y=np.meshgrid(v,v)
r=hypot(x,y)
a=np.arctan2(y,x)
def sat(z): return np.clip(z,0,1)
def smooth(z):
    z=sat(z)
    return z*z*(3-2*z)
def band(z,w): return exp(-(z/w)**2)
def flame_burst(i):
    p=tau*i/16
    h=(y+.8)/1.62
    u=x-.103*sin(8*h-p)*h-.055*sin(15*h-2*p)*h
    d=-2
    for j in range(-2,3):
        q=p+j*2.35
        l=.93-.155*abs(j)+.065*sin(q)
        f=h/l
        b=.194*j*(1-.18*f)+.09*sin(8*f-q)*f+.045*sin(14*f-2*q)*f
        w=(.30-.04*abs(j))*(1-f)**2+.064*sin(pi*f)
        w*=smooth(f*4+.08)**.5
        d=mx(d,np.minimum(np.minimum(w-abs(u-b),(l-h)*.56),h*2-.08*j*j))
    d+=.018*sin(19*x+9*h-p)*sin(21*h-2*p)
    core=.31*(1-h*1.52)-abs(u+.04*sin(h*13-p))
    alpha=.24*band(np.minimum(d,0),.087)+.72*smooth((d+.019)/.038)
    light=.53+.21*smooth((d-.04)/.022)+.26*smooth((core+.01)/.02)
    for j in range(6):
        f=(i/16+j*.317)%1
        z=hypot((x-(-1)**j*(.53+.12*sin(j+f*4))-.35*(y-(f-.22)))*2,y-(f-.22))
        alpha=mx(alpha,.95*smooth((.07*sin(pi*f)-z)/.022))
    return light,alpha*smooth((.97-abs(y))/.12)
def energy_orb(i):
    p=tau*i/16
    t=a-p+3.6*r+.25*sin(3*a-2*p+5*r)
    glow=1.2*band(r,.335)
    z=.24*band(r,.68)+glow+.75*band(r-.69,.024)
    for n,radius,width,speed in [(3,.50,.118,1),(4,.625,.067,-2),(5,.805,.033,2)]:
        q=n*t+p*speed
        z+=band(r-radius-.094*sin(q),width*(.58+.42*cos(q))+.006)*(.77+.21*cos(q))
    z+=.55*band(r-.708,.062)
    return .58+.42*sat(z),sat(z)*smooth((.98-r)/.12)
def impact_burst(i):
    f=i/15
    s=.25+.75*(1-(1-min(1,f*3))**3)
    u=r/s
    z=band(u,.46*(1-f)**3+.001)
    rng=np.random.default_rng(42)
    for j in range(26):
        t=tau*(j+rng.uniform(-.26,.26))/26
        length=rng.uniform(.51,.96) if j%2 else rng.uniform(.32,.68)
        b=x*cos(t)+y*sin(t)
        c=abs(y*cos(t)-x*sin(t))
        start=(.68+.21*sin(j*77))*f**.8
        w=(length*s-b)*rng.uniform(.06,.18)
        z=mx(z,smooth((w-c+.008)/.017)*smooth((b-start)/.065))
        z=mx(z,band(c,.013)*band(b-length*(.35+.68*f**.45),.07)*f*2)
    return .72+.28*sat(z*2),sat(z+.29*band(r,.5*s))*smooth((1-f)*1.6)*smooth((1-r)*16)
def shockwave_ring(i):
    f=i/15
    radius=.11+.815*(1-(1-f)**1.65)
    d=r-radius
    w=.015+.05*(1-f)**3
    z=smooth((w-abs(d))/.012)+.67*band(d+.15*radius,.009)+.38*band(d,.061)+.22*band(d+.07,.084)
    return .62+.38*sat(z),sat(z)*smooth((1-f)*1.9)*smooth((1-r)*18)
def stream_flow(i):
    p=tau*i/16
    q=pi*x*(256/255)-p
    u=y-.049*sin(2*q+p)-.022*sin(4*q)
    z=.4*band(u,.39)+.63*band(u,.09+.025*cos(3*q))
    for j in range(1,19):
        h=q*(1+j%3)+j*13.7
        b=u-(-1)**j*(.035*j+.062*sin(q+j)+.024*sin(h+p))
        k=.5+.5*cos(h)
        z+=band(b,.004+(.025+.019*sin(2*j))*k)*k**2*.91
    return .6+.4*sat(z),sat(z)*smooth((1-abs(y))*5)
def smoke_puff(i):
    f=i/15
    s=.19+.81*(1-(1-f)**2.4)
    X=x/s
    Y=(y+.18*(1-f))/s
    def wave(k):
        return (sin(k*X+2*f)*cos(k*Y-3*f)+sin(k*(.62*X+.83*Y)+f)*cos(k*(.91*X-.54*Y)))*.5
    noise=.066*wave(12)+.027*wave(27)+.013*wave(56)
    d=.52-hypot(X,Y)+noise
    light=.44+.16*Y+.13*wave(7)
    for j in range(10):
        t=tau*j/10+.25*f
        b=.44+.075*sin(j*13.2+f*3)
        dx=X-b*cos(t)
        dy=Y-b*sin(t)
        edge=.308+.066*cos(j*4)-hypot(dx,dy)+noise
        light+=smooth((edge+.025)/.056)*smooth((edge-d+.1)/.2)*(.16+.27*dy-.13*dx)
        d=mx(d,edge)
    return sat(light+.13*band(d-.07,.055)),smooth((d+.095)/.18)*smooth((1-f)*1.3)*smooth((.99-r)/.12)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.render.engine='BLENDER_EEVEE'
sc.render.film_transparent=True
sc.render.resolution_x=sc.render.resolution_y=1024
sc.render.resolution_percentage=100
sc.render.image_settings.file_format='PNG'
sc.render.image_settings.color_mode='RGBA'
sc.render.image_settings.compression=100
sc.view_settings.view_transform='Standard'
sc.render.dither_intensity=0
sc.eevee.taa_render_samples=1
bpy.ops.object.camera_add(location=(0,0,3))
sc.camera=bpy.context.object
sc.camera.data.type='ORTHO'
sc.camera.data.ortho_scale=2
bpy.ops.mesh.primitive_plane_add()
mat=bpy.data.materials.new('Jutsu')
bpy.context.object.data.materials.append(mat)
mat.use_nodes=True
mat.surface_render_method='BLENDED'
nodes=mat.node_tree.nodes
nodes.clear()
link=mat.node_tree.links.new
def node(name): return nodes.new('ShaderNode'+name)
tex=node('TexImage')
tex.interpolation='Closest'
img=bpy.data.images.new('Masks',1024,1024,float_buffer=True)
img.colorspace_settings.name='Non-Color'
tex.image=img
split=node('SeparateColor')
link(tex.outputs[0],split.inputs[0])
emit=node('Emission')
link(split.outputs[0],emit.inputs[1])
mix=node('MixShader')
link(split.outputs[1],mix.inputs[0])
link(node('BsdfTransparent').outputs[0],mix.inputs[1])
link(emit.outputs[0],mix.inputs[2])
link(mix.outputs[0],node('OutputMaterial').inputs[0])
for fn in [flame_burst,energy_orb,impact_burst,shockwave_ring,stream_flow,smoke_puff]:
    atlas=np.ones((1024,1024,4),np.float32)
    for i in range(16):
        L,A=fn(i)
        def avg(m): return m.reshape(256,2,256,2).mean((1,3))
        row,col=3-i//4,i%4
        tile=atlas[row*256:row*256+256,col*256:col*256+256]
        tile[:,:,0]=avg(L**2.2*A)/np.maximum(avg(A),1e-8)
        tile[:,:,1]=avg(A)
    img.pixels.foreach_set(atlas.ravel())
    img.update()
    sc.render.filepath=str(out/(fn.__name__+'.png'))
    bpy.ops.render.render(write_still=True)

