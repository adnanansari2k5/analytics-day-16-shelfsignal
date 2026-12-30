"""Rebuild the synthetic shelf log and run the SQLite audit."""
from pathlib import Path
import csv,sqlite3
db=sqlite3.connect(':memory:')
db.execute('CREATE TABLE shelf(day INTEGER,size TEXT,opening INTEGER,sold INTEGER CHECK(sold BETWEEN 0 AND opening),PRIMARY KEY(day,size))')
def save(name,head,rows):
    with open(name,'w',newline='') as f:
        w=csv.writer(f)
        w.writerow(head)
        w.writerows(rows)
rows=[]
for day in range(1,29):
    for size,base,days in [('M',4,28),('L',6,14),('S',3,21)]:
        stock=12 if ((day-1)*9)%28<days else 0
        rows.append((day,size,stock,min(stock,base+[-1,0,1,0,0,1,-1][(day-1)%7])))
db.executemany('INSERT INTO shelf VALUES(?,?,?,?)',rows)
save('shelf.csv',['day','size','opening','sold'],rows)
sql=Path('audit.sql').read_text()
cur=db.execute(sql)
result=cur.fetchall()
print(result)
save('results.csv',[x[0] for x in cur.description],result)
for size,units,empty,days,rate in result:
    pairs=[(o,s) for _,z,o,s in rows if z==size]
    assert len(pairs)==28 and units==sum(v for _,v in pairs)
    assert empty==sum(o==0 for o,v in pairs)
    valid=[v for o,v in pairs if o>v]
    assert days==len(valid) and rate==round(sum(valid)/len(valid),2)
assert result[0][0]=='M' and max(result,key=lambda r:r[-1])[0]=='L'
db.executemany('INSERT INTO shelf VALUES(?,?,?,?)',[(1,'X',1,1),(2,'X',0,0)])
assert ('X',1,1,0,None) in db.execute(sql).fetchall()
