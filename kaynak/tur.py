import json,re,sys,os,subprocess
from PIL import Image
from playwright.sync_api import sync_playwright as P
src=open('build.py').read()
ns={}; exec(src[:src.index("import glob")],ns); D=ns['D']
# styles / script of composition A
s=open("t.html").read();css=s[s.index("<style>"):s.index("</style>")]
css=css.replace('font-weight:800;font-size:40px}','font-weight:800;font-size:40px;white-space:nowrap;overflow:hidden}').replace("brightness(1.22) contrast(1.04) drop-shadow(-7px -2px 14px #7a5cff88) drop-shadow(8px 0 14px #ff3b6a66)","brightness(1.1) drop-shadow(-6px -2px 13px var(--g1)) drop-shadow(7px 0 13px var(--g2))").replace("88px/.97","88px/1.07")
i=src.index("js=r'''")+7;js=src[i:src.index("'''",i)]
fit="const M=document.querySelector('.m');let ms=74;while(M.scrollWidth>M.clientWidth+1&&ms>40){ms-=2;M.style.fontSize=ms+'px'}document.querySelectorAll('.c div').forEach(d=>{let f=40;while(d.scrollWidth>d.clientWidth&&f>22){f-=1;d.style.fontSize=f+'px'}});"
slug=lambda n:re.sub(r'[^A-Za-z0-9]+','_',n.replace('×','x')).strip('_')
items=[]
for d in D:
  items.append(dict(img=f"{d[0]}_0",name=d[1],num=d[2],model=d[3],cat=d[4],h=d[5].split('|'),sub=d[6],chips=[list(x) for x in d[7]],cap=d[11],tags=d[12]))
for l in open('urunler.txt'):
  a=[x.replace('#:',chr(1)) for x in l.rstrip('\n').split('|')]
  f=lambda t:t.replace(chr(1),':').strip()
  chips=[[f(v) for v in c.split(':')] for c in a[7].split(';')]
  head=f(a[5]).replace('~',' ')
  tr=str.maketrans({'I':'ı','İ':'i'});hl=head.translate(tr).lower();hl=re.sub(r'(^|[.] )(\w)',lambda m:m[1]+{'i':'İ','ı':'I'}.get(m[2],m[2].upper()),hl)
  for k in('dmx','led','rgb'): hl=re.sub(rf'\b{k}\b',k.upper(),hl,flags=re.I)
  bl=[f(b) for b in a[9].split(';')] if a[1]!='BELT' else [f(a[9].split(';')[0]),f(a[9].split(';')[1]),f(a[9].split(';')[2]),f(';'.join(a[9].split(';')[3:]))]
  items.append(dict(img=a[0],name=a[1],num=a[2],model=a[3],cat=a[4],h=f(a[5]).split('~'),sub=f(a[6]),chips=chips,cap=hl+"\n\n"+f(a[8])+"\n\n"+"\n".join("▪️ "+b for b in bl),tags=f(a[10])))
FOOT="\n\nDetaylı bilgi: www.sanyilights.com.tr\n\n#sanyilights #sahneışıkları #ışıksistemleri "
KAT={'BEAM':'beam robot','PROFILE':'profile robot','WASH':'wash robot','SPOT':'spot robot','STAGE EFFECT':'sahne efekt ışığı','MOVING BAR':'hareketli bar','BARS':'LED bar','DOT BAR':'dot bar','WALL WASHER':'wall washer','BLINDER':'blinder','STATIC':'sabit ışık','RETRO':'retro ışık','CHARGEABLE':'bataryalı ışık','LASER':'lazer','SMOKE':'sis makinesi','DMX UNITS':'ışık kontrol ürünü','LOAD LIFTER':'kaldırma ekipmanı'}
os.makedirs('t1',exist_ok=True);os.makedirs('t2',exist_ok=True)
red=Image.open('lg.png').convert('RGBA');al=red.getchannel('A');r=Image.new('RGBA',red.size,(214,18,30,255));r.putalpha(al);r.save('lgr.png')
CB='''<style>*{box-sizing:border-box;margin:0}body{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:Montserrat;color:#14141a;background:radial-gradient(circle at 50% 42%,#fff 0,#f1f2f5 38%,#c9cdd6 100%)}
.l{position:absolute;left:60px;top:52px;width:180px}.k{position:absolute;right:60px;top:74px;font-weight:800;font-size:24px;letter-spacing:4px;color:#d6121e}
.big{position:absolute;left:0;right:0;top:170px;text-align:center;font-weight:900;line-height:1;color:#14141a;white-space:nowrap;letter-spacing:-6px}
.disc{position:absolute;left:230px;top:352px;width:600px;height:600px;left:240px;border-radius:50%;border:26px solid #d6121e;opacity:.92}
.fl{position:absolute;border-radius:50%;background:radial-gradient(closest-side,#0009,#0000)}
.p{position:absolute}.bar{position:absolute;left:0;right:0;top:1010px;height:340px;background:#14141a;color:#fff;padding:34px 60px 0}.bar:before{content:"";position:absolute;left:0;top:0;width:100%;height:9px;background:#d6121e}
.n{display:flex;align-items:baseline;gap:18px;white-space:nowrap;font-weight:900;font-size:62px;letter-spacing:-1px}.n small{margin-left:auto;font-weight:600;font-size:27px;letter-spacing:0;color:#ffc24a}
.r{display:grid;grid-template-columns:repeat(4,1fr);margin-top:28px}.r div{border-left:2px solid #ffffff38;padding-left:18px;font-weight:800;font-size:36px;white-space:nowrap}.r div:first-child{border:0;padding-left:0}.r span{display:block;font-weight:500;font-size:21px;color:#c9cad6;margin-top:4px}
.w{position:absolute;left:60px;right:60px;bottom:30px;display:flex;justify-content:space-between;font-weight:600;font-size:23px;color:#e6e6ee}</style>'''
def page(o,b):
  im=f"allcut/{o['img']}.png";w,h=Image.open(im).size
  if b==1:
    wide=w/h>1.15
    k=min(920/w,455/h) if wide else min(720/h,560/w)
    W,H=w*k,h*k;x=(1080-W)/2 if wide else 1030-W;y=975-H-(0 if H>300 else 70) if wide else 1005-H
    o2=dict(o,x=x,y=y,w=W,hh=H,wide=wide)
    chips="".join(f"<div>{a}<span>{c}</span></div>" for a,c in o['chips'])
    return f"<html><head><meta charset=utf8>{css}</style></head><body><canvas id=c></canvas><img class=p src='{im}'><img class=l src=lg.png><div class=tag><b>—</b>{o['cat']}</div><h1>{'<br>'.join(o['h'])}</h1><div class=sub>{o['sub']}</div><div class=m>{o['name']} <i>{o['num']}</i><small>{o['model']}</small></div><div class=c>{chips}</div><div class=w>www.sanyilights.com.tr</div><script>const D={json.dumps(o2,ensure_ascii=False)};{js}{fit}</script></body></html>"
  k=min(900/w,600/h,3);W,H=w*k,h*k;x=(1080-W)/2;y=960-H-(0 if H>330 else 130)
  chips="".join(f"<div>{a}<span>{c}</span></div>" for a,c in o['chips'])
  return f"<html><head><meta charset=utf8>{CB}</head><body><div class=big>{o['num']}</div><div class=disc></div><div class=fl style='left:{x-30}px;width:{W+60}px;top:{y+H-34}px;height:64px'></div><img class=p src='{im}' style='left:{x}px;top:{y}px;width:{W}px'><img class=l src=lgr.png><div class=k>{o['cat']}</div><div class=bar><div class=n><span>{o['name']} {o['num']}</span><small>{o['sub']}</small></div><div class=r>{chips}</div><div class=w><span>{o['model']}</span><span>www.sanyilights.com.tr</span></div></div><script>const B=document.querySelector('.big');let f=196;B.style.fontSize=f+'px';while(B.scrollWidth>1080&&f>90){{f-=6;B.style.fontSize=f+'px'}}B.style.top=(238-f/2)+'px';const N=document.querySelector('.n'),q=N.querySelector('small');let a=62,z=27;while(N.scrollWidth>N.clientWidth+1&&a>38){{a-=1;z=Math.max(20,z-.4);N.style.fontSize=a+'px';q.style.fontSize=z+'px'}}document.querySelectorAll('.r div').forEach(d=>{{let f=36;while(d.scrollWidth>d.clientWidth&&f>20){{f-=1;d.style.fontSize=f+'px'}}}});document.body.dataset.ok=1</script></body></html>"
q=[]
with P() as p:
  br=p.chromium.launch();g=br.new_page(viewport=dict(width=1080,height=1350))
  for n,o in enumerate(items):
    o['pal']=(n*2+n//5)%5 if o['cat']!='STATIC' or 'FRESNEL' not in o['name'] else 5;o['scene']=n%3
    nm=slug(o['name']+' '+o['num'])
    for b in(1,2):
      if b==1 and n<14: continue
      fn=f"t{b}/{nm}.jpg";open("_p.html","w").write(page(o,b));g.goto("file:///home/claude/_p.html");g.wait_for_selector("body[data-ok]",state="attached");g.wait_for_timeout(120);g.screenshot(path=fn,type="jpeg",quality=92)
      if b==1: cap=o['cap']+FOOT+o['tags']
      else:
        t=f"{o['name']} {o['num']} | {KAT[o['cat']]}\n\n"+"\n".join(f"✅ {c}: {a}" for a,c in o['chips'])
        extra=[x[3:] if x.startswith('▪️ ') else x for x in o['cap'].split('\n') if x.startswith('▪️')]
        t+="\n\nÖne çıkanlar:\n"+"\n".join("🔹 "+re.sub('^▪️ ?','',x) for x in extra if True)
        cap=t+"\n\nFiyat ve detay için mesaj gönderin."+FOOT+o['tags']
      q.append(dict(tur=b,sira=n,dosya=f"tur{b}/{nm}.jpg",urun=o['name']+' '+o['num'],metin=cap))
q.sort(key=lambda z:(z['tur'],z['sira']));json.dump(q,open('kuyruk.json','w'),ensure_ascii=False,indent=1);print(len(q))
