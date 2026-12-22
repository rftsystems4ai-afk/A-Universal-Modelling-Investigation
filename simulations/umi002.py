"""Deterministic UMI-002 controls. Requires numpy and scipy."""
import json, platform
import numpy as np
import scipy
from scipy.linalg import expm
from scipy.integrate import solve_ivp

def run():
    tol = 1e-7
    t = np.linspace(0, 10, 201)
    cases = {"oscillator": np.array([[0.,1.],[-4.,0.]]),
             "damped": np.array([[0.,1.],[-4.,-.6]])}
    K = np.diag([2.,2.,2.])-np.diag(np.ones(2),1)-np.diag(np.ones(2),-1)
    cases["wave_chain"] = np.block([[np.zeros((3,3)),np.eye(3)],[-K,np.zeros((3,3))]])
    cases["quantum"] = -1j*np.array([[1.,.3],[.3,2.]])
    out = {}
    for name,A in cases.items():
        x = np.eye(len(A),dtype=A.dtype)[:,0]
        y = solve_ivp(lambda t,z:A@z,(0,10),x,t_eval=t,rtol=1e-10,atol=1e-12).y.T
        exact = np.array([expm(A*s)@x for s in t])
        err = float(np.max(np.abs(y-exact)))
        if name=="wave_chain":
            energy = .5*(np.einsum("ij,jk,ik->i",y[:,:3],K,y[:,:3])+np.sum(y[:,3:]**2,axis=1))
        elif name=="quantum":
            energy = np.sum(abs(y)**2,axis=1)
        else:
            energy = .5*(4*y[:,0]**2+y[:,1]**2)
        drift = float(np.max(abs(energy-energy[0])))
        invariant_ok = bool(np.max(np.diff(energy))<tol) if name=="damped" else drift<tol
        out[name] = {"eigenvalues": [[float(z.real),float(z.imag)] for z in np.linalg.eigvals(A)],"max_error":err,"max_invariant_change":drift,"pass":bool(err<tol and invariant_ok)}
    A=-np.eye(2); B=np.array([[-1.,10.],[0.,-1.]])
    x=np.array([0.,1.])
    out["isospectral"]={"same_eigenvalues":bool(np.allclose(np.linalg.eigvals(A),np.linalg.eigvals(B))),"norm_A_t1":float(np.linalg.norm(expm(A)@x)),"norm_B_t1":float(np.linalg.norm(expm(B)@x))}
    out["isospectral"]["pass"]=out["isospectral"]["same_eigenvalues"] and out["isospectral"]["norm_B_t1"]>1
    return {"experiment":"UMI-002","python":platform.python_version(),"numpy":np.__version__,"scipy":scipy.__version__,"tolerance":tol,"results":out,"pass":all(v["pass"] for v in out.values())}

if __name__=="__main__":
    result=run()
    print(json.dumps(result,indent=2))
    raise SystemExit(0 if result["pass"] else 1)
