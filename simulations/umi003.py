import numpy as np
from scipy.linalg import expm
import json, platform, scipy
A=np.array([[-1.,0],[0,-2.]])
B=np.array([[-1.,0],[3,-2.]])
C=np.array([[1.,0]])
x=np.array([1.,0]); t=np.linspace(0,5,501)
y=np.array([expm(A*s)@x for s in t]); z=np.array([expm(B*s)@x for s in t]); r={'experiment':'UMI-003','python':platform.python_version(),'numpy':np.__version__,'scipy':scipy.__version__,'samples':len(t),'single_sensor_error':float(np.max(abs((y-z)@C.T))),'full_state_max_difference':float(np.max(abs(y-z))),'ranks':[int(np.linalg.matrix_rank(np.vstack([C,C@M]))) for M in (A,B)],'peak_time':float(t[np.argmax(abs(z[:,1]))]),'two_sensor_rank':int(np.linalg.matrix_rank(np.eye(2)))}
print(json.dumps(r,indent=2))
