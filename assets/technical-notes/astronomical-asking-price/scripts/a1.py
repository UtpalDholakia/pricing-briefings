import duckdb
con=duckdb.connect('/root/idr/idr.duckdb')
con.execute("""create or replace table d as select *,
 try_cast("Provider/Facility Offer as % of QPA" as double) po,
 try_cast("Health Plan/Issuer Offer as % of QPA" as double) ho,
 try_cast("Prevailing Party Offer as % of QPA" as double) wo,
 try_cast("IDRE Compensation" as double) fee,
 try_cast("Length of Time to Make Determination" as double) ndays,
 ("Offer Selected from Provider or Issuer" like 'In Favor of Provider%') pwin,
 "Default Decision"='Yes' dflt
 from oon where "Offer Selected from Provider or Issuer"<>'N/A'""")
print(con.sql("select count(*), count(po), count(ho), avg(pwin::int), avg(dflt::int) from d"))
print(con.sql("""select dflt, count(*), avg(pwin::int) pwin, median(po) med_po, median(ho) med_ho, median(wo) med_win, avg((ho=1)::int) payer_at_qpa, avg((ho<1)::int) payer_below, avg((ho>1)::int) payer_above, quantile_cont(po,[.1,.25,.75,.9]) q from d where po is not null group by 1"""))
print(con.sql("""with x as (select *, case when po<1.5 then '<1.5' when po<2 then '1.5-2' when po<3 then '2-3' when po<4 then '3-4' when po<5 then '4-5' when po<7 then '5-7' when po<10 then '7-10' when po<15 then '10-15' when po<25 then '15-25' else '25+' end b from d where not dflt and po is not null and ho is not null)
select b, count(*) n, round(avg(pwin::int),3) pwin, round(median(po),2) med_po, round(median(ho),2) med_ho, round(avg(case when pwin then po else ho end),2) mean_award, round(median(case when pwin then po else ho end),2) med_award from x group by b order by min(po)"""))
