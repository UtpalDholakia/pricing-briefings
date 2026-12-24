import duckdb, math
con=duckdb.connect('/root/idr/idr.duckdb')
con.execute("""create or replace table c as select *, try_cast("QPA as Percent of Median QPA" as double) qrel,
 try_cast("Provider/Facility Offer as Percent of Median Provider/Facility Offer Amount" as double) prel,
 ln(po) lpo from d where not dflt and po>0 and ho is not null""")
print(con.sql("select count(*), count(qrel), count(prel) from c"))
bins="""case when po<2 then 'a <2' when po<3 then 'b 2-3' when po<5 then 'c 3-5' when po<10 then 'd 5-10' when po<25 then 'e 10-25' when po<100 then 'f 25-100' else 'g 100+' end"""
print("1a. Exhibit 1 restricted to typical QPA (0.8-1.25 of code-region median)")
print(con.sql(f"select {bins} b, count(*) n, round(avg(pwin::int),3) w, round(median(po),2) mpo from c where qrel between 0.8 and 1.25 group by 1 order by 1"))
print("1b. Win rate by provider offer relative to median provider offer, same code and region")
print(con.sql("""select case when prel<0.5 then 'a <0.5' when prel<0.8 then 'b 0.5-0.8' when prel<1.25 then 'c 0.8-1.25' when prel<2 then 'd 1.25-2' when prel<5 then 'e 2-5' when prel<20 then 'f 5-20' else 'g 20+' end b, count(*) n, round(avg(pwin::int),3) w, round(median(po),2) mpo, round(median(prel),2) mprel from c where prel is not null group by 1 order by 1"""))
print("2. Within-cell slope of win on log offer")
for cell in ['"Provider/Facility NPI Number"||"Service Code"||coalesce("Health Plan/Issuer Email Domain",\'\')',
             '"Provider/Facility NPI Number"||"Service Code"||coalesce("Health Plan/Issuer Email Domain",\'\')||q::varchar',
             'coalesce("Provider Email Domain",\'\')||"Service Code"||coalesce("Health Plan/Issuer Email Domain",\'\')||"Location of Service"']:
    r=con.sql(f"""with x as (select pwin::int y, lpo, {cell} k from c), m as (select k, avg(y) my, avg(lpo) ml, count(*) n from x group by k having count(*)>=5 and stddev_pop(lpo)>0)
      select sum((y-my)*(lpo-ml))/sum((lpo-ml)^2) slope, count(*) n, count(distinct x.k) cells, sqrt(avg((lpo-ml)^2)) sd_within from x join m using(k)""").fetchall()[0]
    print(cell[:60], 'slope per log unit', round(r[0],4), 'per doubling', round(r[0]*math.log(2),4), 'n',r[1],'cells',r[2],'within sd of log offer',round(r[3],3))
print("2b. Within-cell slope by offer range (NPI x code x payer): binned within-cell deviations")
print(con.sql("""with x as (select pwin::int y, lpo, "Provider/Facility NPI Number"||"Service Code"||coalesce("Health Plan/Issuer Email Domain",'') k from c),
 m as (select k, avg(y) my, avg(lpo) ml from x group by k having count(*)>=5 and stddev_pop(lpo)>0)
 select case when lpo-ml< -0.69 then 'a ask < half of own usual' when lpo-ml< -0.18 then 'b lower' when lpo-ml<=0.18 then 'c about usual' when lpo-ml<=0.69 then 'd higher' else 'e ask > 2x own usual' end b, count(*) n, round(avg(y-my),4) win_dev from x join m using(k) group by 1 order by 1"""))
print("2c. Within NPI x code x payer, offer relative to regional median provider offer")
print(con.sql("""with x as (select pwin::int y, ln(prel) l, "Provider/Facility NPI Number"||"Service Code"||coalesce("Health Plan/Issuer Email Domain",'') k from c where prel>0),
m as (select k, avg(y) my, avg(l) ml from x group by k having count(*)>=5 and stddev_pop(l)>0)
select sum((y-my)*(l-ml))/sum((l-ml)^2) slope_per_log, count(*) n, count(distinct x.k) cells from x join m using(k)"""))
print(con.sql("""with x as (select pwin::int y, ln(prel) l, "Provider/Facility NPI Number"||"Service Code"||coalesce("Health Plan/Issuer Email Domain",'') k from c where prel>0),
m as (select k, avg(y) my, avg(l) ml from x group by k having count(*)>=5 and stddev_pop(l)>0)
select case when l-ml< -0.69 then 'a < half usual' when l-ml< -0.18 then 'b lower' when l-ml<=0.18 then 'c usual' when l-ml<=0.69 then 'd higher' else 'e > 2x usual' end b, count(*) n, round(avg(y-my),4) dev from x join m using(k) group by 1 order by 1"""))
