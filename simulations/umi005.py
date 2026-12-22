import numpy as np, json, hashlib, platform, scipy
from scipy.integrate import solve_ivp
from pathlib import Path
# Normalised damped oscillator: E=(v²+4x²)/2, h'=gamma*v².
t=np.linspace(0,20,1001); results=[]
for gamma in [0.,.2,1.,4.]:
 def rhs(t,z):
  x,v,h=z; return [v,-4*x-gamma*v,gamma*v*v]
 s=solve_ivp(rhs,(0,20),[1.,0.,0.],t_eval=t,rtol=1e-11,atol=1e-13)
 x,v,h=s.y; E=(v*v+4*x*x)/2; err=float(np.max(abs(E+h-2)))
 results.append(dict(gamma=gamma,final_energy=float(E[-1]),final_history=float(h[-1]),closure_error=err,passed=bool(s.success and err<1e-8 and np.min(np.diff(h))>=-1e-10)))
r=dict(experiment='UMI-005',python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),tolerance=1e-8,samples=len(t),results=results,passed=all(x['passed'] for x in results))
print(json.dumps(r,indent=2)); Path(__file__).with_name('result.json').write_text(json.dumps(r,indent=2)+'\n')
