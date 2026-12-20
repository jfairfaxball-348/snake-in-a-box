"""Independent exact verification of the D=2 integer-infeasibility certificate.
Rebuilds profiles/coeff/eqcoef from ../verify_s012 (no cached matrices).
Integer arithmetic only (numpy int64 with explicit overflow bound asserted,
obj in Python int).
Logic: x>=0 integer, eq rows = target(double=2), ub rows <= bounds.
 Batch0 certs: class mass <= obj/Q < 1  => integer mass 0 (r=6,8,9 vanish).
 Batch1 certs: same, checked on cols alive after batch0 (x vanishes elsewhere)
   => each class integer mass 0.
 Farkas: lhs_j>=0 on remaining alive cols, obj<0, but lhs.x<=obj and lhs.x>=0
   => contradiction. Hence no integer solution for D=2.
Usage: python3 verify_package_d2.py [cert_package_d2.json]"""
import sys, os, json, ast
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pylibs'))
import numpy as np
from collections import defaultdict
from verify_s012 import profiles, coeff, eqcoef

path=sys.argv[1] if len(sys.argv)>1 else 'cert_package_d2.json'
pkg=json.load(open(path)); assert pkg['case']=='double=2'
P=list(profiles()); assert len(P)==57638
def feats(x):
    p,r,e,q,t,K=x
    return dict(p=p,r=r,e=e,q=q,t=t,n1=K.count(1),n2=K.count(2),n3=K.count(3),
                kmax=max(K),kmin=min(K),sumk=sum(K),nhigh=sum(1 for k in K if k>=7))
F=[feats(x) for x in P]
# build integer matrices from scratch, rows in package ek/uk order
def parse(s):
    try: return ast.literal_eval(s)
    except Exception: return s
ek=[parse(s) for s in pkg['ek']]; uk=[parse(s) for s in pkg['uk']]
assert len(ek)==91 and len(uk)==220
ei={k:i for i,k in enumerate(ek)}; ui={k:i for i,k in enumerate(uk)}
# lhs_j = sum_i Y_i*eqcoef_i_j + sum_i Z_i*coeff_i_j ; compute per cert via sparse lists
eq_terms=[]; ub_terms=[]
for x in P:
    eq_terms.append([(ei[k],v) for k,v in eqcoef(*x).items() if v])
    ub_terms.append([(ui[k],v) for k,v in coeff(*x).items() if v])
target={('v',p,j):v for p in (0,1) for j,v in enumerate((135+p,375,16*p,119+p))}
target.update(M=184,t=0,double=2)
bounds={'A':2,'leafmarks':4,(0,'closure'):2,(1,'zcomp3'):2,(0,'jointclosure'):24,(0,'pureleaf'):4}
be=[target.get(k,0) for k in ek]; bu=[bounds.get(k,0) for k in uk]

def lhs_all(Y,Z):
    # overflow bound: |lhs| <= sum |Y_i|*max|eq| + |Z_i|*max|ub| per column is loose;
    # use per-column term count <=54, |coeff|<=72, |Y|,|Z|<=maxYZ
    maxYZ=max(max(abs(v) for v in Y),max(abs(v) for v in Z))
    assert 54*72*maxYZ < 2**62, 'int64 overflow risk'
    out=np.zeros(len(P),dtype=np.int64)
    Ya=np.array(Y,dtype=np.int64); Za=np.array(Z,dtype=np.int64)
    for j in range(len(P)):
        s=0
        for i,v in eq_terms[j]: s+=int(Ya[i])*v
        for i,v in ub_terms[j]: s+=int(Za[i])*v
        out[j]=s
    return out

alive=np.ones(len(P),bool)
for batch_name in ('batch0','batch1'):
    for cert in pkg[batch_name]:
        Q,Y,Z,spec=cert['Q'],cert['Y'],cert['Z'],cert['spec']
        assert len(Y)==91 and len(Z)==220 and all(z>=0 for z in Z)
        lhs=lhs_all(Y,Z)
        c=np.array([1 if all(F[j][k]==v for k,v in spec.items()) else 0 for j in range(len(P))],dtype=np.int64)
        slack=(lhs-Q*c)[alive]
        obj=sum(Y[i]*be[i] for i in range(91))+sum(Z[i]*bu[i] for i in range(220))
        ok=int(slack.min())>=0 and obj<Q and obj==cert['obj_num']
        print(f"{batch_name} {cert['label']}: spec={spec} alive={int(alive.sum())} "
              f"class_alive={int(c[alive].sum())} min_slack={int(slack.min())} "
              f"bound={obj/Q:.6f} {'OK' if ok else 'INVALID'}")
        assert ok, cert['label']
    # remove batch classes from alive
    for cert in pkg[batch_name]:
        spec=cert['spec']
        for j in range(len(P)):
            if alive[j] and all(F[j][k]==v for k,v in spec.items()): alive[j]=False
    print(f"after {batch_name}: alive={int(alive.sum())}")
f=pkg['farkas']; Y,Z=f['Y'],f['Z']
assert all(z>=0 for z in Z)
lhs=lhs_all(Y,Z)
obj=sum(Y[i]*be[i] for i in range(91))+sum(Z[i]*bu[i] for i in range(220))
print(f"farkas: alive={int(alive.sum())} min_lhs_alive={int(lhs[alive].min())} obj_num={obj} Q={f['Q']}")
assert int(lhs[alive].min())>=0 and obj<0 and obj==f['obj_num']
assert int(alive.sum())==pkg['alive_final']==309
print('EXACT CERTIFICATE VALID: no integer solution with double=2 (D=2).')
