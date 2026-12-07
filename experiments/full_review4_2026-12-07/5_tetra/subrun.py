# Re-run the certificate's own worker (exact leaf checks; floating-point proposals) on a few of the 4096 initial
# work items, including the one containing the extremal pencil point p*. EXACT checks via exact.py; read-only import.
import sys, time, random
import numpy as np
sys.path.insert(0, '/home/user/planks/certificates/lambda3_four')
import cert_lambda3_four as C
DEN=C.DEN
lo=np.array([C.ROOT_LO],dtype=np.int64); hi=np.array([C.ROOT_HI],dtype=np.int64)
while len(lo)<4096: lo,hi=C.split(lo,hi)
a=0.41421356237
pt=np.array([0,0,0,0,1,a,0,-a,0])*DEN
inside=np.where(np.all((lo<=pt)&(pt<=hi),axis=1))[0]
print('items containing p*:',inside.tolist())
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 0)
items=[int(inside[0])]+random.sample(range(4096),3)
for k in items:
    t=time.time()
    counts,xf,un,nodes,ms,vol,left,ivol=C.worker(([lo[k].tolist()],[hi[k].tolist()],30,500000))
    w=1
    for j in range(9): w*=int(hi[k,j])-int(lo[k,j])
    print('item',k,'leaves',dict(zip(C.CODES,counts)),'xfail',xf,'unresolved',len(un),'left',len(left[0]),
          'leafvol==itemvol',ivol==w,'splits+1==leaves',counts[0]+1==sum(counts[1:]),'%.1fs'%(time.time()-t))
