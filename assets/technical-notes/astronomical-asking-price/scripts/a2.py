import duckdb
con=duckdb.connect('/root/idr/idr.duckdb')
print(con.sql("""select "Service Code", any_value("Item or Service Description") descr, count(*) n, round(avg(pwin::int),3) pwin, median(po) mpo, median(ho) mho, median(wo) mwo from d where po is not null group by 1 order by n desc limit 25"""))
bins="""case when po<1.5 then 'a <1.5' when po<2 then 'b 1.5-2' when po<3 then 'c 2-3' when po<4 then 'd 3-4' when po<5 then 'e 4-5' when po<7 then 'f 5-7' when po<10 then 'g 7-10' when po<15 then 'h 10-15' else 'i 15+' end"""
for code in ['99285','99284','99283','70450','74177']:
  print(code)
  print(con.sql(f"""select {bins} b, count(*) n, round(avg(pwin::int),3) pwin, round(median(po),2) mpo, round(median(ho),2) mho, round(avg(case when pwin then po else ho end),2) mean_award from d where not dflt and po is not null and ho is not null and "Service Code"='{code}' and "Type of Dispute"='Single' group by 1 order by 1"""))
