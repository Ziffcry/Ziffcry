from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import json, urllib.request, math

ROOT = Path(__file__).resolve().parent
API = ("https://api.open-meteo.com/v1/forecast?latitude=5.4112&longitude=103.0369"
       "&current=temperature_2m,weather_code,wind_speed_10m&timezone=Asia%2FKuala_Lumpur")
req = urllib.request.Request(API, headers={"User-Agent":"Ziffcry-profile/1.0"})
with urllib.request.urlopen(req, timeout=20) as response:
    weather=json.load(response)["current"]
temperature=round(weather["temperature_2m"]); code=weather["weather_code"]; wind=round(weather["wind_speed_10m"])
if code==0: condition="CLEAR"
elif code in (1,2): condition="PARTLY CLOUDY"
elif code==3: condition="OVERCAST"
elif code in (45,48): condition="FOGGY"
elif code in (51,53,55,56,57): condition="DRIZZLE"
elif code in (61,63,65,66,67,80,81,82): condition="RAIN"
elif code in (71,73,75,77,85,86): condition="SNOW"
elif code in (95,96,99): condition="THUNDER"
else: condition="WEATHER UPDATE"
W,H,S=480,180,2
regular=ImageFont.truetype(str(ROOT/"Silkscreen-Regular.ttf"),size=7)
bold=ImageFont.truetype(str(ROOT/"Silkscreen-Bold.ttf"),size=9)
frames=[]
projects=[
("BURNOUT GUARD","PYTHON / FLASK / RANDOM FOREST","#49d8bc"),
("BINA PANTUN","PYTHON / GEMMA 3 / GEMINI API","#f5ce7b"),
("CIKGU PLANNER","POWER BI / DAX / DOSM","#ff984e"),
("TELCO CHURN","POWER BI / RETENTION ANALYSIS","#41c7d5"),
("GURINDAM CMS","PHP / JAVASCRIPT / SQL","#cb8be8"),
("CV GENERATOR","JAVA / WEB","#8cc8ff")]
def tx(d,xy,s,col,f=regular): d.text(xy,s,font=f,fill=col)
for frame in range(108):
 im=Image.new("RGB",(W,H),"#101522");d=ImageDraw.Draw(im)
 d.rectangle((17,18,147,105),fill="#26334a",outline="#52627a",width=2)
 d.rectangle((23,24,141,100),fill="#101d34")
 for i in range(12):
  x,y=28+(i*23)%106,30+(i*17)%62
  d.rectangle((x,y,x+1,y+1),fill="#e3c783")
 d.rectangle((73,24,75,100),fill="#60708a");d.rectangle((23,62,141,64),fill="#60708a")
 for x,y,w,h in [(29,80,19,20),(51,71,22,29),(77,86,18,14),(98,75,17,25),(119,83,17,17)]:
  d.rectangle((x,y,x+w,y+h),fill="#1d3850")
  for wy in range(y+4,y+h-2,6):
   for wx in range(x+3,x+w-2,6):d.rectangle((wx,wy,wx+2,wy+2),fill="#4f9f9d" if (wx+wy+frame)%3 else "#e4bd6d")
 d.rectangle((25,28,139,57),fill="#18253a")
 tx(d,(28,31),"LOCAL WEATHER","#dce7f2",regular)
 tx(d,(28,44),f"{condition}  {temperature}C","#f5ce7b",bold)
 if code in (0,1):
  d.rectangle((123,35,127,39),fill="#f5ce7b");d.rectangle((124,33,126,41),fill="#f5ce7b");d.rectangle((121,37,129,37),fill="#f5ce7b")
 else:
  d.rectangle((120,38,131,42),fill="#a7bdd1");d.rectangle((123,35,128,40),fill="#a7bdd1")
  if code in (51,53,55,56,57,61,63,65,66,67,80,81,82,95,96,99):
   for x in (122,127):d.rectangle((x,44,x+1,47),fill="#6fc8dc")
 d.rectangle((12,123,468,135),fill="#986b49");d.rectangle((22,135,31,173),fill="#634735");d.rectangle((444,135,453,173),fill="#634735")
 for i,(label,color) in enumerate([("PYTHON","#376c83"),("DAX","#926b45"),("JAVA","#7c4c58")]):
  y=114+i*4;d.rectangle((52+i*3,y,137-i*2,y+5),fill=color,outline="#bac2cb")
 d.rectangle((157,29,358,124),fill="#293244",outline="#91a6bd",width=2);d.rectangle((164,36,351,115),fill="#111b2a")
 d.rectangle((170,41,345,52),fill="#1c2b3d");d.rectangle((175,45,179,49),fill="#5be1ae");tx(d,(184,43),"ZIFFCRY / PROJECTS","#d8e5ef")
 name,stack,accent=projects[(frame//18)%len(projects)]
 tx(d,(177,61),name,accent,bold);tx(d,(177,78),stack,"#c3cede")
 d.rectangle((177,97,338,100),fill="#354154");d.rectangle((177,97,177+161*(frame%18+1)//18,100),fill=accent)
 # Draw the seated long-haired silver tabby larger, with a white bib and paws.
 def cat_rect(box,color):
  cx,cy,scale=418,112,1.35
  x1,y1,x2,y2=box
  d.rectangle((round(cx+(x1-cx)*scale),round(cy+(y1-cy)*scale),
               round(cx+(x2-cx)*scale),round(cy+(y2-cy)*scale)),fill=color)
 for y,left,right in [(105,405,422),(108,400,427),(112,395,432),(117,392,435),(122,394,436),(127,399,432),(132,405,427)]:
  cat_rect((left,y,right,y+6),"#bcbcc0")
 cat_rect((402,111,429,129),"#e6e4e0")
 cat_rect((398,116,405,130),"#efeee9");cat_rect((425,116,432,129),"#efeee9")
 cat_rect((405,129,414,134),"#deddd9");cat_rect((419,129,429,134),"#e8e7e2")
 cat_rect((404,92,424,111),"#babac0")
 cat_rect((400,96,428,106),"#b5b5bb")
 cat_rect((403,87,410,97),"#b5b5bb");cat_rect((420,87,428,97),"#b5b5bb")
 cat_rect((405,90,408,95),"#827c82");cat_rect((423,90,426,95),"#827c82")
 cat_rect((407,96,421,100),"#85828a")
 cat_rect((400,101,404,106),"#99989e");cat_rect((424,101,428,106),"#99989e")
 cat_rect((406,101,410,104),"#c6bb83");cat_rect((419,101,423,104),"#c6bb83")
 eye="#38363c" if frame%24 not in (0,1) else "#babac0"
 cat_rect((407,101,409,104),eye);cat_rect((420,101,422,104),eye)
 cat_rect((402,105,408,108),"#e6e4e0");cat_rect((421,105,427,108),"#e6e4e0")
 cat_rect((413,105,417,108),"#796d70");cat_rect((414,108,416,110),"#5b5054")
 # Slow tail swish and occasional green-gold eye blink.
 ty=116+int(2*math.sin(frame*math.pi/54));cat_rect((431,ty,445,ty+2),"#b5b5bb");cat_rect((442,ty-3,445,ty),"#a3a3aa")
 tx(d,(18,161),"NAZIF UDIN","#b9c8d8",bold)
 frames.append(im.resize((W*S,H*S),Image.Resampling.NEAREST))
frames[0].save(ROOT/"study-desk.gif",save_all=True,append_images=frames[1:],duration=180,loop=0,optimize=True,disposal=2)
print(f"Local weather updated: {condition}, {temperature}C, wind {wind} km/h")


