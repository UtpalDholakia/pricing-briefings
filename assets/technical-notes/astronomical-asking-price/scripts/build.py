import duckdb
con=duckdb.connect('/root/idr/idr.duckdb')
con.execute("""create or replace table oon as select *, case when filename ilike '%Q1%' then 1 when filename ilike '%Q2%' then 2 when filename ilike '%q3%' then 3 else 4 end as q
   from read_csv('/root/idr/csv/*mergency*.csv', all_varchar=true, filename=true, header=true, union_by_name=true)""")
print(con.sql("select q,count(*),count(distinct \"Dispute Number\") from oon group by 1 order by 1"))
for r in con.sql("describe oon").fetchall(): print(r[0])
