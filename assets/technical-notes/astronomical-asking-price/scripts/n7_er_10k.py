# Emergency visits (CPT 99283-99285) with provider offers of $10,000 or more, contested
import duckdb
con=duckdb.connect('/root/idr/idr.duckdb',read_only=True)
def p(q): print(con.sql(q).df().to_string())
W="code in ('99283','99284','99285') and p_amt>=10000 and h_amt is not null and not dflt and sel<>'N/A'"
p(f"select count(*) n,avg((sel like 'In Favor of Provider%')::int) w,quantile_cont(q_amt,[.1,.25,.5,.75,.9]) qpa,quantile_cont(h_amt,[.1,.25,.5,.75,.9]) plan,quantile_cont(p_amt,[.1,.25,.5,.75,.9]) ask,quantile_cont(p_amt/nullif(q_amt,0),[.1,.25,.5,.75,.9]) mult,avg((h_amt<1000)::int) plan_lt_1000,avg((q_amt<1000)::int) qpa_lt_1000 from qp where {W}".replace("quantile_cont","quantile_cont"))
r=con.sql(f"select quantile_cont(q_amt,[.1,.25,.5,.75,.9]),quantile_cont(h_amt,[.1,.25,.5,.75,.9]),quantile_cont(p_amt/nullif(q_amt,0),[.1,.25,.5,.75,.9]) from qp where {W}").fetchall()
print('QPA, plan offer, multiple at p10 p25 p50 p75 p90'); [print([round(v,1) for v in x]) for x in r[0]]
p(f"select (q_amt<1000) qpa_under_1000,count(*) n,avg((sel like 'In Favor of Provider%')::int) w from qp where {W} group by 1")
p(f"select lt,count(*) n from qp where {W} group by 1")
