"""Lead magnet: free AI visibility analysis questionnaire (one question at a time).

Pages: /sl/ai-analiza/ and /ai-analysis/. The form posts JSON to the Mr. Picked
AI analysis service (Railway), which emails the analysis and notifies info@mrpicked.eu.
"""
from html import escape as _e

QUIZ_PATH = {'EN': 'ai-analysis/', 'SL': 'sl/ai-analiza/'}
QUIZ_API = 'https://mrpicked-analiza-production.up.railway.app/api/lead'
QUIZ_CAL = 'https://calendly.com/drolcluka77/geo-optimizacija-pregled-analize-15-min'


def e(s): return _e(str(s), quote=True)


INDUSTRIES = {
    'SL': [('gostinstvo', 'Restavracija, bar, kavarna'), ('nastanitve', 'Hotel, apartmaji, nastanitve'), ('avtoservis', 'Avtoservis'),
           ('avtovleka', 'Avtovleka, pomoč na cesti'), ('zobozdravnik', 'Zobozdravnik, zdravstvo'), ('obrtnik', 'Obrtnik, gradbeništvo'),
           ('turizem', 'Turistične aktivnosti'), ('zavarovanje', 'Zavarovanje, finance'), ('drugo', 'Drugo')],
    'EN': [('gostinstvo', 'Restaurant, bar, café'), ('nastanitve', 'Hotel, apartments, accommodation'), ('avtoservis', 'Car repair'),
           ('avtovleka', 'Towing, roadside assistance'), ('zobozdravnik', 'Dentist, healthcare'), ('obrtnik', 'Trades, construction'),
           ('turizem', 'Tours and activities'), ('zavarovanje', 'Insurance, finance'), ('drugo', 'Other')],
}

Q = {
 'SL': dict(
    title='Brezplačna AI analiza vidnosti + 15-min pregled strategije | Mr. Picked',
    desc='Odgovorite na 10 kratkih vprašanj in v 24 urah prejmite AI analizo: kolikokrat ChatGPT in drugi AI asistenti priporočijo vaše podjetje in koga priporočijo namesto vas.',
    kicker='Brezplačna AI analiza', h1='Ali vas AI priporoči, ko vas stranke iščejo?',
    lead='Ko stranka vpraša ChatGPT, Gemini ali Perplexity, koga poklicati, AI imenuje dva ali tri ponudnike. Odgovorite na 10 kratkih vprašanj in v 24 urah prejmete analizo: kolikokrat AI omeni vaše podjetje, koga priporoči namesto vas in 3 konkretne korake za izboljšanje.',
    gets=['Ocena vidnosti v 10 AI odgovorih', 'Konkurenti, ki jih AI priporoča namesto vas', '3 koraki, prilagojeni vašemu podjetju', 'Brezplačen 15-min pregled strategije'],
    time='Traja približno 1 minuto', of='od', back='← Nazaj', next='Naprej →', skip='Preskoči',
    steps=[
      ('industry', 'choice', 'S čim se ukvarjate?', None),
      ('business', 'text', 'Kako se imenuje vaše podjetje?', 'npr. Gostilna Pri Mojci'),
      ('city', 'text', 'V katerem kraju delujete?', 'npr. Kamnik'),
      ('website', 'text-opt', 'Imate spletno stran?', 'npr. primojci.si (neobvezno)'),
      ('found', 'choice', 'Kako vas nove stranke najpogosteje najdejo?', ['Google iskanje', 'Google zemljevidi', 'Priporočila znancev', 'Družbena omrežja', 'Booking, TripAdvisor ali podobno', 'Ne vem']),
      ('askedAi', 'choice', 'Ste že kdaj vprašali ChatGPT, koga priporoča v vaši panogi v vašem kraju?', ['Da, priporočil je nas', 'Da, ampak nas ni omenil', 'Ne, še nisem']),
      ('reviews', 'choice', 'Koliko ocen imate na Googlu?', ['Manj kot 20', '20–100', 'Več kot 100', 'Ne vem']),
      ('goal', 'choice', 'Kaj je vaš glavni cilj v naslednjih 6 mesecih?', ['Več klicev in povpraševanj', 'Več rezervacij ali obiska', 'Prehiteti konkurenco', 'Boljši ugled in ocene']),
      ('competitor', 'text-opt', 'Kdo je vaš glavni konkurent?', 'npr. Gostilna Repnik (neobvezno)'),
      ('contact', 'contact', 'Kam vam pošljemo analizo?', None),
    ],
    otherPh='Opišite dejavnost', name='Ime', namePh='npr. Mojca', email='E-pošta', emailPh='vi@podjetje.si',
    consent='Strinjam se s pogoji varstva podatkov (GDPR) in želim prejemati nadaljnja sporočila o analizi (največ 2 e-maila).',
    privacy='Podatke uporabimo za pripravo in pošiljanje analize.', privacyLink='Politika zasebnosti', privacyHref='sl/zasebnost/',
    send='Pošlji mi AI analizo', sending='Pošiljam …',
    errEmail='Vpišite veljaven e-naslov.', errReq='To polje je obvezno.', err='Pošiljanje ni uspelo. Poskusite znova ali pišite na info@mrpicked.eu.', errRate='Danes ste že poslali zahtevo. Analiza je na poti.',
    tyH='Analiza je v pripravi', tyP='V 24 urah jo prejmete na e-pošto (preverite tudi mapo z neželeno pošto).',
    tyCal='Ne želite čakati? Rezervirajte brezplačen 15-min pregled strategije in rezultate pogledamo skupaj.', tyBtn='Rezervirajte 15-min pregled →',
    home='Nazaj na Mr. Picked',
 ),
 'EN': dict(
    title='Free AI visibility analysis + 15-min strategy review | Mr. Picked',
    desc='Answer 10 short questions and within 24 hours receive an AI analysis: how often ChatGPT and other AI assistants recommend your business and who they recommend instead.',
    kicker='Free AI analysis', h1='Does AI recommend you when customers search?',
    lead='When a customer asks ChatGPT, Gemini or Perplexity who to call, AI names two or three businesses. Answer 10 short questions and within 24 hours you receive an analysis: how often AI mentions your business, who it recommends instead and 3 concrete steps to improve.',
    gets=['Visibility score across 10 AI answers', 'Competitors AI recommends instead of you', '3 steps tailored to your business', 'Free 15-min strategy review'],
    time='Takes about 1 minute', of='of', back='← Back', next='Next →', skip='Skip',
    steps=[
      ('industry', 'choice', 'What does your business do?', None),
      ('business', 'text', 'What is your business called?', 'e.g. Riverside Bistro'),
      ('city', 'text', 'Which town or city do you work in?', 'e.g. Ljubljana'),
      ('website', 'text-opt', 'Do you have a website?', 'e.g. riversidebistro.com (optional)'),
      ('found', 'choice', 'How do new customers usually find you?', ['Google search', 'Google Maps', 'Word of mouth', 'Social media', 'Booking, TripAdvisor or similar', "I don't know"]),
      ('askedAi', 'choice', 'Have you ever asked ChatGPT who it recommends in your industry and town?', ['Yes, it recommended us', "Yes, but it didn't mention us", 'No, not yet']),
      ('reviews', 'choice', 'How many Google reviews do you have?', ['Fewer than 20', '20–100', 'More than 100', "I don't know"]),
      ('goal', 'choice', 'What is your main goal for the next 6 months?', ['More calls and enquiries', 'More bookings or visits', 'Overtake competitors', 'Better reputation and reviews']),
      ('competitor', 'text-opt', 'Who is your main competitor?', 'e.g. Old Town Grill (optional)'),
      ('contact', 'contact', 'Where should we send your analysis?', None),
    ],
    otherPh='Describe your business', name='Name', namePh='e.g. Anna', email='Email', emailPh='you@business.com',
    consent='I agree to the data protection terms (GDPR) and want to receive follow-up messages about my analysis (max. 2 emails).',
    privacy='We use your details to prepare and send the analysis.', privacyLink='Privacy policy', privacyHref='privacy/',
    send='Send me my AI analysis', sending='Sending …',
    errEmail='Please enter a valid email.', errReq='This field is required.', err='Sending failed. Please try again or email info@mrpicked.eu.', errRate='You have already sent a request today. Your analysis is on its way.',
    tyH='Your analysis is being prepared', tyP='You will receive it by email within 24 hours (please check your spam folder too).',
    tyCal="Don't want to wait? Book a free 15-min strategy review and we'll go through the results together.", tyBtn='Book a 15-min review →',
    home='Back to Mr. Picked',
 ),
}

CSS = """
.qz-hero{padding:56px 24px 40px}
.qz-hero .wrap{display:grid;gap:40px;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr));align-items:start}
.qz-h1{font-size:clamp(34px,4.6vw,56px);line-height:1.04;color:var(--light)}
.qz-lead{font-size:18px;color:var(--t2);margin-top:18px}
.qz-gets{list-style:none;padding:0;margin:22px 0 0;display:flex;flex-direction:column;gap:10px;color:var(--light)}
.qz-gets li{display:flex;gap:10px;align-items:flex-start}
.qz-card{background:#fff;color:var(--navy);border-radius:24px;padding:clamp(22px,4vw,36px);box-shadow:0 24px 60px rgba(0,0,0,.25)}
.qz-top{display:flex;justify-content:space-between;align-items:center;font-size:14px;color:var(--ink2);margin-bottom:10px}
.qz-bar{height:6px;background:var(--bl);border-radius:999px;overflow:hidden;margin-bottom:24px}
.qz-bar i{display:block;height:100%;width:10%;background:var(--accent);border-radius:999px;transition:width .3s ease}
.qz-step{border:0;margin:0;padding:0;display:flex;flex-direction:column;gap:14px}
.qz-step legend{font-family:var(--display);font-size:24px;font-weight:600;line-height:1.2;margin-bottom:14px;padding:0}
.js .qz-step{display:none}.js .qz-step.on{display:flex;animation:qzin .3s ease both}
@keyframes qzin{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
.qz-opts{display:grid;gap:10px;grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr))}
.qz-opt{text-align:left;padding:14px 16px;border:1.5px solid var(--bl);border-radius:14px;background:var(--light);cursor:pointer;font-weight:500;color:var(--navy);transition:border-color .15s,background .15s}
.qz-opt:hover{border-color:var(--blue)}.qz-opt[aria-pressed=true]{border-color:var(--navy);background:#EAF7D8}
.qz-in{font:inherit;width:100%;padding:14px 16px;border:1.5px solid var(--bl);border-radius:14px;background:var(--light);color:var(--navy)}
.qz-in:focus{outline:none;border-color:var(--blue)}
.qz-lbl{display:flex;flex-direction:column;gap:6px;font-size:14px;font-weight:600}
.qz-nav{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-top:22px}
.qz-back{background:none;border:0;color:var(--ink2);cursor:pointer;padding:8px 0}
.qz-back[hidden]{visibility:hidden;display:inline}
#qz-next[hidden]{display:none}
.qz-err{color:#B42318;font-size:14px;min-height:20px}
.qz-cons{display:flex;gap:10px;align-items:flex-start;font-size:14px;color:var(--ink3);cursor:pointer}
.qz-cons input{width:20px;height:20px;flex:none;margin-top:1px;accent-color:#0E1A2B}
.qz-priv{font-size:13px;color:var(--ink2)}
.qz-hp{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}
.qz-ty{display:none;flex-direction:column;gap:14px}.qz-ty.on{display:flex}
.qz-ty h2{font-size:28px}
"""

JS = """<script>
(function(){
  var root=document.documentElement;root.classList.add('js');
  var f=document.getElementById('qz'),steps=[].slice.call(f.querySelectorAll('.qz-step')),i=0,data={},first=true;
  var bar=document.getElementById('qz-bar'),cnt=document.getElementById('qz-cnt'),back=document.getElementById('qz-back'),next=document.getElementById('qz-next'),err=document.getElementById('qz-err');
  var M=JSON.parse(document.getElementById('qz-msg').textContent);
  function show(k){steps.forEach(function(s,j){s.classList.toggle('on',j===k)});i=k;bar.style.width=((k+1)/steps.length*100)+'%';cnt.textContent=(k+1);
    back.hidden=k===0;var t=steps[k].getAttribute('data-type');next.hidden=(t==='choice');next.textContent=t==='contact'?M.send:M.next;err.textContent='';
    var inp=steps[k].querySelector('input:not([type=checkbox]):not([hidden]),textarea');if(inp&&t!=='choice'&&!first){setTimeout(function(){inp.focus({preventScroll:true})},50)}
    if(!first){var top=f.getBoundingClientRect().top;if(top<0||top>window.innerHeight*0.6){try{window.scrollTo({top:top+window.scrollY-90,behavior:'smooth'})}catch(e){}}}first=false}
  function valid(){var s=steps[i],t=s.getAttribute('data-type'),k=s.getAttribute('data-key');
    if(t==='text'){var v=s.querySelector('input').value.trim();if(v.length<2){err.textContent=M.errReq;return false}data[k]=v}
    if(t==='text-opt'){data[k]=s.querySelector('input').value.trim()}
    if(t==='choice'){if(!data[k]){err.textContent=M.errReq;return false}}
    return true}
  steps.forEach(function(s){var k=s.getAttribute('data-key');
    s.querySelectorAll('.qz-opt').forEach(function(b){b.addEventListener('click',function(){
      s.querySelectorAll('.qz-opt').forEach(function(x){x.setAttribute('aria-pressed','false')});b.setAttribute('aria-pressed','true');data[k]=b.getAttribute('data-v');
      var other=s.querySelector('.qz-other');
      if(other){if(data[k]==='drugo'){other.hidden=false;next.hidden=false;other.querySelector('input').focus();return}else{other.hidden=true}}
      setTimeout(function(){show(i+1)},180)})});
    s.querySelectorAll('input').forEach(function(inp){inp.addEventListener('keydown',function(ev){if(ev.key==='Enter'){ev.preventDefault();next.click()}})})});
  back.addEventListener('click',function(){if(i>0)show(i-1)});
  next.addEventListener('click',function(){
    var s=steps[i];if(s.getAttribute('data-key')==='industry'){var o=s.querySelector('.qz-other input');if(data.industry==='drugo'&&o.value.trim().length<2){err.textContent=M.errReq;return}data.industryOther=o.value.trim();show(i+1);return}
    if(s.getAttribute('data-type')!=='contact'){if(valid())show(i+1);return}
    var em=f.querySelector('[name=email]').value.trim();if(!/^[^\\s@]+@[^\\s@]+\\.[a-z]{2,}$/i.test(em)){err.textContent=M.errEmail;return}
    if(f.querySelector('[name=hp]').value)return;
    var p={lang:M.lang,industry:data.industry,industryOther:data.industryOther||'',business:data.business,city:data.city,website:data.website||'',found:data.found,askedAi:data.askedAi,reviews:data.reviews,goal:data.goal,competitor:data.competitor||'',
      name:f.querySelector('[name=name]').value.trim(),email:em,consent:f.querySelector('[name=consent]').checked,page:location.href};
    next.disabled=true;next.textContent=M.sending;err.textContent='';
    fetch(M.api,{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(p)}).then(function(r){
      if(r.status===429){err.textContent=M.errRate;return}
      if(!r.ok)throw new Error(r.status);
      f.style.display='none';document.getElementById('qz-ty').classList.add('on');bar.style.width='100%';
      window.dataLayer=window.dataLayer||[];window.dataLayer.push({event:'generate_lead',form_id:'ai-analiza',language:M.lang});
    }).catch(function(){err.textContent=M.err}).finally(function(){next.disabled=false;next.textContent=M.send})});
  show(0);
})();
</script>"""


def quiz_page(L, META, SITE, CK, rel, main_path):
    q = Q[L]; path = QUIZ_PATH[L]; A = '../' * path.count('/'); url = SITE + path; m = META[L]
    alt = '\n'.join(f'<link rel="alternate" hreflang="{META[x]["hl"]}" href="{SITE + QUIZ_PATH[x]}">' for x in ('EN', 'SL'))
    alt += f'\n<link rel="alternate" hreflang="x-default" href="{SITE + QUIZ_PATH["EN"]}">'
    langs = ''.join(f'<a href="{rel(path, QUIZ_PATH[x])}" hreflang="{META[x]["hl"]}" lang="{META[x]["hl"]}" data-lang="{x.lower()}"'
                    + (' aria-current="page"' if x == L else '') + f'>{x}</a>' for x in ('EN', 'SL'))
    home = rel(path, main_path(L)); n = len(q['steps'])
    fs = ''
    for k, (key, typ, label, extra) in enumerate(q['steps']):
        inner = ''
        if key == 'industry':
            inner = '<div class="qz-opts">' + ''.join(f'<button type="button" class="qz-opt" data-v="{v}" aria-pressed="false">{e(t)}</button>' for v, t in INDUSTRIES[L]) + '</div>'
            inner += f'<div class="qz-other" hidden><input class="qz-in" type="text" maxlength="80" placeholder="{e(q["otherPh"])}" aria-label="{e(q["otherPh"])}"></div>'
            typ_attr = 'choice'
        elif typ == 'choice':
            inner = '<div class="qz-opts">' + ''.join(f'<button type="button" class="qz-opt" data-v="{e(o)}" aria-pressed="false">{e(o)}</button>' for o in extra) + '</div>'
            typ_attr = 'choice'
        elif typ in ('text', 'text-opt'):
            inner = f'<input class="qz-in" type="text" maxlength="{200 if key == "website" else 120}" placeholder="{e(extra)}" aria-label="{e(label)}"' + (' autocomplete="organization"' if key == 'business' else '') + '>'
            typ_attr = typ
        else:
            inner = (f'<label class="qz-lbl">{e(q["email"])} *<input class="qz-in" type="email" name="email" maxlength="120" autocomplete="email" placeholder="{e(q["emailPh"])}"></label>'
                     f'<label class="qz-lbl">{e(q["name"])}<input class="qz-in" type="text" name="name" maxlength="80" autocomplete="given-name" placeholder="{e(q["namePh"])}"></label>'
                     f'<label class="qz-cons"><input type="checkbox" name="consent" value="yes"><span>{e(q["consent"])}</span></label>'
                     f'<p class="qz-priv">{e(q["privacy"])} <a href="{A}{q["privacyHref"]}">{e(q["privacyLink"])}</a>.</p>'
                     '<div class="qz-hp" aria-hidden="true"><input type="text" name="hp" tabindex="-1" autocomplete="off"></div>')
            typ_attr = 'contact'
        fs += f'<fieldset class="qz-step" data-key="{key}" data-type="{typ_attr}"><legend>{e(label)}</legend>{inner}</fieldset>\n'
    import json
    msg = json.dumps(dict(lang=L.lower(), api=QUIZ_API, next=q['next'], send=q['send'], sending=q['sending'], errEmail=q['errEmail'],
                          errReq=q['errReq'], err=q['err'], errRate=q['errRate']), ensure_ascii=False).replace('<', '\\u003c')
    gets = ''.join(f'<li>{CK("#B8F36E", 18, 3)}<span>{e(g)}</span></li>' for g in q['gets'])
    ld = json.dumps({"@context": "https://schema.org", "@type": "WebPage", "name": q['title'], "url": url, "inLanguage": m['hl'], "description": q['desc'],
                     "publisher": {"@type": "Organization", "name": "Mr. Picked", "url": SITE}}, ensure_ascii=False).replace('<', '\\u003c')
    return f"""<!doctype html>
<html lang="{m['html']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="msvalidate.01" content="044B3A1B00AFAA5186B6A53343719B15">
<meta name="google-site-verification" content="g1xRJBaGSPUA02_ZX7WzLAtEKAnYRa_14Q3AsvLOSTY">
<title>{e(q['title'])}</title>
<meta name="description" content="{e(q['desc'])}">
<link rel="canonical" href="{url}">
{alt}
<meta property="og:type" content="website">
<meta property="og:title" content="{e(q['h1'])}">
<meta property="og:description" content="{e(q['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}og-image.png">
<meta name="theme-color" content="#0E1A2B">
<link rel="icon" href="{A}favicon.ico" sizes="any">
<link rel="icon" href="{A}favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{A}apple-touch-icon.png">
<link rel="manifest" href="{A}site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{A}assets/style.css">
<style>{CSS}</style>
<script type="application/ld+json">{ld}</script>
</head>
<body>
<div class="dark">
<header>
<div class="wrap">
<nav class="nav" aria-label="Main">
<a class="logo" href="{home}"><span class="logo-mark">{CK('#0E1A2B', 16, 3)}</span><span class="logo-word">Mr. Picked</span></a>
<div class="langs" role="navigation" aria-label="Language">{langs}</div>
</nav>
</div>
</header>
<section class="qz-hero">
<div class="wrap">
<div>
<p class="kicker on-dark">{e(q['kicker'])}</p>
<h1 class="qz-h1" style="margin-top:14px">{e(q['h1'])}</h1>
<p class="qz-lead">{e(q['lead'])}</p>
<ul class="qz-gets">{gets}</ul>
</div>
<div class="qz-card">
<div class="qz-top"><span><b id="qz-cnt">1</b> {e(q['of'])} {n}</span><span>{e(q['time'])}</span></div>
<div class="qz-bar" aria-hidden="true"><i id="qz-bar"></i></div>
<form id="qz" novalidate onsubmit="return false">
{fs}<p class="qz-err" id="qz-err" role="alert"></p>
<div class="qz-nav"><button type="button" class="qz-back" id="qz-back">{e(q['back'])}</button><button type="button" class="btn btn-accent" id="qz-next">{e(q['next'])}</button></div>
</form>
<div class="qz-ty" id="qz-ty" role="status">
<h2>{e(q['tyH'])}</h2>
<p class="lead">{e(q['tyP'])}</p>
<p>{e(q['tyCal'])}</p>
<a class="btn btn-accent" href="{QUIZ_CAL}" target="_blank" rel="noopener">{e(q['tyBtn'])}</a>
</div>
</div>
</div>
</section>
</div>
<footer>
<div class="wrap foot">
<div><b>Mr. Picked</b> · <a href="{home}">{e(q['home'])}</a></div>
<div class="co"><span style="font-weight:600;color:var(--navy)">Aurelia Group d.o.o.</span>
<span>Zaloška cesta 161, 1000 Ljubljana, Slovenia</span>
<span><a href="tel:+38640290963">+386 40 290 963</a> · <a href="mailto:info@mrpicked.eu">info@mrpicked.eu</a></span></div>
</div>
</footer>
<script type="application/json" id="qz-msg">{msg}</script>
{JS}
</body>
</html>
"""
