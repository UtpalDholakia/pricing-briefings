# Arbitrator effects: archived within-cell mean vs. two-way fixed-effects (arbitrator + cell) estimates, line and HaloMD samples
import duckdb, numpy as np
con=duckdb.connect('/root/idr/idr.duckdb',read_only=True); con.execute("set threads=2")
CELL="""coalesce("Provider Email Domain",'?')||'|'||"Location of Service"||'|'||coalesce("Health Plan/Issuer Email Domain",'?')||'|'||"Type of Dispute"||'|'||"Service Code"||'|'||(case when po<2 then 'a' when po<3 then 'b' when po<5 then 'c' when po<10 then 'd' when po<25 then 'e' else 'f' end)"""
con.execute(f"""create temp table z as select pwin::int y,"Certified IDR Entity" a,{CELL} k,"Provider Email Domain" f from c where q>=3 and "Certified IDR Entity" is not null""")
for lab,w in [('all','true'),('HaloMD',"f='halomd.com'"),('all but HaloMD',"coalesce(f,'')<>'halomd.com'")]:
  df=con.sql(f"select k,a,count(*)::double n,sum(y)::double s from z where {w} group by 1,2").df()
  arb=sorted(df.a.unique()); ai=df.a.map({v:i for i,v in enumerate(arb)}).values; ki=df.k.factorize()[0]
  K=ki.max()+1; J=len(arb); n=df.n.values; s=df.s.values
  nk=np.bincount(ki,n); sk=np.bincount(ki,s); cnt=np.bincount(ki)
  # normal equations after concentrating out cell effects
  import scipy.sparse as sp
  N=sp.csr_matrix((n,(ki,ai)),shape=(K,J)); D=sp.diags(1/nk)
  A=np.diag(np.bincount(ai,n,J))-(N.T@D@N).toarray(); r=np.bincount(ai,s,J)-N.T@(sk/nk)
  b=np.linalg.pinv(A)@r
  m=cnt[ki]>1; nm=np.bincount(ai[m],n[m],J); raw=np.bincount(ai[m],s[m],J)/nm; gm=s[m].sum()/n[m].sum()
  arch=np.bincount(ai[m],(s-n*sk[ki]/nk[ki])[m],J)/nm+gm
  b=b-(b*nm).sum()/nm.sum()+gm
  print('##',lab,'overlap lines',int(nm.sum()),'of',int(n.sum()),'cells w/2+ arbs',int((cnt>1).sum()),'mean',round(gm,3))
  for i in np.argsort(-b): print(f"{arb[i]:46s} n={int(nm[i]):7d} raw={raw[i]:.3f} archived={arch[i]:.3f} FE={b[i]:.3f}")
