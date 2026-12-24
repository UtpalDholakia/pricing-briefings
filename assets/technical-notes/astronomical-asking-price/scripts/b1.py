import duckdb
con=duckdb.connect('/root/idr/idr.duckdb')
print("SAMPLE ACCOUNTING")
print(con.sql("""select count(*) total_lines from oon"""))
print(con.sql("""select ("Offer Selected from Provider or Issuer"='N/A') component_or_na, "Default Decision"='Yes' dflt,
 (try_cast("Provider/Facility Offer as % of QPA" as double) is not null) po_num, (try_cast("Health Plan/Issuer Offer as % of QPA" as double) is not null) ho_num, count(*) n
 from oon group by all order by n desc"""))
print(con.sql("""select "Provider/Facility Offer as % of QPA" v, count(*) from oon where try_cast("Provider/Facility Offer as % of QPA" as double) is null group by 1 order by 2 desc limit 8"""))
print("SPLIT OUTCOMES WITHIN BATCHES")
print(con.sql("""select typ, count(*) disputes, avg((pwin>0 and pwin<1)::int) share_mixed, avg(nli) avg_lines from disp group by 1"""))
print(con.sql("""select count(*) n_lines_in_mixed from d join (select id from disp where pwin>0 and pwin<1) m on d."Dispute Number"=m.id"""))
print("$263M RECORD")
print(con.sql("""select "Dispute Number","DLI Number",q,"Service Code","Location of Service",po,ho,"Offer Selected from Provider or Issuer","Default Decision","Type of Dispute","Certified IDR Entity","Provider Email Domain","Health Plan/Issuer Email Domain","Practice/Facility Specialty or Type","Date of Initiation","Length of Time to Make Determination","IDRE Compensation" from d where po>100000 and "Service Code" in ('99283','99284','99285') order by po desc limit 12"""))
