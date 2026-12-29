import sys,json,pathlib
from PIL import Image,ImageDraw
src,out=pathlib.Path(sys.argv[1]),pathlib.Path(sys.argv[2])
s=src.read_text(encoding='utf-8')
alt='sync("Konto-Speicher hier nicht verfügbar. Stand wird nur lokal gespeichert, bitte Sicherung speichern.","bad")'
assert s.count(alt)==1
s=s.replace(alt,'sync("Gespeichert auf diesem Gerät. Sichere ab und zu mit „Alle Königreiche sichern“.","ok")')
s=s.replace('<title>Aufkleber Grundspiel</title>\n','').replace('<meta name="claude:viewport-fit-sides" content="cover">\n','')
head='''<!doctype html><html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Aufkleber</title>
<meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Aufkleber"><meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="theme-color" content="#f6f4ef" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#14161a" media="(prefers-color-scheme: dark)">
<link rel="apple-touch-icon" href="icon-180.png"><link rel="icon" href="icon-192.png"><link rel="manifest" href="manifest.json">
<style>html{-webkit-text-size-adjust:100%}body{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}[hidden]{display:none!important}</style>
</head><body>
'''
out.mkdir(parents=True,exist_ok=True)
import hashlib,time
ver=hashlib.sha1(s.encode('utf-8')).hexdigest()[:10]
upd='''<script>
/* Neue Version holen: GitHub Pages und iOS halten index.html bis zu 10 Minuten im Zwischenspeicher. */
(function(){var V="'''+ver+'''";
 function pruef(){fetch("version.json?t="+Date.now(),{cache:"no-store"}).then(function(r){return r.ok?r.json():null}).then(function(d){
  if(d&&d.v&&d.v!==V){try{if(sessionStorage.getItem("kl-upd")===d.v)return;sessionStorage.setItem("kl-upd",d.v)}catch(e){}
   location.replace(location.pathname+"?v="+d.v);}}).catch(function(){});}
 pruef();document.addEventListener("visibilitychange",function(){if(!document.hidden)pruef()});
})();
</script>
'''
(out/'index.html').write_text(head+s+upd+'\n</body></html>\n',encoding='utf-8')
(out/'version.json').write_text(json.dumps({"v":ver}),encoding='utf-8')
(out/'manifest.json').write_text(json.dumps({"name":"Königreich Legacy Aufkleber","short_name":"Aufkleber","start_url":"./","scope":"./","display":"standalone","background_color":"#f6f4ef","theme_color":"#f6f4ef","lang":"de","icons":[{"src":"icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png"}]},ensure_ascii=False,indent=1),encoding='utf-8')
def icon(n):
    S=n*4;im=Image.new('RGB',(S,S),'#0f7a4a');d=ImageDraw.Draw(im)
    cols=['#c99a06','#8a5a2b','#b3362b','#3f6f96']
    for i,c in enumerate(cols):
        x=S*(0.2+0.33*(i%2));y=S*(0.2+0.33*(i//2));w=S*0.27
        d.rounded_rectangle([x,y,x+w,y+w],radius=S*0.06,fill=c if i<3 else None,outline='#ffffff' if i==3 else None,width=int(S*0.02))
    im.resize((n,n),Image.LANCZOS).save(out/f'icon-{n}.png')
for n in (180,192,512): icon(n)
