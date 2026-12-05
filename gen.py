from PIL import Image, ImageDraw, ImageFont
import textwrap, math, os
W,H=2000,3120
SAND=(232,213,168); INK=(24,28,34); PAPER=(250,246,235); TEAL=(0,92,96); RED=(190,35,35); GOLD=(245,166,35); BLUE=(28,86,150); GREEN=(22,125,78); PURPLE=(102,62,150)
img=Image.new('RGB',(W,H),PAPER); d=ImageDraw.Draw(img)
def F(n,b=True):
 p='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if b else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
 return ImageFont.truetype(p,n)
def T(x,y,s,f,c=INK,anchor=None): d.text((x,y),s,font=f,fill=c,anchor=anchor)
def wrap(x,y,s,f,w,c=INK,lh=None,maxl=9):
 lh=lh or int(f.size*1.18); words=s.split(); lines=[]; cur=''
 for word in words:
  t=(cur+' '+word).strip()
  if d.textlength(t,font=f)<=w: cur=t
  else: lines.append(cur); cur=word
 if cur: lines.append(cur)
 for i,line in enumerate(lines[:maxl]): T(x,y+i*lh,line,f,c)
 return y+min(len(lines),maxl)*lh
def box(x,y,x2,y2,fill,outline=INK,wd=3,r=14): d.rounded_rectangle([x,y,x2,y2],r,fill=fill,outline=outline,width=wd)
# ticker top
d.rectangle([0,0,W,52],fill=INK)
T(24,12,'LIVE • 41 STORIES • HORMUZ CLAIM • US PAYROLL -6,000 • RBI 6.00% • BITCOIN $50,000 • PAPUA 64',F(26), (255,225,120))
# sand masthead, big date centre
d.rectangle([0,52,W,252],fill=SAND); d.line([0,252,W,252],fill=INK,width=6)
T(28,66,'THE DAILY',F(54)); T(28,126,'SIGNAL',F(72),RED)
T(1000,62,'FRIDAY',F(76),INK,'ma'); T(1000,142,'4 DECEMBER 2026',F(72),TEAL,'ma')
T(1000,222,'Two-source checked  •  Claims labelled  •  Earlier dates kept separate',F(24),INK,'ma')
# DATE CHECK top right
box(1510,66,1976,238,(255,255,255),RED,4,10)
T(1530,74,'DATE CHECK',F(34),RED); T(1530,116,'Fri 4 Dec = developments below',F(23))
T(1530,148,'Thu 3 Dec quarantined at foot',F(23)); T(1530,180,'Hormuz: 3-tanker = CLAIM Fri',F(23),RED); T(1530,208,'1-tanker claim was Thu 3 Dec',F(22))
# number strip under masthead
d.rectangle([0,252,W,322],fill=TEAL)
nums=[('64','Papua+Kendari toll'),('-6,000','US Nov payroll'),('6.00%','India repo rate'),('$50k','Bitcoin test'),('8,700t','N. Korea sub'),('23 yrs','Yoon sentence')]
for i,(a,b) in enumerate(nums):
 x=28+i*330; T(x,256,a,F(40),(255,255,255)); T(x,300,b,F(18),(210,245,240))
# HERO left middle: Hormuz claim scene
box(24,342,1160,920,(214,235,245),INK,4,16)
d.rectangle([40,358,1144,680],fill=(42,120,175))
for i in range(18): d.arc([40+i*62,625+(i%3)*14,130+i*62,675+(i%3)*14],0,180,fill=(180,225,245),width=4)
# land masses
d.polygon([(40,358),(520,358),(430,520),(40,610)],fill=(222,196,132))
d.polygon([(760,358),(1144,358),(1144,560),(930,500)],fill=(205,176,112))
T(70,380,'IRAN',F(30)); T(930,390,'MUSANDAM',F(28)); T(90,650,'KHASAB',F(26),(255,255,255))
def tanker(cx,cy,flip=1):
 d.polygon([(cx-150*flip,cy),(cx+130*flip,cy),(cx+90*flip,cy+42),(cx-105*flip,cy+42)],fill=(35,42,52))
 d.rectangle([cx-95*flip,cy-38,cx+75*flip,cy],fill=(225,225,225),outline=INK,width=3)
 d.rectangle([cx+55*flip,cy-78,cx+95*flip,cy-38],fill=RED)
 for j in range(5): d.ellipse([cx-55+j*28,cy-105-j*9,cx-15+j*28,cy-55-j*9],fill=(245,120,25) if j%2 else GOLD)
for cx,cy in [(330,540),(650,590),(940,540)]: tanker(cx,cy)
for cx,cy in [(500,645),(790,655),(1080,630)]:
 d.ellipse([cx-18,cy-18,cx+18,cy+18],fill=INK)
 for a in range(0,360,45): d.line([cx,cy,cx+34*math.cos(math.radians(a)),cy+34*math.sin(math.radians(a))],fill=INK,width=5)
box(52,696,300,758,RED,RED,2,8); T(72,706,'5  CLAIM',F(42),(255,255,255))
T(320,706,'IRGC: 3 TANKERS HIT MINES',F(42),RED)
wrap(52,770,'Claimed Friday: three tankers struck mines overnight and burned — two north of Khasab, one near Musandam. No ship names or casualties given; not independently verified. Distinct from the 1 Dec claim and Thu 3 Dec one-tanker claim.  AP · Arab News',F(29,False),1080,INK,36,4)
# MAP pin centre-bottom of left block
box(24,940,1160,1340,(238,242,220),INK,4,16)
T(48,954,'PIN MAP — WHERE FRIDAY MOVED',F(36),TEAL)
# stylised continents
for poly in [[(70,1030),(300,1005),(360,1120),(250,1240),(110,1225)],[(390,1015),(650,1000),(760,1100),(680,1215),(470,1245),(380,1140)],[(790,1020),(1080,1005),(1120,1140),(950,1255),(800,1190)],[(850,1225),(1040,1215),(1080,1290),(900,1295)]]:
 d.polygon(poly,fill=(196,214,170),outline=(120,150,110))
pins=[(1010,1255,'1 Papua'),(620,1035,'2 Sarov'),(560,1075,'3 Ukraine'),(650,1135,'4 Gaza'),(710,1160,'5 Hormuz'),(500,1055,'6 Paris/Moscow'),(190,1105,'7 USA'),(760,1180,'8 India'),(960,1105,'11 Seoul'),(980,1075,'12 N.Korea'),(680,1195,'13 Riyadh')]
for x,y,s in pins:
 d.ellipse([x-13,y-13,x+13,y+13],fill=RED,outline=(255,255,255),width=3); d.polygon([(x-9,y+8),(x+9,y+8),(x,y+34)],fill=RED); T(x+16,y-12,s,F(21))
T(48,1302,'Pins show story locations, not a navigation chart.',F(22,False),(90,90,90))
# ALSO 14-41 left bottom column
also=[
'14 OECD lifts global growth to 3.2% in 2026, 3.3% in 2027–28, Fri — OECD · Reuters',
'15 EU duties: China tyres 23.89–24.01%, light thermal paper 28.8–70.5%, 5 yrs Fri — Reuters · MLex',
'16 Mercosur leaders meet Montevideo Fri amid Milei–Lula tension, trade debate — Reuters · CNA',
'17 Abby Choi ex-husband + 2 ex-in-laws guilty, life jail, Hong Kong Fri — AP · BBC',
'18 Ethiopia parliament Fri: amended constitution effective 8 Dec; amendments Thu 3 Dec — Abay/Fana · EthioAffairs/EBC',
'19 France+UK lead Paris talks Fri, ~40 states, Russian “shadow fleet” sanctions — Reuters · Le Monde',
'20 Estonia FM Tsahkna, interview Fri: close Baltic to Russia if it attacks EU/NATO — RND/Spiegel · DW',
'21 Kyiv mayor Fri mourning; city sometimes 700 MW of 1,600 MW needed — Reuters · SRN News',
'22 Bodies of 4 Syrian officers reach Damascus Fri; died Thu in Saudi, officially training accident, other reports link Houthi attack — SANA · Middle East Eye',
'23 Trump Fri: does not expect Putin at Florida G20 14–15 Dec; Russia to send senior official — AP · NY Post',
'24 John Bolton sentencing Fri 09:30 EST; prosecutors seek 5 yrs + $2.25m; outcome unconfirmed — Reuters · AP',
'25 Japan weighs 5-yr defence ~¥70tn / $439bn vs ¥43tn plan; undecided — Reuters · Traders Union',
'26 France Fri to back EU Tesla assisted-driving authorisation; vote 15 Dec — Reuters · CryptoBriefing',
'27 Six EU public banks plan ≥€500m defence-infrastructure funds, two funds possible 2027 — Reuters · Euronext',
'28 Tesla sends assisted-driving upgrade to some China models Fri; activation est. 2–6 weeks — Reuters · CarNewsChina',
'29 Kioxia files draft US listing, buyback up to 25% for ¥2.2tn Fri — Reuters · Morningstar',
'30 AirAsia Fri: mandatory carbon surcharge RM2–RM15 intl from 15 Jan — Reuters · AFP',
'31 Sensex Fri +429.57 / 0.52% to 83,796.94; Nifty +50.40 to 25,698.90 — Hindu BusinessLine · TradeBrains',
'32 Europe opens lower Fri: STOXX 600 -0.25% to 654.91 at 08:00 GMT after 6 rises — Reuters · Sharecast',
'33 Brent ~$93, gold ~$3,735/oz Fri snapshot amid US–Iran tension — Moneycontrol · Hindu BusinessLine',
'34 Verstappen fastest Abu Dhabi FP1 Fri 1:26.381; Leclerc +0.254, Hamilton +0.292 — BBC · F1i',
'35 Real Madrid Fri extends captain Fede Valverde to 30 June 2031 — Real Madrid · Reuters',
'36 Andhra chase 204/5, beat Punjab 203/8 by 5 wkts, first Syed Mushtaq Ali final Fri — IANS · UniqueScores',
'37 BCCI Fri: KL Rahul replaces Shreyas Iyer as India ODI vice-captain vs Sri Lanka 13–27 Dec — Reuters · ESPNcricinfo',
'38 Captain Amarinder Singh quits BJP, returns to Congress Fri after 5 yrs — Hindu BusinessLine · Devdiscourse',
'39 Esther Wanja Muthoni back in Kenya with baby Fri after 100-lashes sentence overturned 28 Nov — People Daily · PS Korir Sing’Oei',
'40 M5.3 quake 12:47 UTC Fri, 113 km NW of Lata, Solomon Is., depth 10 km — USGS/EarthquakeToday · Mastodon Earth Alerts',
'41 Baroda beat Vidarbha by 7 wkts, 167/3 chasing 162 Fri; final vs Andhra Sunday — Hollywoodbets · TechWordNews']
box(24,1360,1160,2990,(255,255,255),TEAL,4,14)
T(48,1372,'ALSO FRIDAY — 14 TO 41',F(38),TEAL)
y=1424
for s in also:
 y=wrap(48,y,s,F(22,False),1088,INK,26,2)+5
# 13 cards right
cards=[
('1','INDONESIA · PAPUA','62 dead in Papua + 2 in Kendari = 64; 69 injured, 11,111 displaced, Wamena 39 dead. Riots mainly 1–2 Dec, announced Fri. Reuters · AP · OFFICIAL',RED),
('2','RUSSIA · SAROV','5 staff dead at Sarov nuclear-weapons research centre Thu night 3 Dec, disclosed Fri. Powder charge exploded at conventional facility; radiation normal. Reuters · AP · OFFICIAL',PURPLE),
('3','UKRAINE · WAR','Ukraine says it hit Sverdlov explosives plant, Dzerzhinsk, overnight to Fri; Arsenal 53 also targeted, 2 industrial sites damaged. Reuters · General Staff · REPORTED',BLUE),
('4','GAZA · AID','Winter committee Fri calls displacement sites “disaster zones”, urges higher ground. 22,500 flooded/damaged tents announced Thu; boy drowned Wed. Anadolu · ANTARA',TEAL),
('5','IRAN · HORMUZ CLAIM','IRGC claims Fri 3 tankers hit mines overnight and burned: 2 north of Khasab, 1 near Musandam. Unverified. AP · Arab News · CLAIM',RED),
('6','RUSSIA · UK/FRANCE','Burnham–Macron transcript row grows Fri: UK envoy Nigel Casey calls it fake in Moscow; France summons senior Russian. Alleged call 16 Oct. Reuters · AP',PURPLE),
('7','USA · JOBS','Nov payroll -6,000 Fri release vs +90,000 expected; jobless 4.1%→4.0% as workforce shrank. Oct revised +144,000. Reuters · BLS · OFFICIAL',BLUE),
('8','INDIA · RATES','RBI Fri hikes repo 50bp, 5.50%→6.00%, MPC 5–1. Oct retail inflation 6.09%, above 6% cap; “calibrated tightening”. RBI · Reuters',GREEN),
('9','MARKETS · CRYPTO','Bitcoin tests $50,000 Fri, ~$51,100, lowest since Aug 2024; US spot ETFs lost $715.6m Thu. Snapshot, not close. CoinDesk · Reuters',GOLD),
('10','TECH · OPENAI','WSJ Fri: annual revenue to Nov ~$50bn, flat ~2 months, ~20% below Q4 internal target; Nvidia ~-4% early. WSJ · Investopedia · REPORTED',PURPLE),
('11','S. KOREA · COURTS','Seoul appeals court Fri cuts Yoon Suk Yeol 30→23 yrs over drone-to-North martial-law pretext case; Kim 23, Yeo 10. Reuters · Yonhap',BLUE),
('12','N. KOREA · SUBMARINE','S. Korean intel assessment Fri: exterior of first nuclear-powered sub, said 8,700t, nearing final construction; reactor/operation unclear. Reuters · Yonhap',TEAL),
('13','SAUDI · HOUTHI','Saudi air defence intercepts Houthi cruise missile toward Riyadh Fri, 2nd straight night. Debris injuring 4 was Thu. Al Jazeera · Gulf News/SPA',RED)]
y=342
for n,head,body,col in cards:
 h=178
 box(1184,y,1976,y+h,(255,255,255),col,4,12); d.rectangle([1184,y,1262,y+h],fill=col)
 T(1223,y+58,n,F(44),(255,255,255),'ma')
 # mini scene marks
 for k in range(3): d.ellipse([1198+k*22,y+128,1214+k*22,y+144],fill=(255,255,255))
 T(1278,y+10,head,F(30),col); wrap(1278,y+50,body,F(24,False),682,INK,29,4)
 y+=h+12
# quarantine footer
box(24,3010,1976,3096,(45,45,52),(45,45,52),2,10)
T(44,3018,'QUARANTINE — NOT FRIDAY 4 DEC:',F(25),(255,225,120))
wrap(44,3052,'Thu 3 Dec: González return · Carney emissions/C-39 · Kyiv mall attack · Nepal 3,915 · WMO El Niño · Kim returns · Huang testimony · CARE Nyala · Bangladesh ambush · UBS billionaires · Europa Clipper · Le Pen · AI accord · 1-tanker Hormuz · Houthi debris · Gaza tents. Earlier items keep their own dates in cards.',F(21,False),1910,(255,255,255),26,2)
box(1184,2830,1976,2990,(232,213,168),INK,4,12); T(1210,2850,'FRIDAY IN ONE LINE',F(34),RED); wrap(1210,2900,'Claims stay claims, Thursday stays Thursday, and all 41 Friday stories are numbered with sources.',F(26,False),740,INK,32,3)
img.save(os.path.join(os.path.dirname(os.path.abspath(__file__)),'entry.png'))
print('entry.png',img.size)
