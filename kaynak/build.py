import json,subprocess,html
from PIL import Image
from playwright.sync_api import sync_playwright as P
# page,name,num,model,cat,headline,sub,chips,palette,scene,file,caption
D=[
(15,"BEAM","312F","SPL-LED-312F","BEAM","SAHNEDE|KASIRGA.","IP65 · 2° ışın",[("150 W","Güç"),("IP65","Koruma"),("2°","Işın açısı"),("19/22","DMX kanal")],0,0,"01_Beam_312F","Sahnede kasırga. 🌪️\n\nBeam 312F, 2° dar ışını ve renkli LED halkasıyla sahnede hemen fark edilir.\n\n▪️ 80W beyaz LED + 60 × 0,2W RGB LED\n▪️ 5 metrede 65.600 lux\n▪️ 8 renk, 8 gobo, 18 prizma\n▪️ IP65 koruma, 7 kg","#beam #movinghead"),
(4,"PROFILE","1220IP","SPL-LED-1220IP","PROFILE","IŞIĞI|SEN KES.","4 bıçaklı framing · IP65",[("1400 W","Güç"),("IP65","Koruma"),("5–50°","Işın açısı"),("65","DMX kanal")],1,1,"02_Profile_1220IP","Işığı sen kes. ✂️\n\nProfile 1220IP, birbirinden bağımsız 4 bıçaklı framing sistemiyle ışığı tam istediğin yerde keser.\n\n▪️ 1200W beyaz LED, 7800K\n▪️ CMY renk karışımı + CTO\n▪️ 6 döner cam gobo, 5 sabit gobo, animasyon çarkı\n▪️ IP65 koruma, Art-Net","#profile #movinghead"),
(17,"WASH","R201","SPL-LED-R201","WASH","7 RENK.|TEK KAFA.","19 × 60W RGBLACP LED",[("900 W","Güç"),("IP65","Koruma"),("4,5–43°","Işın açısı"),("27 kg","Ağırlık")],2,2,"03_Wash_R201","7 renk, tek kafa. 🎨\n\nWash R201, her LED'inde 7 rengi bir araya getirir.\n\n▪️ 19 × 60W RGBLACP LED\n▪️ 4,5°–43° motorlu zoom\n▪️ 3 halka hâlinde LED kontrolü\n▪️ IP65 koruma, titreşimsiz çalışma","#wash #movinghead"),
(25,"EFFECT","3000IP","SPL-LED-3000IP","STAGE EFFECT","TEK VURUŞ.|TÜM SAHNE.","Strobe + wash + blinder",[("1000 W","Güç"),("IP65","Koruma"),("120°","Işın açısı"),("10,8 kg","Ağırlık")],3,1,"04_Effect_3000IP","Tek vuruş, tüm sahne. ⚡\n\nEffect 3000IP strobe, wash, blinder ve chase efektlerini tek cihazda sunar.\n\n▪️ 144 × 5W beyaz LED + 576 × 0,5W RGB LED\n▪️ Beyazda 8, RGB'de 16 bölüm\n▪️ 1–25 Hz strobe\n▪️ IP65 koruma","#strobe #blinder"),
(12,"BEAM","380IP","SPL-MHL-380IP","BEAM","UZAKTAN|GÖRÜNÜR.","15 metrede 200.000 lux",[("500 W","Güç"),("IP65","Koruma"),("2°","Işın açısı"),("19","DMX kanal")],4,0,"05_Beam_380IP","Uzaktan görünür. 🔦\n\nBeam 380IP, açık hava sahneleri için IP65 korumalı güçlü bir beam.\n\n▪️ 380W deşarj lambası, 8000K\n▪️ 15 metrede 200.000 lux\n▪️ 14 renk, üst üste binen 2 prizma\n▪️ 540° pan / 270° tilt","#beam #openair"),
(30,"BEAM BAR","60","SPL-LED-60","MOVING BAR","12 LED.|TEK BAR.","200° tilt · 4°–14° zoom",[("800 W","Güç"),("IP20","Koruma"),("4–14°","Işın açısı"),("25,7 kg","Ağırlık")],0,2,"06_Beam_Bar_60","12 LED, tek bar. 🌈\n\nBeam Bar 60, 12 adet 60W RGBW LED'i hareketli tek bir barda toplar.\n\n▪️ 200° tilt hareketi\n▪️ 4°–14° elektronik zoom\n▪️ 20'den 179'a kadar 7 farklı DMX kanal modu\n▪️ 220V'ta 8 cihaza kadar zincirleme bağlantı","#beambar #ledbar"),
(7,"BSW","481","SPL-LED-481","SPOT","ÜÇÜ|BİR ARADA.","Beam · Spot · Wash",[("500 W","Güç"),("3–23°","Işın açısı"),("24","DMX kanal"),("21,8 kg","Ağırlık")],3,0,"07_BSW_481","Üçü bir arada. 🎯\n\nBSW 481 ile beam, spot ve wash tek kafada.\n\n▪️ 400W beyaz LED, 8000K\n▪️ CMY renk karışımı + 9 renk\n▪️ 8 döner, 11 sabit gobo, 2 prizma\n▪️ 5 metrede 110.000 lux (3°)","#bsw #movinghead"),
(38,"BLINDER","616C","SPL-LED-616C","BLINDER","SALONU|UYANDIR.","2 × 300W RGBWA LED",[("293 W","Güç"),("IP65","Koruma"),("70°","Işın açısı"),("9,6 kg","Ağırlık")],2,1,"08_Blinder_616C","Salonu uyandır. 💥\n\nBlinder 616C, renkli blinder etkisini IP65 korumalı bir gövdede sunar.\n\n▪️ 2 × 300W RGBWA LED\n▪️ 70° ışın açısı\n▪️ 1–25 Hz strobe\n▪️ RDM desteği","#blinder #strobe"),
(44,"PAR","613","SPL-LED-613","STATIC","KÜÇÜK.|GÜÇLÜ.","100W COB RGBW LED",[("100 W","Güç"),("IP65","Koruma"),("2,8 kg","Ağırlık"),("4/7/9/10","DMX kanal")],0,1,"09_Par_613","Küçük gövde, güçlü ışık. 💡\n\nPar 613, 2,8 kg ağırlığıyla taşıması ve kurması kolay bir wash.\n\n▪️ 100W COB RGBW LED\n▪️ 16 bit doğrusal dimmer\n▪️ 1–30 Hz strobe\n▪️ IP65 koruma, alüminyum gövde","#par #ledpar"),
(11,"BEAM","420IP","SPL-MHL-420IP","BEAM","1,4°|KESKİNLİK.","15 metrede 420.000 lux",[("562 W","Güç"),("IP65","Koruma"),("1,4°","Işın açısı"),("16/20","DMX kanal")],1,0,"10_Beam_420IP","1,4° keskinlik. ⚔️\n\nBeam 420IP, 200 mm lensi ve 1,4° ışınıyla büyük sahneler için.\n\n▪️ 420W Ushio lamba, 8000K\n▪️ 15 metrede 420.000 lux\n▪️ 14 renk, 17 gobo, gökkuşağı efekti\n▪️ IP65 koruma, RDM desteği","#beam #movinghead"),
(28,"BAR","200Z","SPL-LED-200Z","BARS","ÇİZGİYİ|SEN ÇEK.","RGBW + beyaz + amber LED",[("460 W","Güç"),("IP65","Koruma"),("120°","Işın açısı"),("11 kg","Ağırlık")],4,2,"11_Bar_200Z","Çizgiyi sen çek. ✨\n\nBar 200Z; RGBW, beyaz ve amber LED'leri tek barda buluşturur.\n\n▪️ 1152 × 1W RGBW LED\n▪️ 192 × 3W beyaz + 96 × 3W amber LED\n▪️ Piksel kontrolü, Art-Net ve RDM\n▪️ IP65 koruma","#ledbar #pixelbar"),
(42,"FRESNEL","071","SPL-LED-071","STATIC","GERÇEK|RENKLER.","CRI ≥96 · 2700–6500K",[("400 W","Güç"),("15–55°","Işık açısı"),("3/7","DMX kanal"),("10,2 kg","Ağırlık")],5,1,"12_Fresnel_071","Gerçek renkler. 🎬\n\nFresnel 071, tiyatro, stüdyo ve sahne için yüksek renk doğruluğu sunar.\n\n▪️ 200W soğuk + 200W sıcak beyaz LED\n▪️ CRI ≥96, CQS ≥96\n▪️ 2700K–6500K ayarlanabilir renk sıcaklığı\n▪️ 15–55° ışık açısı","#fresnel #tiyatroışığı"),
(19,"WASH","663","SPL-LED-663","WASH","HER LED|SENİN.","Tekil LED kontrolü",[("640 W","Güç"),("IP65","Koruma"),("3,5–50°","Işın açısı"),("22 kg","Ağırlık")],2,0,"13_Wash_663","Her LED senin. 🔴🟢🔵\n\nWash 663'te her LED'i ayrı ayrı kontrol eder; ok, rakam, harf ve desenler oluşturursun.\n\n▪️ 19 × 40W RGBW LED\n▪️ 3,5°–50° zoom, çiçek efekti\n▪️ 7 farklı DMX kanal modu\n▪️ IP65 koruma","#wash #movinghead"),
(8,"SPOT","350","SPL-MHL-350","SPOT","KOMPAKT|VE HIZLI.","9000K · 6,75 kg",[("180 W","Güç"),("8–14°","Işın açısı"),("22","DMX kanal"),("6,75 kg","Ağırlık")],1,2,"14_Spot_350","Kompakt ve hızlı. ⚡\n\nSpot 350, 6,75 kg ağırlığıyla küçük ve orta boy sahnelere kolayca uyum sağlar.\n\n▪️ 150W LED, 9000K\n▪️ 29 LED'li RGB halka efekti\n▪️ 7 sabit, 6 döner gobo\n▪️ 6+12 çift katmanlı prizma","#spot #movinghead"),
]
import glob
out=[]
for d in D:
  fs=sorted(glob.glob(f"i{d[0]}-*.png")) if d[0]!=15 else ["r-003.png","r-004.png"]
  im=Image.open(fs[-2]).convert("RGB");im.putalpha(Image.open(fs[-1]).convert("L"))
  bb=im.getchannel("A").point(lambda v:255*(v>40)).getbbox();im=im.crop(bb)
  w,h=im.size;wide=w/h>1.15
  if wide: s=min(920/w,455/h);x=(1080-w*s)/2;y=940-h*s
  else: s=min(720/h,560/w);x=1030-w*s;y=1005-h*s
  if wide: y=975-h*s-(0 if h*s>300 else 70)
  im.resize((round(w*s),round(h*s)),Image.LANCZOS).save(f"cut/{d[10]}.png")
  out.append(dict(name=d[1],num=d[2],model=d[3],cat=d[4],h=d[5].split("|"),sub=d[6],chips=d[7],pal=d[8],scene=d[9],img=f"cut/{d[10]}.png",f=d[10],x=x,y=y,w=w*s,hh=h*s,wide=wide,scale=round(s,2)))
json.dump(out,open("d.json","w"),ensure_ascii=False)
print([(o['f'],o['scale'],o['wide']) for o in out])
json.dump([(d[10],d[1]+' '+d[2],d[11]+"\n\nDetaylı bilgi: www.sanyilights.com.tr\n\n#sanyilights #sahneışıkları #ışıksistemleri "+d[12]) for d in D],open("cap.json","w"),ensure_ascii=False)
s=open("t.html").read()
css=s[s.index("<style>"):s.index("</style>")]
css=css.replace("brightness(1.22) contrast(1.04) drop-shadow(-7px -2px 14px #7a5cff88) drop-shadow(8px 0 14px #ff3b6a66)","brightness(1.1) drop-shadow(-6px -2px 13px var(--g1)) drop-shadow(7px 0 13px var(--g2))")
js=r'''
const PAL=[['80,110,255','190,60,255','255,50,120','40,200,255','#1c0c3a'],['255,60,60','255,130,50','200,30,80','255,190,90','#2c0a14'],['255,60,170','130,70,255','60,220,255','255,120,60','#2a0a34'],['60,150,255','40,210,255','110,120,255','200,230,255','#07183a'],['40,220,170','50,160,255','120,255,140','60,220,255','#04262c'],['255,190,110','255,150,70','255,215,160','230,120,60','#2b1808']];
const H=1350,C=PAL[D.pal],B=document.body.style;
B.setProperty('--h','1350px');B.setProperty('--lt','56px');B.setProperty('--ht','196px');B.setProperty('--mb','250px');B.setProperty('--wb','44px');B.setProperty('--g1',`rgba(${C[0]},.6)`);B.setProperty('--g2',`rgba(${C[2]},.5)`);
c.width=1080;c.height=H;const x=c.getContext('2d');let sd=7+D.pal*31+D.scene*7;const R=()=>(sd=(sd*16807)%2147483647)/2147483647;
const fl=D.y+D.hh-(D.wide?14:48);
let g=x.createLinearGradient(0,0,0,fl);g.addColorStop(0,'#07060f');g.addColorStop(1,C[4]);x.fillStyle=g;x.fillRect(0,0,1080,fl);
g=x.createLinearGradient(0,fl,0,H);g.addColorStop(0,C[4]);g.addColorStop(.4,'#08060c');g.addColorStop(1,'#040408');x.fillStyle=g;x.fillRect(0,fl,1080,H-fl);
function blob(a,b,r,col,o){let g=x.createRadialGradient(a,b,0,a,b,r);g.addColorStop(0,`rgba(${col},${o})`);g.addColorStop(1,`rgba(${col},0)`);x.fillStyle=g;x.fillRect(a-r,b-r,2*r,2*r)}
function beam(a,b,ang,len,w0,w1,col,o){for(const[k,bl]of[[1,16],[.45,6]]){x.save();x.translate(a,b);x.rotate(ang);x.filter=`blur(${bl}px)`;let g=x.createLinearGradient(0,0,0,len);g.addColorStop(0,`rgba(${col},${o})`);g.addColorStop(1,`rgba(${col},0)`);x.fillStyle=g;x.beginPath();x.moveTo(-w0*k,0);x.lineTo(w0*k,0);x.lineTo(w1*k,len);x.lineTo(-w1*k,len);x.fill();x.restore()}}
function truss(y,h){x.strokeStyle='#2b2b38';x.lineWidth=7;x.beginPath();x.moveTo(0,y);x.lineTo(1080,y);x.moveTo(0,y+h);x.lineTo(1080,y+h);x.stroke();x.lineWidth=4;x.beginPath();for(let i=0;i<1080;i+=h){x.moveTo(i,y);x.lineTo(i+h/2,y+h);x.lineTo(i+h,y)}x.stroke()}
const px=D.x+D.w/2,py=D.y+D.hh*.42;
if(D.scene==1)truss(-8,38);
x.globalCompositeOperation='lighter';
if(D.scene==0)for(let i=0;i<9;i++){const a=60+i*120;beam(a,20,(i-4)*-.11+(i%2?.22:-.22),fl*1.05,5,48,C[i%4],.38);blob(a,20,46,C[i%4],.8);blob(a,20,14,'255,255,255',.9)}
if(D.scene==1)for(let i=0;i<5;i++){const a=108+i*216;beam(a,34,(i-2)*-.07,fl*1.02,14,150,C[i%4],.34);blob(a,34,60,C[i%4],.85);blob(a,34,18,'255,255,255',.9)}
if(D.scene==2)for(let i=0;i<13;i++){const t=(i-6)/6;beam(px+t*330,fl,Math.PI+t*.75,fl*1.05,6,44,C[i%4],.36);blob(px+t*330,fl,34,C[i%4],.7)}
for(let i=0;i<40;i++)blob(R()*1080,fl*(.35+R()*.7),140+R()*220,C[i%4],.04);
blob(px,py,D.wide?560:430,C[0],.36);
for(let i=0;i<12;i++){x.save();x.translate(0,fl);x.scale(1,.16);blob(60+i*90,60+R()*300,150,C[i%4],.3);x.restore()}
x.filter='blur(7px)';x.fillStyle=`rgba(${C[2]},.85)`;x.fillRect(0,fl-5,1080,10);x.filter='none';x.fillStyle=`rgba(${C[3]},.8)`;x.fillRect(0,fl-1,1080,2);
x.globalCompositeOperation='source-over';
x.save();x.translate(px,D.y+D.hh-6);x.scale(1,.07);g=x.createRadialGradient(0,0,0,0,0,D.w*.6);g.addColorStop(0,'rgba(0,0,0,.85)');g.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=g;x.fillRect(-D.w,-D.w,2*D.w,2*D.w);x.restore();
x.save();x.translate(220,300);x.scale(1,.55);g=x.createRadialGradient(0,0,0,0,0,580);g.addColorStop(0,'rgba(4,4,12,.75)');g.addColorStop(1,'rgba(4,4,12,0)');x.fillStyle=g;x.fillRect(-580,-580,1160,1160);x.restore();
g=x.createLinearGradient(0,940,0,1140);g.addColorStop(0,'rgba(4,4,10,0)');g.addColorStop(1,'rgba(4,4,10,.85)');x.fillStyle=g;x.fillRect(0,940,1080,410);
document.querySelector('.p').style.cssText=`left:${D.x}px;top:${D.y}px;width:${D.w}px`;
const h1=document.querySelector('h1');let fs=D.wide?104:92;const mx=D.wide?900:D.x-66-(D.y>330?-170:18);
h1.style.whiteSpace='nowrap';h1.style.width='max-content';
document.fonts.ready.then(()=>{h1.style.fontSize=fs+'px';while(h1.offsetWidth>mx&&fs>56){fs-=2;h1.style.fontSize=fs+'px'}document.querySelector('.sub').style.top=(196+h1.offsetHeight+20)+'px';document.body.dataset.ok=fs});
'''
css=css.replace("88px/.97","88px/1.07")
with P() as p:
  b=p.chromium.launch();g=b.new_page(viewport=dict(width=1080,height=1350))
  for o in out:
    chips="".join(f"<div>{a}<span>{c}</span></div>" for a,c in o['chips'])
    t=f"<html><head><meta charset=utf8>{css}</style></head><body><canvas id=c></canvas><img class=p src='{o['img']}'><img class=l src=lg.png><div class=tag><b>—</b>{o['cat']}</div><h1>{'<br>'.join(o['h'])}</h1><div class=sub>{o['sub']}</div><div class=m>{o['name']} <i>{o['num']}</i><small>{o['model']}</small></div><div class=c>{chips}</div><div class=w>www.sanyilights.com.tr</div><script>const D={json.dumps(o,ensure_ascii=False)};{js}</script></body></html>"
    open("_p.html","w").write(t);g.goto("file:///home/claude/_p.html");g.wait_for_selector("body[data-ok]");g.wait_for_timeout(200)
    g.screenshot(path=f"out/{o['f']}.jpg",type="jpeg",quality=94)
