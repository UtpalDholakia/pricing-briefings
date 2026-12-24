import duckdb
con=duckdb.connect('/root/idr/idr.duckdb')
con.execute("""create or replace temp table z as select *, coalesce(pdom,'?')||'|'||coalesce(st,'?')||'|'||typ||'|'||coalesce(hdom,'?') cell from disp where q>=3 and not dflt and idre is not null""")
con.execute("create or replace temp table z2 as select *, avg(pwin) over (partition by cell) cm, count(*) over (partition by cell) cn, count(distinct idre) over (partition by cell) ci from z")
print(con.sql("""select idre, count(*) n, round(avg(pwin),3) raw, round(avg(pwin-cm)+ (select avg(pwin) from z2 where ci>1),3) adj_within_cell from z2 where ci>1 group by 1 order by adj_within_cell desc"""))
print(con.sql("select count(*), sum((ci>1)::int) from z2"))
for dom in ['halomd.com','teamhealth.com','scp-health.com']:
  print(dom, con.sql(f"""select idre, count(*) n, round(count(*)/sum(count(*)) over (),3) share, round(avg(pwin),3) pwin, median(wo) award from z where pdom='{dom}' group by 1 order by n desc""").fetchall())
