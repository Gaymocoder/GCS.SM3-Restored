# floor and lean of the way D05 -> B12
import sys,os;sys.path.append(os.path.expanduser('~/.cache/claude-tools/kurs-py'))
import numpy as np
O=sys.argv[1]; P=[];on=0
for l in open(O+'/east/paths.txt'):
    if l[0]=='#': on=l.split()[1]=='B12'; continue
    if on: P.append([float(x) for x in l.split()])
P=np.array(P)[::-1]
if 1:
    b=open(O+'/east/geom.bin','rb') if os.path.exists(O+'/east/geom.bin') else None
W=os.path.join(O,'../sewer-walk/work2'); import json
J=json.load(open(W+'/cells.json')); T=[]
for c in 'D05 D04 C03 C01 B11 B12 C02'.split():
    z=np.load('%s/SEW_%s.npz'%(W,c)); T.append(z['F'].reshape(-1,3,3)); B=z['B'][(z['bf'][:,1]&1)==0]; S=np.array([[(n>>2&1)*2-1,(n>>1&1)*2-1,(n&1)*2-1] for n in range(8)],float); k=B[:,None,0]+np.einsum('ni,mi,mij->mnj',S,B[:,4],B[:,1:4])
    for f in [(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]: T+=[k[:,[f[0],f[1],f[2]]],k[:,[f[0],f[2],f[3]]]]
T=np.concatenate(T); a,e1,e2=T[:,0],T[:,1]-T[:,0],T[:,2]-T[:,0]
def ray(o,d,far=1e9):
    d=np.array(d,float); q=np.cross(d,e2); det=(e1*q).sum(1); iv=1/np.where(abs(det)<1e-9,1e-30,det); t=o-a; u=(t*q).sum(1)*iv; w=np.cross(t,e1); v=(w@d)*iv; r=(e2*w).sum(1)*iv; k=(abs(det)>1e-9)&(u>=-1e-6)&(v>=-1e-6)&(u+v<=1+1e-6)&(r>.01); return r[k].min() if k.any() else 1e9
s=np.array([P[max(0,i-20):i+21].mean(0) for i in range(len(P))]); D=np.r_[0,np.cumsum(np.linalg.norm(np.diff(s,axis=0),axis=1))]; out=[]; last=None
print('length %.0f m'%D[-1])
for m in np.arange(0,D[-1]+3,3.0):
    i=min(len(s)-1,np.searchsorted(D,m)); p=s[i]; q=s[min(len(s)-1,i+12)]-s[max(0,i-12)]; q[1]=0; n=np.linalg.norm(q); h=np.array([q[2],0,-q[0]])/n if n>.1 else np.array([1.,0,0])
    l,r=ray(p,h),ray(p,-h); c=p+h*(l-r)/2 if l<60 and r<60 else p
    y=[c[1]-ray(c+h*o,[0,-1,0]) for o in (-4,-2,0,2,4)]; y=[round(v,1) if v>-900 else None for v in y]; f=y[2]; cell=[k for k in J['cells'] if np.all(np.abs(np.array(J['cells'][k]['box'][0])-c)<=np.array(J['cells'][k]['box'][1])+.2)]
    fl=''
    if None in y: fl+=' HOLE'
    if last is not None and f is not None and abs(f-last)>1.0: fl+=' STEP %.1f'%(f-last)
    last=f; print('%5.0f %-10s %8.1f %8.1f %8.1f width %.0f floor %s%s'%(m,','.join(x[4:] for x in cell),c[0],(f or -999)+1.2,c[2],min(l+r,999),y,fl))
