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
regular=ImageFont.load_default(); bold=ImageFont.load_default(size=11)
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
 d.rectangle((25,28,139,57),fill="#18253a");tx(d,(29,31),"KUALA TERENGGANU","#dce7f2",bold);tx(d,(29,44),f"{condition}  {temperature}C","#f5ce7b",bold)
 if code in (0,1):
  d.rectangle((123,35,127,39),fill="#f5ce7b");d.rectangle((124,33,126,41),fill="#f5ce7b");d.rectangle((121,37,129,37),fill="#f5ce7b")
 else:
  d.rectangle((120,38,131,42),fill="#a7bdd1");d.rectangle((123,35,128,40),fill="#a7bdd1")
  if code in (51,53,55,56,57,61,63,65,66,67,80,81,82,95,96,99):
   for x in (122,127):d.rectangle((x,44,x+1,47),fill="#6fc8dc")
 d.rectangle((12,123,468,135),fill="#986b49");d.rectangle((22,135,31,173),fill="#634735");d.rectangle((444,135,453,173),fill="#634735")
 for i,(label,color) in enumerate([("PYTHON","#376c83"),("DAX","#926b45"),("JAVA","#7c4c58")]):
  y=114+i*4;d.rectangle((52+i*3,y,137-i*2,y+5),fill=color,outline="#bac2cb");tx(d,(58+i*3,y),label,"#f3ecdf")
 d.rectangle((157,29,358,124),fill="#293244",outline="#91a6bd",width=2);d.rectangle((164,36,351,115),fill="#111b2a")
 d.rectangle((170,41,345,52),fill="#1c2b3d");d.rectangle((175,45,179,49),fill="#5be1ae");tx(d,(184,43),"ZIFFCRY / WORKSPACE","#d8e5ef")
 name,stack,accent=projects[(frame//18)%len(projects)]
 tx(d,(177,60),"$ gh profile --now","#8ad6c6");tx(d,(177,74),"> "+name,accent,bold);tx(d,(177,87),stack,"#b8c5d5")
 d.rectangle((177,101,338,103),fill="#354154");d.rectangle((177,101,177+161*(frame%3+1)//3,103),fill=accent)
 tx(d,(177,108),"BUILDING WITH DATA AND CODE","#8494a9")
 d.rectangle((393,111,425,128),fill="#c4c3c0");d.rectangle((399,112,419,126),fill="#efeee9")
 d.rectangle((398,101,423,117),fill="#b8b9bd")
 d.rectangle((399,98,406,105),fill="#b8b9bd");d.rectangle((416,98,423,105),fill="#b8b9bd")
 d.rectangle((401,100,404,103),fill="#746f77");d.rectangle((418,100,421,103),fill="#746f77")
 # Soft gray tabby markings across the forehead and cheek.
 d.rectangle((407,102,409,103),fill="#85838a");d.rectangle((413,102,415,103),fill="#85838a")
 d.rectangle((410,101,412,104),fill="#85838a")
 d.rectangle((400,108,402,110),fill="#929197");d.rectangle((419,108,421,110),fill="#929197")
 eye="#424049" if frame%24 not in (0,1) else "#b8b9bd"
 d.rectangle((404,107,406,109),fill="#c4bc75");d.rectangle((416,107,418,109),fill="#c4bc75")
 d.rectangle((405,107,406,109),fill=eye);d.rectangle((417,107,418,109),fill=eye)
 d.rectangle((410,110,412,112),fill="#806f72")
 ty=113+int(2*math.sin(frame*math.pi/18));d.rectangle((423,ty,440,ty+2),fill="#c4c3c0");d.rectangle((437,ty-3,440,ty),fill="#c4c3c0")
 d.rectangle((374,136,448,153),fill="#1b2638",outline="#3b4b62");tx(d,(381,142),f"WIND {wind} KM/H","#9eb0c7")
 tx(d,(18,161),"NAZIF UDIN / COMPUTER SCIENCE","#b9c8d8",bold);tx(d,(350,161),"WEATHER: OPEN-METEO","#8292a8")
 frames.append(im.resize((W*S,H*S),Image.Resampling.NEAREST))
frames[0].save(ROOT/"study-desk.gif",save_all=True,append_images=frames[1:],duration=180,loop=0,optimize=True,disposal=2)
print(f"Kuala Terengganu: {condition}, {temperature}C, wind {wind} km/h")

