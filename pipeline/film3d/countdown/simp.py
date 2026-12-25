import numpy as np,fast_simplification as fs
from scipy.spatial import cKDTree
b=open('man_down.bin','rb').read();n,m=np.frombuffer(b,np.int32,2);P,Nn,C=(np.frombuffer(b,np.float32,3*n,8+12*n*k).reshape(-1,3) for k in range(3));I=np.frombuffer(b,np.uint32,m,8+36*n).reshape(-1,3)
Q,J=fs.simplify(P.copy(),I.astype(np.int32).copy(),target_count=14000);d,k=cKDTree(P).query(Q)
N2,C2=Nn[k],C[k];open('man_lo.bin','wb').write(np.array([len(Q),J.size],np.int32).tobytes()+Q.astype(np.float32).tobytes()+N2.astype(np.float32).tobytes()+C2.astype(np.float32).tobytes()+J.astype(np.uint32).tobytes());print(len(Q),len(J),d.max())
