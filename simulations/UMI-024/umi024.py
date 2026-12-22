import numpy as np,json,platform
from pathlib import Path
n=32
W=np.zeros((n,n))
for i in range(n): W[i,(i+1)%n]=W[(i+1)%n,i]=1
L=np.diag(W.sum(1))-W
lam,Q=np.linalg.eigh(L); lam=np.maximum(lam,0)
x=np.zeros(n);x[0]=1;x-=x.mean(); a=Q.T@x
T=np.linspace(0,20,1001); z=np.exp(-T[:,None]*lam)*a
E=.5*(z*z)@lam
b=np.cos(T[:,None]*np.sqrt(lam))*a; v=-np.sin(T[:,None]*np.sqrt(lam))*np.sqrt(lam)*a
H=.5*((b*b)@lam+np.sum(v*v,axis=1)); tol=1e-10
r=dict(python=platform.python_version(),numpy=np.__version__,n=n,tolerance=tol,initial_energy=float(E[0]),final_diffusion_energy=float(E[-1]),max_energy_increase=float(np.max(np.diff(E))),wave_energy_error=float(np.max(abs(H-H[0]))),mean_error=float(np.max(abs((z@Q.T).mean(1)))),checks=dict(monotone=bool(np.max(np.diff(E))<=tol),conservative=bool(np.max(abs(H-H[0]))<tol),mean=bool(np.max(abs((z@Q.T).mean(1)))<tol),distinct=bool(E[-1]<.01*E[0])))
print(json.dumps(r,indent=2));Path(__file__).with_name('results.json').write_text(json.dumps(r,indent=2)+'\n');assert all(r['checks'].values())
