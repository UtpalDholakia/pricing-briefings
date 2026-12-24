import duckdb
con=duckdb.connect('/root/idr/idr.duckdb')
# dispute level table
print(con.sql("select q, count(*), avg(pwin), avg(dflt::int), median(fee), median(ndays) from disp group by 1 order by 1"))
print(con.sql("""select idre, count(*) n, round(avg(pwin),3) pwin_all, round(avg(case when not dflt then pwin end),3) pwin_nondefault, round(avg(dflt::int),3) dflt_rate, median(wo) med_award_mult, median(fee) fee, median(ndays) bdays from disp where q>=3 group by 1 order by n desc"""))
# within domain
print(con.sql("""select pdom, count(*) n, round(avg(pwin),3) from disp where q>=3 and not dflt group by 1 order by n desc limit 12"""))
