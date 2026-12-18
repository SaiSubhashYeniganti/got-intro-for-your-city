"""Charminar miniature. Scale is defined by opposite minaret axes 20 units apart.
The primary dimensions follow the reconstructed elevations. Ornament is procedural."""
from math import *
from array import array
from pathlib import Path
import numpy as np,json
stone,porcelain,gold,bronze,shadow,light,pearl,black,metal,glow=range(10)
folder=Path('assets/maquette');folder.mkdir(parents=True,exist_ok=True)
class Craft:
 def __init__(self):
  self.verts=array('f');self.faces=array('I');self.material=array('B');self.smoothing=array('B')
  self.basis()
 def basis(self,x=0,y=0,a=0):
  self.o=x,y;self.a=cos(a);self.b=sin(a)
 def local(self,x,y):
  return self.o[0]+self.a*x-self.b*y,self.o[1]+self.a*y+self.b*x
 def pt(self,x,y,z):
  ix=len(self.verts)//3
  self.verts.extend((self.o[0]+self.a*x-self.b*y,self.o[1]+self.a*y+self.b*x,z))
  return ix
 def tri(self,a,b,c,m,s=0):
  self.faces.extend((a,b,c));self.material.append(m);self.smoothing.append(s)
 def quad(self,a,b,c,d,m,s=0):
  self.tri(a,b,c,m,s);self.tri(a,c,d,m,s)
 def box(self,x,y,z,w,d,h,m=stone):
  a=[self.pt(x+i*w/2,y+j*d/2,k) for k in (z,z+h) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
  self.quad(a[3],a[2],a[1],a[0],m);self.quad(*a[4:],m)
  for i in range(4):
   j=(i+1)%4;self.quad(a[i],a[j],a[4+j],a[4+i],m)
 def lathe(self,x,y,z,prof,m=stone,n=48,smooth=1,phase=0):
  prev=None
  for p in prof:
   h,r=p[:2];col=p[2] if len(p)==3 else m
   new=[self.pt(x+r*cos(tau*k/n+phase),y+r*sin(tau*k/n+phase),z+h) for k in range(n)] if r>1.e-7 else [self.pt(x,y,z+h)]*n
   if prev:
    for i in range(n):
     j=(i+1)%n
     if new[i]==new[j]:self.tri(prev[i],prev[j],new[j],col,smooth)
     elif prev[i]==prev[j]:self.tri(prev[i],new[j],new[i],col,smooth)
     else:self.quad(prev[i],prev[j],new[j],new[i],col,smooth)
   prev=new
 def cylinder(self,x,y,z,r,h,m=stone,n=24,s=1):
  self.lathe(x,y,z,[(0,0),(0,r),(.012*h,r),(.988*h,r),(h,r),(h,0)],m,n,s)
 def sphere(self,x,y,z,r,h,m=stone,n=12,steps=7):
  self.lathe(x,y,z,[(h*sin(i*pi/steps-pi/2),r*cos(i*pi/steps-pi/2)) for i in range(steps+1)],m,n)
 def rail(self,p,q,r,m=gold,n=6):
  # Thin carved moulding in three dimensions.
  dx,dy,dz=(q[i]-p[i] for i in range(3));d=sqrt(dx*dx+dy*dy+dz*dz)
  if d<.00001:return
  dx/=d;dy/=d;dz/=d
  h=hypot(dx,dy);u=(-dy/h,dx/h,0) if h>1.e-6 else (1,0,0)
  v=(-dz*u[1],dz*u[0],dx*u[1]-dy*u[0])
  prev=None
  for k in range(n+1):
   a=tau*k/n
   m1=cos(a)*r;m2=sin(a)*r
   o=[m1*u[i]+m2*v[i] for i in range(3)]
   l=self.pt(*[p[i]+o[i] for i in range(3)]);j=self.pt(*[q[i]+o[i] for i in range(3)])
   if prev:self.quad(prev[0],l,j,prev[1],m,1)
   prev=(l,j)
 def streak(self,points,r,m=gold,n=5):
  for a,b in zip(points,points[1:]):self.rail(a,b,r,m,n)
 def ring(self,x,y,z,r,t,m=gold,n=48,sides=6):
  self.lathe(x,y,z,[(t*sin(tau*i/sides),r+t*cos(tau*i/sides)) for i in range(sides+1)],m,n)
 def dial(self,x,y,z,r,t,m,inner=0,n=40):
  last=None
  for j in range(n+1):
   a=tau*j/n
   new=[self.pt(x+h*sin(a),v,z+h*cos(a)) for h,v in [(r,y),(r,y+t),(inner,y+t),(inner,y)]]
   if last:
    for i in range(4):
     k=(i+1)%4;self.quad(last[i],new[i],new[k],last[k],m)
   last=new
 def blossom(self,x,y,z,r,m,n=12):
  for i in range(n):
   a=i*tau/n
   p=[self.pt(x+r*rad*sin(a+u/n),y,z+r*rad*cos(a+u/n)) for u,rad in [(0,.12),(-2.55,.57),(0,1),(2.55,.57)]]
   f=self.pt(x+.53*r*sin(a),y-r*.15,z+.53*r*cos(a))
   for k in range(4):self.tri(p[k-1],p[k],f,m)
  self.dial(x,y-.06*r,z,.21*r,.12*r,porcelain,n=12)
 def arch(self,x,y,z,w,h,d,m=stone,depth=0,trims=1,k=10,rise=None,lattice=False):
  # Two continuous, tangent cubic halves form the ogee.
  r=w*.5;top=z+h
  if rise is None:rise=min(h*.62,r*1.13)
  for sign in [-1,1]:
   shoulder=z+h-rise
   data=[(r,z),(r,shoulder)]
   for i in range(1,k+1):
    a=i/k;u=1-a
    xx=r*(u*u*u+3*u*u*a+3*u*a*a*.39)
    zz=shoulder+rise*(3*u*u*a*.611+3*u*a*a*.71+a*a*a)
    data.append((xx,zz))
   prev=None
   for i,(xx,zz) in enumerate(data):
    X=x+sign*xx;new=[self.pt(X,yy,zt) for yy,zt in [(y,zz),(y+d,zz),(y+d,top+.071*r),(y,top+.071*r)]]
    if i>1:
     for j,col in [(0,bronze if m!=shadow else shadow),(1,m),(2,m),(3,m)]:
      u=(j+1)%4
      if sign>0:self.quad(prev[j],new[j],new[u],prev[u],col)
      else:self.quad(prev[u],new[u],new[j],prev[j],col)
    if depth and prev:
     self.quad(self.pt(x,y+depth,old),self.pt(oldX,y+depth,old),self.pt(X,y+depth,zz),self.pt(x,y+depth,zz),shadow)
    oldX=X;old=zz;prev=new
   mould=[(.0,.039,porcelain)]
   if trims>1:mould.extend([(.064,.022,gold),(.135,.039,porcelain)])
   if trims>2:mould.extend([(.207,.021,gold),(.242,.012,bronze)])
   if trims>0:
    for off,rad,mat in mould:
     self.streak([(x+sign*xx*(1+off),y-r*.039,zz+(zz-z)/h*off*r*.84) for xx,zz in data],rad*r,mat,7)
  if lattice:
   for i in range(5):
    height=(h-rise)*.18*i+.095
    self.box(x,y+d*.69,z+height,w,.041,.023,gold)
   for j in range(5):
    self.box(x+(.2*j-.4)*w,y+d*.67,z,.024,.038,h-rise*.65,bronze)
 def band(self,z,r,h,m=porcelain,n=56):
  self.lathe(0,0,z,[(0,r*.921),(.11*h,.97*r),(.32*h,r),(.73*h,r),(.93*h,.993*r),(h,.963*r)],m,n)
 def finial(self,x,y,z,r):
  self.lathe(x,y,z,[(0,r),(.38*r,r),(.55*r,.42*r),(.9*r,.46*r),(1.17*r,.2*r),(3.44*r,.19*r),(5.38*r,.0)],gold,16)
  for dz,a in [(1.13,.557),(1.91,.483),(2.62,.296),(3.14,.205)]:self.sphere(x,y,z+dz*r,a*r,.81*a*r,gold,14)
 def save(self,name):
  a=np.frombuffer(self.verts,'f').reshape(-1,3)
  b=np.frombuffer(self.faces,'I').reshape(-1,3)
  np.savez(folder/(name+'.npz'),v=a,tri=b,m=np.frombuffer(self.material,'B'),s=np.frombuffer(self.smoothing,'B'))
  print(name,len(a),len(b),flush=True)
def base():
 # Square stage. Each of the exterior faces will be instanced four times in the Blender scene.
 a=Craft()
 for i in range(4):
  r=26.42-i*.474
  a.box(0,0,-.62+i*.158,r,r,.154,[bronze,gold,porcelain,stone][i])
 # Octagonal fountain under the four arches.
 n=12
 a.lathe(0,0,.01,[(0,0),(0,1.62),(.207,1.66),(.28,1.59),(.349,1.61),(.389,1.42),(.256,1.3),(.22,.0,black)],porcelain,n,0)
 a.ring(0,0,.34,1.536,.043,gold,24)
 a.lathe(0,0,.24,[(0,.45),(.095,.41),(.25,.201),(.62,.155),(.9,.441),(.963,.411),(1.097,.086),(1.226,0)],gold,24)
 for r in [2.08,2.171,2.45,3.213]:a.ring(0,0,.02,r,.022,gold,48)
 a.save('plaza')
def face():
 a=Craft();y=-11.122
 # Main gateway, pierced niches and rosettes.
 a.arch(0,y,0,8.274,9.012,2.935,stone,0,3,31,3.584)
 a.box(0,y+1.461,9.294,16.704,2.94,1.868,stone)
 for s in [-1,1]:
  a.box(s*4.81,y+1.469,0,1.36,2.934,9.416,stone)
  a.box(s*7.69,y+1.469,0,1.644,2.934,9.416,stone)
  for x in [5.28,7.132,7.819]:
   a.cylinder(x*s,y-.047,.115,.106,10.614,porcelain,12)
   for z in [.064,1.084,2.395,9.927,10.299]:a.cylinder(x*s,y-.047,z,.16,.077,gold,12)
  x=s*6.174
  for j in range(4):
   z=.255+j*2.527
   a.arch(x,y,z,1.139,1.844,2.68,stone,.61 if j<2 else 0,2,10,.447)
   a.box(x,y+1.476,z-.255,1.438,2.96,.268,stone)
   a.box(x,y+1.481,z+1.867,1.438,2.974,.496,stone)
   for ss in [-1,1]:a.box(x+ss*.639,y+1.481,z,.138,2.967,1.911,stone)
   a.blossom(x,y-.073,z+2.048,.17,gold,8)
   a.box(x,y-.047,z-.022,1.373,.173,.088,gold)
  a.dial(3.282*s,y-.097,9.497,.647,.168,bronze)
  a.dial(3.282*s,y-.141,9.497,.613,.101,gold,.541)
  a.blossom(3.282*s,y-.158,9.497,.518,porcelain,16)
 a.blossom(0,y-.186,10.027,.346,gold,12)
 for z,d,h,m in [(10.61,.185,.094,porcelain),(10.832,.287,.12,gold),(11.,.416,.214,porcelain),(11.262,.434,.095,gold)]:
  a.box(0,y+1.156,z,17.116,2.323+2*d,h,m)
 for i in range(-13,14):
  x=i*.614
  a.arch(x,y-.218,10.295,.564,.5,.277,porcelain,.238,1,5,.29)
  a.box(x+.286,y-.251,10.407,.084,.285,.41,porcelain)
 a.save('gate')
def arcade():
 a=Craft();y=-11.141
 # Three bays at either side of the clock.
 for j in range(-3,4):
  x=j*2.016
  if j:
   a.arch(x,y,11.53,1.524,2.472,1.309,stone,0,2,9,.614)
   a.box(x,y+.667,14.024,1.823,1.317,.553,stone)
   a.blossom(x,y-.058,14.312,.209,gold,9)
   for s in [-1,1]:
    a.blossom(x+s*.63,y-.06,14.199,.245,porcelain,12)
    a.box(x+s*.894,y+.636,11.344,.269,1.281,3.221,porcelain)
    a.box(x+s*.894,y+.523,12.956,.382,1.612,.137,gold)
   a.box(x,y-.038,11.503,1.69,.072,.069,bronze)
   a.box(x,y-.038,11.638,1.69,.074,.047,gold)
  else:
   a.box(0,y+.786,11.32,2.067,1.67,3.22,stone)
   z=13.141
   for k,(r,p,m) in enumerate([(.711,.131,porcelain),(.629,.207,gold),(.562,.216,black),(.46,.235,pearl)]):
    a.dial(0,y-p,z,r,.142,m,n=64)
   for i in range(12):
    h=tau*i/12
    a.rail((sin(h)*.354,y-.251,z+cos(h)*.354),(sin(h)*.448,y-.251,z+cos(h)*.448),.019,black)
   for q,r in [(-1,.282),(1.12,.398)]:a.rail((0,y-.305,z),(sin(q)*r,y-.304,z+cos(q)*r),.034,black)
 for z,d,h,m in [(11.18,.104,.229,porcelain),(11.375,.234,.082,gold),(14.52,.161,.121,porcelain),(14.686,.279,.101,gold),(15.048,.477,.163,porcelain),(15.21,.461,.074,gold),(15.3,.192,.519,stone),(15.799,.247,.161,porcelain)]:
  a.box(0,y+.61,z,17.041,1.225+2*d,h,m)
 for i in range(-18,19):
  x=i*.437
  a.box(x,y-.187,14.771,.206,.524,.332,bronze if i%2 else gold)
  a.blossom(x,y-.237,15.524,.183,porcelain,8)
 a.save('gallery')
def crown():
 a=Craft();y=-10.889
 for j in range(-8,9):
  if j==0:continue
  x=(abs(j)*.989+.353)*(-1 if j<0 else 1)
  a.arch(x,y,15.986,.706,1.346,.521,stone,.41,1,6,.385,True)
  a.box(x,y+.268,17.348,.995,.535,.45,stone)
  a.box(x+.418,y+.268,15.877,.141,.537,1.568,stone)
  a.box(x-.418,y+.268,15.877,.141,.537,1.568,stone)
  a.cylinder(x+.458,y,15.917,.062,1.815,porcelain,8)
 a.arch(0,y,15.972,1.476,1.756,.946,porcelain,0,2,14,.524)
 a.box(0,y+.51,17.796,17.695,1.494,.254,porcelain)
 a.box(0,y+.51,18.023,17.697,1.586,.081,gold)
 # Stone lattice of the roof parapet.
 for j in range(-8,9):
  x=j*1.
  a.box(x+.5,y+.34,18.096,.18,.353,1.143,porcelain)
  for s in [-1,1]:
   for k in range(-3,4):
    x0=max(-.413,-.5-.266*k);x1=min(.413,.5-.266*k)
    if x1-x0>.05:a.rail((x+x0,y+.294,18.652+s*(x0+.266*k)),(x+x1,y+.295,18.652+s*(x1+.266*k)),.04,porcelain,4)
 a.box(0,y+.34,19.181,17.683,.416,.151,porcelain)
 a.box(0,y+.315,19.327,17.689,.491,.054,gold)
 a.save('parapet')
 # The centre chhatri on the photographed elevation.
 a=Craft()
 for j in range(8):
  a.basis(a=tau*j/8)
  a.box(-.479,-1.194,18.024,.378,.437,2.634,porcelain)
  a.arch(0,-1.415,18.429,.563,1.622,.442,porcelain,0,1,7,.34)
  a.box(0,-1.242,20.021,1.161,.411,.664,porcelain)
 a.basis()
 a.lathe(0,0,20.48,[(0,1.49),(.13,1.59),(.24,1.489,gold),(.35,1.453),(.7,1.42),(1.11,1.233),(1.38,.942),(1.605,.609),(1.839,.161),(1.952,0)],porcelain)
 for j in range(18):
  a.basis(a=tau*j/18)
  a.streak([(0,-r,z+20.491) for z,r in [(.17,1.509),(.35,1.473),(.7,1.441),(1.11,1.254),(1.382,.961),(1.609,.627),(1.843,.163)]],.035,gold,5)
 a.basis();a.finial(0,0,22.281,.251)
 a.save('chhatri')
def minaret():
 a=Craft()
 a.lathe(0,0,0,[(0,0),(0,2.229),(.42,2.245),(.61,2.138),(.93,2.042),(9.483,1.966),(9.726,2.129),(10.348,2.47),(10.719,2.465),(10.802,0)],stone,12,0,pi/12)
 for j in range(12):
  a.basis(a=tau*j/12.)
  a.box(0,-1.977,.94,.822,.051,8.618,porcelain)
  a.cylinder(-.467,-1.973,.793,.061,8.812,porcelain,9)
  a.box(0,-2.023,7.55,.157,.062,.276,bronze)
  a.box(0,-2.038,7.587,.131,.023,.204,shadow)
  a.blossom(0,-2.021,8.983,.238,gold,12)
 a.basis()
 for z,r,h,m in [(.066,2.273,.147,gold),(.765,2.139,.14,porcelain),(9.45,2.092,.244,porcelain),(9.694,2.139,.145,gold),(9.89,2.186,.196,porcelain),(10.352,2.529,.19,gold),(10.534,2.541,.29,porcelain)]:
  a.band(z,r,h,m)
 for j in range(44):
  u=tau*j/44
  a.lathe(2.184*cos(u),2.184*sin(u),9.862,[(0,.044),(.236,.116),(.558,.21)],gold if j%2==0 else porcelain,7)
 a.save('pier')
 def gallery(z,r,h,rows,n):
  # A real pierced arcade, with a recessed dark shaft behind it.
  a.cylinder(0,0,z,r*.647,h*rows,stone,44)
  for level in range(rows):
   for j in range(n):
    a.basis(a=tau*j/n);st=z+h*level
    w=2*r*tan(pi/n);s=.723*w
    a.box(.5*w,-r+.148,st,w-s,.335,h,porcelain)
    a.arch(0,-r,st+.21,s,h-.55,.384,porcelain,.423,1,7,s*.504)
    a.box(0,-r+.12,st+h-.313,w+.019,.288,.372,porcelain)
    a.box(0,-r+.162,st,w+.019,.335,.26,stone)
    a.cylinder(-.5*w,-r-.046,st+.174,.054,h-.389,gold,8)
    a.box(0,-r+.456,st+.224,s*.802,.035,h*.337,shadow)
   a.basis()
   for dz,t,m in [(0,.088,gold),(.168,.062,porcelain),(h-.127,.069,porcelain)]:
    a.ring(0,0,st+dz,r+.052,t,m,n*3)
  k=z+h*rows
  a.band(k-.12,r+.184,.203,porcelain)
  a.cylinder(0,0,k+.083,r+.118,.235,porcelain,n*3)
  for j in range(n*2):
   a.basis(a=tau*j/(n*2));a.blossom(0,-r-.124,k+.213,.128,gold,6)
  a.basis();a.ring(0,0,k+.334,r+.137,.061,gold,n*3)
 a=Craft()
 gallery(10.79,2.39,2.297,2,16)
 a.save('double_balcony')
 for j,(z,z2,r,band) in enumerate([(15.696,21.926,1.63,2.224),(24.433,28.783,1.468,2.042)]):
  a=Craft();h=z2-z
  a.lathe(0,0,z,[(0,0),(0,r*1.049),(.169,r),(.348,r*.976),(h-1.18,r*.951),(h-.841,r*.989),(h-.67,r*1.065),(h-.222,band-.02),(h,band+.044),(h,0)],stone,48)
  for dz,rr,m in [(.12,r*1.02,gold),(.339,r,porcelain),(h-1,r,porcelain),(h-.881,r*1.042,gold),(h-.69,r*1.119,porcelain),(h-.256,band+.023,gold),(h-.13,band+.021,porcelain)]:a.ring(0,0,z+dz,rr,.066,m,48)
  for i in range(28):
   a.basis(a=tau*i/28)
   a.lathe(0,-r*1.152,z+h-.812,[(0,.023),(.246,.119),(.586,.237)],porcelain,9)
   if i%7==0:
    a.box(0,-r*.975,z+h-1.923,.194,.07,.271,bronze)
    a.box(0,-r*.992,z+h-1.904,.156,.073,.226,black)
  a.basis();gallery(z2,band,2.179 if j==0 else 2.051,1,15)
  a.save('shaft'+str(j))
 a=Craft();gallery(31.193,1.478,1.691,1,12)
 for z,r,h,m in [(33.147,1.619,.14,gold),(33.307,1.577,.177,porcelain),(33.449,1.603,.075,bronze),(33.541,1.581,.183,gold),(33.746,1.521,.218,porcelain)]:a.cylinder(0,0,z,r,h,m,48)
 profile=[(0,1.427),(.276,1.502),(.464,1.578),(.717,1.591),(.925,1.556),(1.098,1.483),(1.264,1.376),(1.45,1.224),(1.622,1.024),(1.787,.815),(1.971,.51),(2.064,.303),(2.147,.231),(2.224,0)]
 a.lathe(0,0,33.866,profile,porcelain,64)
 for i in range(32):
  a.basis(a=tau*i/32)
  a.lathe(0,-1.47,33.887,[(0,.146),(.274,.152),(.51,.042),(.62,0)],gold,7)
  if i%2==0:a.streak([(0,-r-.007,33.868+z) for z,r in profile[2:-1]],.015,gold,4)
 a.basis();a.finial(0,0,35.94,.416)
 a.save('cupola')
def interiors():
 a=Craft()
 for z,h,r in [(10.672,.254,10.09),(15.364,.442,10.424),(15.793,.13,10.507)]:
  for k in range(4):
   a.basis(a=k*pi/2);a.box(0,-r+1.488,z,2*r-2.935,2.995,h,stone)
 for i in range(4):
  a.basis(a=i*pi/2)
  a.box(7.294,-7.196,.16,4.101,4.073,10.651,stone)
  a.cylinder(5.466,-5.464,.134,.436,10.624,porcelain,12)
  for j in range(-3,4):
   if j!=0:a.arch(j*1.72,-7.495,11.2,1.44,3.57,.611,stone,0,1,6,.787)
   a.box(j*1.72+.833,-7.17,11.071,.303,.63,4.559,stone)
   a.box(j*1.72,-7.175,14.803,1.85,.63,.689,stone)
 a.basis()
 # Raised prayer-hall at the western edge of the terrace.
 a.box(0,7.885,15.921,16.,5.465,1.29,stone)
 a.box(0,10.591,17.015,16.,.445,3.031,stone)
 for j in range(-4,5):
  a.arch(j*1.58,5.114,17.1,1.384,2.49,.54,stone,0,2,8,.71)
  a.box(j*1.58+.783,5.357,17.16,.244,.551,2.892,porcelain)
  a.box(j*1.58,5.361,19.599,1.61,.593,.435,stone)
 a.box(0,7.849,20.,16.27,5.891,.182,porcelain)
 for j in range(33):
  x=(j-16)*.489
  a.box(x,5.144,20.,.413,.236,.458,porcelain)
  a.finial(x,5.19,20.43,.092)
 for x in [-7.8,0,7.8]:
  a.sphere(x,5.687,20.883,.458,.694,porcelain,16)
  a.finial(x,5.694,21.431,.216)
 a.save('vault')
if __name__=='__main__':
 base();face();arcade();crown();minaret();interiors()
