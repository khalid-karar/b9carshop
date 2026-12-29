#!/usr/bin/env python3
"""Builds index.html (Arabic) and en/index.html (English). Edit the text here, then run: python3 build.py"""
import json, html, urllib.parse
from pathlib import Path
from PIL import Image

SITE = "https://www.b9carshop.com"
TEL, WA = "+966590205155", "966590205155"
IG = "https://www.instagram.com/b9.dents_repairs/"
TT = "https://www.tiktok.com/@b950804"
CR = "7050745707"
PLACE = urllib.parse.quote("B9 لتعديل وشفط السيارات الدمام")
MAP_EMBED = f"https://www.google.com/maps?q={PLACE}&output=embed"
MAP_LINK = f"https://www.google.com/maps/search/?api=1&query={PLACE}"
REELS = [("DbX105Gsl1w", "gold-dent"), ("Dcs4RqPtGyT", "grey-rear"), ("DfPCyvAlh87", "audi-shop")]

AR = dict(
 lang="ar", dir="rtl", path="/", other=("en/", "English"),
 title="B9 لتعديل وشفط السيارات في الدمام | شفط صدمات بدون رش وسمكرة ودهان",
 desc="ورشة B9 في الدمام، طريق أبو حدرية، حي المنار: شفط الصدمات بدون رش (PDR) وسمكرة ودهان السيارات. فحص مجاني. 0590205155",
 name="B9 لتعديل وشفط السيارات",
 nav=[("#services","خدماتنا"),("#work","أعمالنا"),("#videos","فيديو"),("#visit","الموقع")],
 h1="نشيل الصدمة ونحافظ على دهان الوكالة",
 sub="ورشة B9 في الدمام: شفط وتعديل الصدمات على البارد، وسمكرة ودهان على يد فني دهان خبير.",
 wa="أرسل صورة الصدمة على واتساب", call="اتصل بنا",
 rating="<b>4.8 من 5</b> على خرائط قوقل، من 85 تقييماً",
 pull="اسحب الصدمة", d0="خطوط الضوء تنكسر مكان الصدمة. بهذه الطريقة يقرأ الفني سطح المعدن.", d1="رجعت الخطوط مستقيمة: السطح مستوٍ.",
 sv_h="خدماتنا", sv_p="نفحص السيارة أولاً، ثم نقترح الطريقة المناسبة لها.",
 main=("شفط الصدمات بدون رش (PDR)","نعيد تشكيل الصاج من الخلف بأدوات خاصة، فيبقى دهان المصنع كما هو. مناسبة لدنتات الأبواب وضربات المواقف وأضرار البَرَد ما دام الدهان سليماً.","بدون معجون وبدون رش، ولا حاجة لتغيير القطعة في الحالات المناسبة. تحافظ على لون سيارتك الأصلي وقيمتها."),
 services=[("سمكرة السيارات","للصدمات التي لا يكفيها الشفط: تعديل الأبواب والرفارف والشنطة وإرجاع القطعة لشكلها."),
   ("رش ودهان السيارات","فني دهان خبير لرش القطع المتضررة مع مطابقة لون السيارة، للخدوش العميقة والدهان المتشقق."),
   ("إصلاح أضرار الحوادث","فك وتعديل وشد للأضرار الأكبر في مقدمة السيارة أو جوانبها."),
   ("فحص مجاني","أرسل صورة الصدمة على واتساب لتقييم مبدئي، ثم نؤكده بالفحص في الورشة.")],
 work_h="قبل وبعد", work_p="صور من شغل الورشة.",
 red=("صدمات على سيارة حمراء","قبل وبعد الشفط"), silver=("باب وجانب سيارة فضية","قبل","بعد"),
 gal_h="من داخل الورشة",
 gal=[("suv-dent","صدمة في الرفرف الخلفي"),("sedan-dent","صدمة وخدوش في الباب"),("white-suv","خدوش وصدمة جانبية"),("grey-rear","ضرر خلفي بعد فك الصدام"),("heavy-repair","إصلاح حادث في المقدمة"),("audi-shop","أثناء العمل في الورشة")],
 vid_h="شاهد الشغل", play="تشغيل الفيديو", more="تابعنا على",
 when_h="متى يكفي الشفط، ومتى تحتاج دهان؟",
 yes_h="يكفي الشفط غالباً", yes=["الدهان سليم بدون تشققات","دنتة باب أو ضربة موقف","ضربات البرد الصغيرة"],
 no_h="تحتاج سمكرة أو دهان", no=["خدش عميق وصل للمعدن","دهان متشقق أو متقشر","صاج متمدد أو ممزق"],
 steps_h="كيف نشتغل", steps=[("أرسل الصورة","صورة واضحة للصدمة على واتساب."),("الفحص","نفحص السيارة في الورشة ونحدد الطريقة والسعر."),("الإصلاح","شفط أو سمكرة أو دهان حسب الحالة."),("الاستلام","تراجع النتيجة معنا قبل ما تستلم.")],
 rev_h="من تقييمات عملائنا على قوقل",
 quotes=["ماشاءالله على شغلهم وسعر رمزي كويس، يعدل الصدمه من دون رش بقدر المستطاع","ممتاز وسريع والمبلغ جدا رمزي","مكان جيد جداً وأسعاره ممتازة جداً"],
 src="تقييم على قوقل", all_rev="اقرأ كل التقييمات",
 form_h="اطلب تقييم الصدمة", form_p="اكتب التفاصيل، ويفتح لك واتساب برسالة جاهزة. بعدها أرفق صورة الصدمة وأرسل.",
 f_name="الاسم", f_car="نوع السيارة والموديل", f_part="مكان الصدمة", parts=["باب","رفرف","صدام","كبوت","شنطة","سقف","أكثر من مكان"], f_note="وصف مختصر", send="افتح واتساب", hello="السلام عليكم، أرغب بتقييم صدمة",
 visit_h="زورنا", front="واجهة ورشة B9", addr="طريق أبو حدرية، حي المنار، الدمام 32275",
 days=[("السبت إلى الخميس","8:00 ص – 8:00 م"),("الجمعة","مغلق")], dirs="الاتجاهات في خرائط قوقل",
 faq_h="أسئلة متكررة",
 faq=[("هل الشفط يأثر على دهان الوكالة؟","إذا كان الدهان سليماً، تتم العملية من خلف الصاج بدون رش، فيبقى الدهان الأصلي."),
   ("هل كل صدمة تنفع للشفط؟","لا. الخدوش العميقة والدهان المتشقق والمعدن المتمدد تحتاج سمكرة أو دهان. الفحص يحدد ذلك."),
   ("كم السعر؟","يعتمد على حجم الصدمة ومكانها. أرسل صورة لتقييم مبدئي.")],
 bar=("واتساب","اتصال"), tag="الدمام، المملكة العربية السعودية", cr="السجل التجاري", phone="059 020 5155")

EN = dict(
 lang="en", dir="ltr", path="/en/", other=("../", "العربية"),
 title="B9 Dent Repair, Dammam | Paintless dent removal, body work and paint",
 desc="B9 workshop on Abu Hadriyah Road, Al Manar, Dammam: paintless dent repair (PDR), body work and car painting. Free inspection. +966 59 020 5155",
 name="B9 Dent Repair",
 nav=[("#services","Services"),("#work","Our work"),("#videos","Videos"),("#visit","Visit")],
 h1="The dent goes. Your factory paint stays.",
 sub="B9 is a Dammam workshop for paintless dent repair, body work, and painting by an expert paint technician.",
 wa="WhatsApp a photo of the dent", call="Call us",
 rating="<b>4.8 out of 5</b> on Google Maps, from 85 reviews",
 pull="Pull the dent", d0="The light lines break where the panel is dented. This is how a technician reads the metal.", d1="The lines are straight again: the panel is level.",
 sv_h="Services", sv_p="We inspect the car first, then recommend the method that suits it.",
 main=("Paintless dent repair (PDR)","We reshape the panel from behind with dedicated tools, so the factory paint stays as it is. It suits door dings, parking knocks and hail damage when the paint is intact.","No filler, no spraying and, in suitable cases, no replacement parts. Your original colour and the car's value are preserved."),
 services=[("Body work","For damage that pulling alone cannot fix: doors, fenders and boot lids brought back into shape."),
   ("Car painting","Our expert paint technician resprays damaged panels and matches your colour, for deep scratches and cracked paint."),
   ("Accident repair","Strip-down, straightening and pulling for larger damage to the front or sides."),
   ("Free inspection","Send a photo on WhatsApp for a first opinion, then we confirm it at the workshop.")],
 work_h="Before and after", work_p="Photos of work done at the workshop.",
 red=("Dents on a red car","Before and after pulling"), silver=("Side of a silver sedan","Before","After"),
 gal_h="In the workshop",
 gal=[("suv-dent","Dent in a rear quarter panel"),("sedan-dent","Dented and scratched door"),("white-suv","Side dent and scratches"),("grey-rear","Rear damage with bumper removed"),("heavy-repair","Front-end accident repair"),("audi-shop","Job in progress")],
 vid_h="Watch the work", play="Play video", more="Follow us on",
 when_h="Dent pulling or paint work?",
 yes_h="Pulling is usually enough", yes=["Paint is intact with no cracks","Door ding or parking knock","Small hail dents"],
 no_h="Body work or paint is needed", no=["Deep scratch down to metal","Cracked or flaking paint","Stretched or torn metal"],
 steps_h="How it works", steps=[("Send a photo","A clear photo of the damage on WhatsApp."),("Inspection","We check the car at the workshop and agree the method and price."),("Repair","Pulling, body work or paint, as the damage requires."),("Handover","Check the result with us before you take the car.")],
 rev_h="What customers wrote on Google",
 quotes=["Great work at a very reasonable price. They fix the dent without spraying as far as possible.","Excellent, fast, and very reasonably priced.","A very good place with very good prices."],
 src="Google review, translated from Arabic", all_rev="Read all reviews",
 form_h="Ask about your dent", form_p="Fill in the details and WhatsApp opens with the message written. Then attach a photo and send.",
 f_name="Name", f_car="Car make and model", f_part="Where is the damage", parts=["Door","Fender","Bumper","Bonnet","Boot","Roof","Several places"], f_note="Short description", send="Open WhatsApp", hello="Hello, I would like a dent assessment",
 visit_h="Visit us", front="B9 workshop front", addr="Abu Hadriyah Road, Al Manar, Dammam 32275",
 days=[("Saturday to Thursday","8:00 am – 8:00 pm"),("Friday","Closed")], dirs="Directions in Google Maps",
 faq_h="Common questions",
 faq=[("Does dent pulling affect factory paint?","When the paint is intact, the work is done from behind the panel without spraying, so the original paint stays."),
   ("Can every dent be pulled?","No. Deep scratches, cracked paint and stretched metal need body work or paint. The inspection decides."),
   ("How much does it cost?","It depends on the size and position of the dent. Send a photo for a first estimate.")],
 bar=("WhatsApp","Call"), tag="Dammam, Saudi Arabia", cr="Commercial Registration", phone="+966 59 020 5155")

ROOT = Path(__file__).parent
e = lambda s: html.escape(s, quote=True)

def page(t):
    r = "" if t["lang"] == "ar" else "../"
    def img(n, alt, lazy=True):
        w, h = Image.open(ROOT/f"assets/img/{n}.webp").size
        return f'<img src="{r}assets/img/{n}.webp" width="{w}" height="{h}" alt="{e(alt)}"' + (' loading="lazy"' if lazy else '') + '>'
    fig = lambda n, c: f'<figure>{img(n, c)}<figcaption>{c}</figcaption></figure>'
    wa = f'https://wa.me/{WA}?text={urllib.parse.quote(t["hello"])}'
    ld = {"@context":"https://schema.org","@type":"AutoBodyShop","name":t["name"],"url":SITE+t["path"],"telephone":TEL,
      "image":SITE+"/assets/img/og.jpg","logo":SITE+"/assets/img/logo.png",
      "address":{"@type":"PostalAddress","streetAddress":t["addr"],"addressLocality":"Dammam","postalCode":"32275","addressCountry":"SA"},
      "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Saturday","Sunday","Monday","Tuesday","Wednesday","Thursday"],"opens":"08:00","closes":"20:00"}],
      "sameAs":[IG,TT]}
    nav = "".join(f'<a href="{h}">{x}</a>' for h,x in t["nav"])
    services = "".join(f'<article class="service"><h3>{a}</h3><p>{b}</p></article>' for a,b in t["services"])
    videos = "".join(f'<div class="video"><button data-src="https://www.instagram.com/reel/{c}/embed" aria-label="{t["play"]} {i+1}">{img(p, "")}<span>▶ {t["play"]}</span></button></div>' for i,(c,p) in enumerate(REELS))
    steps = "".join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a,b in t["steps"])
    quotes = "".join(f'<blockquote>{q}<cite>{t["src"]}</cite></blockquote>' for q in t["quotes"])
    hours = "".join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a,b in t["days"])
    faq = "".join(f'<details><summary>{a}</summary><p>{b}</p></details>' for a,b in t["faq"])
    opts = "".join(f'<option>{p}</option>' for p in t["parts"])
    li = lambda xs: "".join(f"<li>{x}</li>" for x in xs)
    m, red, sil = t["main"], t["red"], t["silver"]
    return f'''<!doctype html>
<html lang="{t["lang"]}" dir="{t["dir"]}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t["title"])}</title>
<meta name="description" content="{e(t["desc"])}">
<link rel="canonical" href="{SITE}{t["path"]}">
<link rel="alternate" hreflang="ar" href="{SITE}/"><link rel="alternate" hreflang="en" href="{SITE}/en/"><link rel="alternate" hreflang="x-default" href="{SITE}/">
<meta property="og:title" content="{e(t["title"])}"><meta property="og:description" content="{e(t["desc"])}"><meta property="og:image" content="{SITE}/assets/img/og.jpg"><meta property="og:type" content="website">
<meta name="theme-color" content="#0d0d0d">
<link rel="icon" href="{r}assets/img/icon.png"><link rel="apple-touch-icon" href="{r}assets/img/icon.png">
<link rel="stylesheet" href="{r}assets/css/style.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<header><div class="wrap">
<a class="brand" href="#top"><img src="{r}assets/img/logo-mark.png" alt="{e(t["name"])}"></a>
<nav class="nav">{nav}</nav>
<a class="head-wa btn-gold" href="{wa}">{t["bar"][0]}</a>
<a class="lang" href="{t["other"][0]}">{t["other"][1]}</a>
</div></header>
<main id="top">
<section class="hero"><div class="wrap">
<div><h1>{t["h1"]}</h1><p class="sub">{t["sub"]}</p>
<div class="actions"><a class="btn btn-gold" href="{wa}">{t["wa"]}</a><a class="btn btn-line" href="tel:{TEL}">{t["call"]}</a></div>
<p class="rating">{t["rating"]}</p></div>
<div class="board"><svg id="board" viewBox="0 0 600 430" aria-hidden="true"></svg>
<div class="ctl"><label for="pull">{t["pull"]}</label><input id="pull" type="range" min="0" max="100" value="0" dir="{t["dir"]}">
<output id="state" data-start="{e(t["d0"])}" data-done="{e(t["d1"])}">{t["d0"]}</output></div></div>
</div></section>
<section class="light" id="services"><div class="wrap"><h2>{t["sv_h"]}</h2><p class="lead">{t["sv_p"]}</p>
<div class="services"><article class="service main"><div><h3>{m[0]}</h3><p>{m[1]}</p></div><p>{m[2]}</p></article>{services}</div></div></section>
<section id="work"><div class="wrap"><h2>{t["work_h"]}</h2><p class="lead">{t["work_p"]}</p>
<div class="split" style="align-items:start">
<figure>{img("red-before-after", red[0])}<figcaption>{red[0]}. {red[1]}</figcaption></figure>
<div><div class="pair"><figure>{img("silver-before", sil[0]+" "+sil[1])}</figure><figure>{img("silver-after", sil[0]+" "+sil[2])}</figure></div><figcaption>{sil[0]}: {sil[1]} / {sil[2]}</figcaption></div>
</div>
<h2 style="margin-top:56px">{t["gal_h"]}</h2><div class="gallery">{"".join(fig(n,c) for n,c in t["gal"])}</div></div></section>
<section id="videos"><div class="wrap"><h2>{t["vid_h"]}</h2><div class="videos">{videos}</div>
<p style="margin-top:20px">{t["more"]} <a href="{IG}">Instagram</a> / <a href="{TT}">TikTok</a></p></div></section>
<section class="light"><div class="wrap"><h2>{t["when_h"]}</h2><div class="split" style="align-items:start;margin:24px 0 64px">
<div><h3>{t["yes_h"]}</h3><ul class="check">{li(t["yes"])}</ul></div><div><h3>{t["no_h"]}</h3><ul class="check">{li(t["no"])}</ul></div></div>
<h2>{t["steps_h"]}</h2><ol class="steps">{steps}</ol></div></section>
<section class="light" style="padding-top:0"><div class="wrap"><h2>{t["rev_h"]}</h2><div class="quotes" style="margin:24px 0">{quotes}</div><p><a href="{MAP_LINK}">{t["all_rev"]}</a></p></div></section>
<section id="quote-section"><div class="wrap split" style="align-items:start">
<div><h2>{t["form_h"]}</h2><p class="lead">{t["form_p"]}</p></div>
<form id="quote" data-hello="{e(t["hello"])}">
<label>{t["f_name"]}<input type="text" data-label="{e(t["f_name"])}" autocomplete="name"></label>
<label>{t["f_car"]}<input type="text" data-label="{e(t["f_car"])}"></label>
<label>{t["f_part"]}<select data-label="{e(t["f_part"])}">{opts}</select></label>
<label>{t["f_note"]}<textarea rows="3" data-label="{e(t["f_note"])}"></textarea></label>
<button class="btn btn-gold" type="submit">{t["send"]}</button></form></div></section>
<section class="light" id="visit"><div class="wrap split" style="align-items:start">
<div><h2>{t["visit_h"]}</h2><p>{t["addr"]}</p><table class="hours">{hours}</table>
<p><a href="tel:{TEL}" dir="ltr">{t["phone"]}</a></p>{img("shopfront", t["front"]).replace("<img ", '<img class="front" ')}<div class="actions"><a class="btn btn-gold" href="{MAP_LINK}">{t["dirs"]}</a></div></div>
<iframe class="map" src="{MAP_EMBED}" title="{e(t["name"])}" loading="lazy"></iframe></div></section>
<section><div class="wrap"><h2>{t["faq_h"]}</h2>{faq}</div></section>
</main>
<footer><div class="wrap"><img src="{r}assets/img/logo.png" alt="B9. Precision repair. Factory finish." loading="lazy">
<div><p>{t["name"]}</p><p>{t["tag"]}</p><p>{t["cr"]}: <span dir="ltr">{CR}</span></p></div><nav><a href="{IG}">Instagram</a><a href="{TT}">TikTok</a><a href="{wa}">WhatsApp</a></nav></div></footer>
<div class="bar"><a class="btn btn-gold" href="{wa}">{t["bar"][0]}</a><a class="btn btn-line" href="tel:{TEL}">{t["bar"][1]}</a></div>
<script src="{r}assets/js/main.js"></script>
</body></html>
'''

(ROOT/"index.html").write_text(page(AR), encoding="utf-8")
(ROOT/"en").mkdir(exist_ok=True)
(ROOT/"en/index.html").write_text(page(EN), encoding="utf-8")
(ROOT/"robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
(ROOT/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{SITE}{p}</loc></url>" for p in ("/","/en/")) + "</urlset>\n")
print("built")
