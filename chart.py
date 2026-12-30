bg,fg,accent='#faf2df','#27243d','#ab4129'
title,head,sub,desc='SHELFSIGNAL    /    DAY 16','One shirt, three sizes.','Two different winners.','28 simulated days   /   Which size would you restock?'
from PIL import Image,ImageDraw,ImageFont
from matplotlib.font_manager import findfont,FontProperties
import csv
im=Image.new('RGB',(1200,1350),bg)
d=ImageDraw.Draw(im)
def text(x,y,s,size,color=fg,b=True):
 f=ImageFont.truetype(findfont(FontProperties(family='DejaVu Sans',weight='bold' if b else 'normal')),size)
 assert x+f.getlength(s)<1198,s
 d.text((x,y),s,font=f,fill=color)
text(65,56,title,27);text(892,56,'ADNAN ALAM',26)
text(59,145,head,78);text(59,245,sub,76,accent)
text(65,380,desc,32,fg,False)
rows=list(csv.DictReader(open('results.csv')))
for j,(key,label) in enumerate([('units_sold','Total units sold'),('units_per_full_day','Units per fully stocked day')]):
 y=485+j*320
 text(65,y,label,39)
 high=max(float(r[key]) for r in rows)
 for i,r in enumerate(sorted(rows,key=lambda a:-float(a[key]))):
  v=float(r[key]); yy=y+76+i*65
  text(68,yy,r['size'],31)
  d.rounded_rectangle((142,yy,142+815*v/high,yy+40),8,accent if i==0 else '#938bac')
  text(162+815*v/high,yy,str(int(v)),31)
text(65,1130,'M had stock for 28 days. L had stock for only 14.',38,accent)
d.line((65,1210,1135,1210),fg,2)
text(65,1250,'Synthetic inventory   /   SQLite + Python   /   AI-assisted analysis',26)
im.save('chart.png')
