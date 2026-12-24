# Who wins default decisions, by which offers are reported; provider defaults vs. plan defaults
import duckdb
con=duckdb.connect('/root/idr/idr.duckdb',read_only=True); con.execute("set threads=2")
def p(t,q): print('##',t); print(con.sql(q).df().to_string())
p('lines',"select (po is not null) po_rep,(ho is not null) ho_rep,count(*) n,avg(pwin::int) w,sum((not pwin)::int) planwins from d where dflt group by 1,2 order by 3 desc")
p('all',"select count(*) n,avg(pwin::int) w from d where dflt")
p('disputes',"select count(*) n,avg(pwin) w, sum((pwin=1)::int) provall from disp where dflt")
p('raw codes in default lines',"select \"Provider/Facility Offer as % of QPA\" in ('+') qpa_missing, \"Provider/Facility Offer as % of QPA\"='N/R' prov_nr,\"Health Plan/Issuer Offer as % of QPA\"='N/R' plan_nr,count(*) n,avg(pwin::int) w from d where dflt group by all order by n desc")
p('from QPA file',"select (p_amt is not null) p_offer,(h_amt is not null) h_offer,count(*) n,avg((sel like 'In Favor of Provider%')::int) w from qp where dflt and sel<>'N/A' group by 1,2 order by 3 desc")
p('by payer: plan-side default = provider won by default',"select hdom,count(*) n,round(avg(dflt::int),3) any_default,round(avg((dflt and pwin>0.5)::int),3) provider_won_by_default from disp group by 1 having count(*)>15000 order by 3 desc")
p('disputes distinct',"select count(distinct \"Dispute Number\") from oon")
p('outcomes text',"select \"Offer Selected from Provider or Issuer\" s,dflt,count(*) from d group by all")
p('single-dispute default by $ band, who won',"select case when p_amt<500 then 'a' when p_amt<1000 then 'b' when p_amt<2500 then 'c' when p_amt<10000 then 'd' when p_amt<50000 then 'e' else 'f' end b,count(*) n,round(avg(dflt::int),3) d from qp where lt='Single' and p_amt is not null group by 1 order by 1")
