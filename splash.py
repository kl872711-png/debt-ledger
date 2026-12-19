p='www/index.html'
s=open(p,encoding='utf-8').read()
if 'id="splash"' in s:
    print('موجود مسبقاً'); raise SystemExit
css='''#splash{position:fixed;inset:0;z-index:99;background:linear-gradient(160deg,#0a7d5a,#065c42);color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:24px;transition:opacity .5s}
#splash .lg{font-size:72px}#splash h1{margin:12px 0 4px;font-size:28px}#splash p{margin:4px 0;opacity:.9}
#splash a{color:#fff;font-size:22px;font-weight:bold;direction:ltr;display:inline-block;margin-top:14px;padding:10px 20px;border:2px solid #fff;border-radius:30px}
#splash button{width:auto;margin-top:28px;padding:12px 40px;background:#fff;color:#0a7d5a;font-weight:bold}
'''
html='''<div id="splash"><div class="lg">📒</div><h1>دفتر الديون</h1><p>تطوير</p><h2 style="margin:0">محمود الجبوري للبرمجة</h2><p>للتواصل والاستفسار</p><a href="tel:PHONE">PHONE</a><button onclick="hs()">دخول</button></div>
<script>function hs(){var e=document.getElementById("splash");e.style.opacity=0;setTimeout(function(){e.remove()},500)}setTimeout(hs,4000)</script>
'''
s=s.replace('</style>',css+'</style>',1)
s=s.replace('<header>',html+'<header>',1)
open(p,'w',encoding='utf-8').write(s)
print('تم')
