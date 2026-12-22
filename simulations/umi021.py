import itertools, json, platform
from collections import Counter
import numpy as np

def analyse(edges):
    a=np.zeros((4,4),dtype=int)
    for i,j in edges: a[i,j]=a[j,i]=1
    d=np.where(a,1.,np.inf); np.fill_diagonal(d,0)
    for k in range(4): d=np.minimum(d,d[:,k,None]+d[None,k,:])
    l=np.diag(a.sum(axis=1))-a
    return dict(distances=dict(Counter(int(d[i,j]) for i,j in itertools.combinations(range(4),2))),degrees=sorted(a.sum(axis=1).tolist()),laplacian_eigenvalues=np.linalg.eigvalsh(l).tolist(),metric=bool(all(d[i,j]<=d[i,k]+d[k,j] for i,j,k in itertools.product(range(4),repeat=3))))
a=analyse([(0,1),(1,2),(2,3),(3,0)])
b=analyse([(0,1),(1,2),(2,0),(2,3)])
checks={'equal_histograms':a['distances']==b['distances'],'different_degrees':a['degrees']!=b['degrees'],'different_spectra':not np.allclose(a['laplacian_eigenvalues'],b['laplacian_eigenvalues']),'triangle_inequalities':a['metric'] and b['metric']}
print(json.dumps(dict(python=platform.python_version(),numpy=np.__version__,square=a,triangle_pendant=b,checks=checks),indent=2))
assert all(checks.values())
