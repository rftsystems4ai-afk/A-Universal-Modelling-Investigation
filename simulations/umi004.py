import numpy as np, json, hashlib, pathlib
H=np.array([[1,1],[1,-1]])/np.sqrt(2)
phases=np.linspace(0,2*np.pi,361)
errors=[]; dephased=[]; samples=[]
for p in phases:
    psi=np.array([1,np.exp(1j*p)])/np.sqrt(2)
    rho=np.outer(psi,psi.conj())
    coherent=float(abs((H@psi)[0])**2)
    mixed=float((H@np.diag(np.diag(rho))@H.T)[0,0].real)
    errors.append(abs(coherent-(1+np.cos(p))/2))
    dephased.append(abs(coherent-mixed))
    samples.append([float(p),coherent,mixed])
result={'experiment':'UMI-004','numpy':np.__version__,'samples':len(phases),'tolerance':1e-12,'max_analytic_error':max(errors),'max_dephasing_error':max(dephased),'source_sha256':hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest(),'pass':bool(max(errors)<1e-12 and max(dephased)>.49),'data':samples}
print(json.dumps(result,indent=2))
