# Clustered SEs for two-way fixed-effects arbitrator contrasts relative to IPRO (cells absorb filer|state|payer|type|code|offer band)
import duckdb, numpy as np, scipy.sparse as sp
con=duckdb.connect('/root/idr/idr.duckdb',read_only=True)
CELL="""coalesce("Provider Email Domain",'?')||'|'||"Location of Service"||'|'||coalesce("Health Plan/Issuer Email Domain",'?')||'|'||"Type of Dispute"||'|'||"Service Code"||'|'||(case when po<2 then 'a' when po<3 then 'b' when po<5 then 'c' when po<10 then 'd' when po<25 then 'e' else 'f' end)"""
con.execute(f"""create temp table z as select pwin::int y,"Certified IDR Entity" a,{CELL} k,coalesce("Provider Email Domain",'?') f,"Dispute Number" d from c where q>=3 and "Certified IDR Entity" is not null""")
for lab,w,cls in [('all','true',['f','d']),('HaloMD',"f='halomd.com'",['d'])]:
  df=con.sql(f"select y::double y,a,k,f,d from z where {w}").df()
  a,au=df.a.factorize(sort=True); k,ku=df.k.factorize(); N=len(df); J=len(au); y=df.y.values
  ref=[i for i,x in enumerate(au) if x.startswith('Island')][0]; keep=[j for j in range(J) if j!=ref]
  X=sp.csr_matrix((np.ones(N),(np.arange(N),a)),shape=(N,J))[:,keep]; C=sp.csr_matrix((np.ones(N),(np.arange(N),k)),shape=(N,len(ku)))
  nk=np.asarray(C.sum(0)).ravel(); M=sp.diags(1/nk)@(C.T@X)            # cell means of X
  yt=y-(C.T@y/nk)[k]; XtX=(X.T@X-(C.T@X).T@M).toarray(); b=np.linalg.solve(XtX,X.T@yt)
  cb=np.asarray(M@b).ravel(); e=yt-(X@b-cb[k])
  M=M.tocsr(); Ai=np.linalg.inv(XtX)
  for cl in cls:
    g,gu=df[cl].factorize(); G=len(gu); GX=sp.csr_matrix((e,(g,np.arange(N))),shape=(G,N))
    CX=(GX@C)@M; S=(GX@X-CX).toarray()
    V=Ai@(S.T@S)@Ai*G/(G-1); se=np.sqrt(np.diag(V))
    print('##',lab,'cluster',cl,G,'lines',N)
    for i,j in enumerate(keep): print(f"{au[j]:46s} vs IPRO {b[i]*100:7.1f} se {se[i]*100:.1f}")
