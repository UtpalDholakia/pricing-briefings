# Within-provider slope with cluster-robust SEs, with and without line items whose NPI is not reported (N/R)
import duckdb, math
con=duckdb.connect('/root/idr/idr.duckdb',read_only=True); con.execute("set threads=2")
for label,extra in [('as published (N/R pooled as one provider)',''),('NPI reported only',"and \"Provider/Facility NPI Number\"<>'N/R'")]:
  for v in ['prel','po']:
    con.execute(f"""create or replace temp table x as with a as (select pwin::int y, ln({v}) l, "Dispute Number" disp, coalesce("Provider Email Domain",'?') filer, "Provider/Facility NPI Number"||'|'||"Service Code"||'|'||coalesce("Health Plan/Issuer Email Domain",'') k from c where {v}>0 {extra}),
      m as (select k,avg(y) my,avg(l) ml,count(*) n from a group by k having count(*)>=5 and stddev_pop(l)>0)
      select y-my y,l-ml l,disp,filer,k from a join m using(k)""")
    b,n,g=con.sql("select sum(y*l)/sum(l*l),count(*),count(distinct k) from x").fetchall()[0]
    out=[]
    for cl in ['disp','filer']:
      se,G=con.sql(f"select sqrt(sum(s*s))/(select sum(l*l) from x),count(*) from (select {cl},sum(l*(y-({b})*l)) s from x group by 1)").fetchall()[0]
      out.append(f"SE({cl}, G={G})={se*math.sqrt(G/(G-1)):.5f}")
    print(label,v,f"slope/log={b:.5f} per doubling={b*math.log(2):.5f} n={n} groups={g}",*out)
    if v=='prel':
      for cl in ['disp','filer']:
        print(con.sql(f"""with z as (select case when l< -0.69 then 'a <half' when l< -0.18 then 'b lower' when l<=0.18 then 'c usual' when l<=0.69 then 'd higher' else 'e >2x' end b,y,{cl} g from x),
        t as (select b,avg(y) d,count(*) n from z group by b), u as (select b,g,sum(y-d) s from z join t using(b) group by 1,2)
        select b,any_value(n) n,round(any_value(d),5) dev,round(sqrt(sum(s*s))/any_value(n),5) se from u join t using(b) group by b order by b""").df().to_string())
