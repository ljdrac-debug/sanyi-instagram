import re,os
src=open('tur.py').read()
head=src[:src.index("q=[]\nwith P()")]
exec(head)
O=240
def story(o,b):
  h=page(o,b)
  if b==1:
    m=re.search(r'const D=(\{.*?\});\nconst PAL',h,re.S);d=json.loads(m[1]);d['y']+=O
    h=h.replace(m[1],json.dumps(d,ensure_ascii=False))
    for a,c in [("const H=1350","const H=1920"),("'--h','1350px'","'--h','1920px'"),("'--lt','56px'","'--lt','296px'"),("'--ht','196px'","'--ht','436px'"),("'--mb','250px'","'--mb','580px'"),("'--wb','44px'","'--wb','374px'"),("x.translate(220,300)","x.translate(220,540)"),("createLinearGradient(0,940,0,1140)","createLinearGradient(0,1180,0,1380)"),("x.fillRect(0,940,1080,410)","x.fillRect(0,1180,1080,740)"),("(196+h1.offsetHeight+20)","(436+h1.offsetHeight+20)"),("(D.y>330?-170:18)","(D.y>570?-170:18)")]:
      assert a in h,a
      h=h.replace(a,c)
  else:
    h=h.replace("width:1080px;height:1350px","width:1080px;height:1920px").replace("top:1010px;height:340px","top:1010px;height:680px").replace("bottom:30px","top:282px")
    h=h.replace("<body>","<body><div style='position:absolute;left:0;top:240px;width:1080px;height:1680px'>",1).replace("<script>","</div><script>",1)
  return h
n=0
with P() as p:
  g=p.chromium.launch().new_page(viewport=dict(width=1080,height=1920))
  for i,o in enumerate(items):
    o['pal']=(i*2+i//5)%5 if o['cat']!='STATIC' or 'FRESNEL' not in o['name'] else 5;o['scene']=i%3
    if i<14: o['pal'],o['scene']=D[i][8],D[i][9]
    for b in(1,2):
      os.makedirs(f't{b}h',exist_ok=True);nm=slug(o['name']+' '+o['num'])
      open("_p.html","w").write(story(o,b));g.goto("file:///home/claude/_p.html");g.wait_for_selector("body[data-ok]",state="attached");g.wait_for_timeout(120);g.screenshot(path=f"t{b}h/{nm}.jpg",type="jpeg",quality=90);n+=1
print(n)
