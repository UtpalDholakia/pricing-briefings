# Cluster-robust SEs for win rates by offer band (clusters: dispute; filer email domain) and for the gap to the 2-3x band
import duckdb
con=duckdb.connect('/root/idr/idr.duckdb',read_only=True); con.execute("set threads=2")
def run(lab,var,bands,ref,cl,where='true'):
  con.execute(f"create or replace temp table t as select {bands} b,pwin::int y,{cl} g from c where {var} is not null and {where}")
  print('##',lab,cl[:40]); print(con.sql(f"""with m as (select b,avg(y) w,count(*) n from t group by b), u as (select g,b,sum(y-w)/any_value(n) s from t join m using(b) group by 1,2),
   r as (select g,s from u where b='{ref}'), j as (select u.b,u.g,u.s,coalesce(r.s,0) rs from u left join r using(g)),
   rr as (select sum(s*s) v from r)
   select j.b,any_value(m.n) n,count(*) clusters,round(any_value(m.w)*100,2) w,round(100*sqrt(sum(j.s*j.s)),2) se,
   round(100*(any_value(m.w)-(select w from m where b='{ref}')),2) diff,round(100*sqrt(greatest(0,sum(j.s*j.s)-2*sum(j.s*j.rs)+(select v from rr))),2) se_diff from j join m using(b) group by j.b order by j.b""").df().to_string())
B="case when po<2 then 'a <2' when po<3 then 'b 2-3' when po<5 then 'c 3-5' when po<10 then 'd 5-10' when po<25 then 'e 10-25' when po<100 then 'f 25-100' else 'g 100+' end"
P="case when prel<2 then 'a <2' when prel<3 then 'b 2-3' when prel<5 then 'c 3-5' when prel<10 then 'd 5-10' when prel<25 then 'e 10-25' when prel<100 then 'f 25-100' else 'g 100+' end"
F="coalesce(\"Provider Email Domain\",'?')"
for cl in ['"Dispute Number"',F]:
  run('Table 1',"po",B,'b 2-3',cl); run('Table 2',"prel",P,'a <2',cl)
run('typical QPA','qrel',B,'b 2-3',F,'qrel between 0.8 and 1.25')
run('MET','po',B,'b 2-3',F,"\"Certified IDR Entity\"='Medical Evaluators of Texas'")
run('MET','po',B,'b 2-3','"Dispute Number"',"\"Certified IDR Entity\"='Medical Evaluators of Texas'")
