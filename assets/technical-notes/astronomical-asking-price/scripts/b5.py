import duckdb
con=duckdb.connect('/root/idr/idr.duckdb')
bins="""case when po<2 then 'a <2' when po<3 then 'b 2-3' when po<5 then 'c 3-5' when po<10 then 'd 5-10' when po<25 then 'e 10-25' when po<100 then 'f 25-100' else 'g 100+' end"""
F=500/234.48  # median arbitrator fee / median single-dispute QPA, in QPA units
for label,where in [('all contested',''),('Medical Evaluators of Texas',"and \"Certified IDR Entity\"='Medical Evaluators of Texas'"),('single disputes',"and \"Type of Dispute\"='Single'")]:
    rows=con.sql(f"select {bins} b, count(*) n, avg(pwin::int) w, median(po) P, median(ho) H from c where true {where} group by 1 order by 1").fetchall()
    base=[r for r in rows if r[0]=='b 2-3'][0]
    Eb=base[2]*base[3]+(1-base[2])*base[4]
    EbF=base[2]*base[3]+(1-base[2])*(base[4]-F)
    print('==',label,'baseline 2-3x: win',round(base[2],3),'expected award (x QPA)',round(Eb,2))
    print('band | n | actual win | median ask | breakeven win (no fees) | breakeven win (with fee) | expected award at actual win')
    for b,n,w,P,H in rows:
        be=(Eb-H)/(P-H) if P>H else None
        beF=(EbF-(H-F))/(P-(H-F))
        print(b,n,round(w,3),round(P,2),None if be is None else round(be,3),round(beF,3),round(w*P+(1-w)*H,2))
