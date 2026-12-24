import duckdb, numpy as np, pandas as pd, scipy.sparse as sp
from scipy.sparse.linalg import lsqr
con=duckdb.connect('/root/idr/idr.duckdb')
df=con.sql("""select pwin::int y, ln(wo) law, ln(po) lpo, "Certified IDR Entity" idre, coalesce("Provider Email Domain",'?') pdom, coalesce("Health Plan/Issuer Email Domain",'?') hdom, "Service Code" code, "Location of Service" st, "Type of Dispute" typ
 from c where q>=3 and "Certified IDR Entity" is not null and wo>0""").df()
print(len(df))
df['oband']=pd.qcut(df.lpo,20,labels=False,duplicates='drop').astype(str)
for col,k in [('pdom',150),('hdom',100),('code',300)]:
    top=df[col].value_counts().index[:k]; df[col]=df[col].where(df[col].isin(top),'other')
def r2(y,cols):
    if not cols: return 0.0
    mats=[]; 
    for c_ in cols:
        codes,uniq=pd.factorize(df[c_]); mats.append(sp.csr_matrix((np.ones(len(df)),(np.arange(len(df)),codes)),shape=(len(df),len(uniq))))
    X=sp.hstack(mats).tocsr(); yy=df[y].values-df[y].values.mean()
    b=lsqr(X,yy,atol=1e-8,btol=1e-8,iter_lim=3000)[0]; res=yy-X@b
    return 1-res.var()/yy.var()
for y in ['y','law']:
    base=['code','st','pdom','hdom','typ']
    out={}
    out['offer band only']=r2(y,['oband']); out['arbitrator only']=r2(y,['idre'])
    out['controls']=r2(y,base); out['controls+offer']=r2(y,base+['oband']); out['controls+arbitrator']=r2(y,base+['idre']); out['all']=r2(y,base+['oband','idre'])
    print(y,{k:round(v,4) for k,v in out.items()})
    print(y,'incremental offer over controls+arb', round(out['all']-out['controls+arbitrator'],4),'incremental arb over controls+offer', round(out['all']-out['controls+offer'],4))
