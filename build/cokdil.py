# Çok dilli sayfalar (/en/, /ru/, /de/). build.py'nin globalleriyle çalışır:
#   runpy.run_path('cokdil.py', init_globals=globals())
# Her dil için build/dil/<kod>_ui.py, <kod>_ted.py, <kod>_sss.py dosyaları gerekir.
import os, json, runpy

def _yukle(kod):
    d = os.path.join(B, 'dil')
    ui = runpy.run_path(os.path.join(d, f'{kod}_ui.py'))['UI']
    td = runpy.run_path(os.path.join(d, f'{kod}_ted.py'))
    ss = runpy.run_path(os.path.join(d, f'{kod}_sss.py'))['SSS']
    return ui, td['TED'], td['GRUP'], ss

def _abs(kod, yol=''):
    return f'{SITE}/{kod}/{yol}'

def _head(L, title, desc, yol, tr_yol, ld=()):
    k = L['kod']
    canon = _abs(k, '' if yol == 'index.html' else yol)
    alt = dil_alternatifleri(tr_yol)
    alts = ''.join(f'<link rel="alternate" hreflang="{a}" href="{u}">\n' for a, u in alt)
    ldh = ''.join(f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>\n' for j in ld)
    return f'''<!DOCTYPE html>
<html lang="{L['html_lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<base href="/">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canon}">
{alts}<meta property="og:type" content="website">
<meta property="og:locale" content="{L['locale']}">
<meta property="og:site_name" content="{AD}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}/img/hero.jpg">
<meta name="theme-color" content="#0a1020">
<link rel="icon" type="image/png" href="img/favicon.png">
<link rel="preload" href="/img/fonts/dm-sans-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/img/fonts/marcellus-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="site.css?v={VER_CSS}">
{ldh}</head>
<body>
<a class="skip" href="{k}/{yol if yol != 'index.html' else ''}#icerik">{e(L['skip'])}</a>
'''

def _nav(L, TD, yol, tr_yol, aktif=''):
    k = L['kod']
    cur = lambda x: ' aria-current="page"' if aktif == x else ''
    return f'''<header class="hdr">
 <div class="wrap">
  <a class="logo" href="{k}/"><img src="img/logo-beyaz.png" alt="{AD}, Medical Aesthetics" width="420" height="134"></a>
  <nav class="menu" id="menu" aria-label="{e(L['menu'])}">
   <a href="{k}/#hakkimda">{e(L['nav_hakkimda'])}</a>
   <a href="{k}/treatments.html"{cur('uyg')}>{e(L['nav_uyg'])}</a>
   <a href="{k}/cv.html"{cur('cv')}>{e(L['nav_ozgecmis'])}</a>
   <a href="{k}/#iletisim">{e(L['nav_iletisim'])}</a>
  </nav>
  {dil_secici(k, tr_yol)}
  <button class="mbtn" id="mbtn" aria-expanded="false" aria-controls="menu" data-ac="{e(L['menu'])}" data-kapat="{e(L['kapat'])}">{e(L['menu'])}</button>
 </div>
</header>
'''

def _foot(L):
    k = L['kod']
    li = ''.join(f'<li><a href="{k}/{s}.html">{e(_TD[s]["ad"])}</a></li>' for s in ['botoks', 'dolgu', 'sivi-yuz-germe', 'genclik-asisi', 'somon-dna', 'mezoterapi'])
    cerez = L['cerez_p'].replace('{gz}', f'{k}/privacy.html')
    return f'''<footer class="foot">
 <div class="wrap">
  <div>
   <img class="flogo" src="img/logo-beyaz.png" alt="{AD}, Medical Aesthetics" width="420" height="134" loading="lazy">
   <p>{e(L['f_not'])}</p>
  </div>
  <div><h3>{e(L['nav_uyg'])}</h3><ul>{li}<li><a href="{k}/treatments.html">{e(L['tum_uyg'])}</a></li></ul></div>
  <div><h3>{e(L['f_bilgi'])}</h3><ul><li><a href="{k}/#hakkimda">{e(L['nav_hakkimda'])}</a></li><li><a href="{k}/cv.html">{e(L['nav_ozgecmis'])}</a></li><li><a href="{k}/privacy.html">{e(L['f_gizlilik'])}</a></li><li><a href="/" hreflang="tr" lang="tr">{e(L['f_tr'])}</a></li></ul></div>
  <div><h3>{e(L['nav_iletisim'])}</h3><ul><li><a href="https://maps.google.com/?cid=4412768080414819847" target="_blank" rel="noopener">Seyranbağları, Bağlar Cd. No:77/A, 06690 Çankaya/Ankara</a></li><li><a data-wa href="#" target="_blank" rel="noopener">WhatsApp</a>: {e(L['tel'])}</li><li><a data-ig href="https://www.instagram.com/uzmdrmehmetsah/" target="_blank" rel="noopener">Instagram</a></li><li><a data-yt href="https://www.youtube.com/@sahdalaman" target="_blank" rel="noopener">YouTube</a></li></ul></div>
 </div>
 <div class="copy">© <span data-yil>{BUGUN.year}</span> {AD}. {e(L['f_haklar'])}<span class="cerez-wrap">, <button type="button" data-cerez>{e(L['f_cerez'])}</button></span></div>
 {editor_satiri(*{'en': ('Last updated', 'Site editor', 'Phone'), 'de': ('Zuletzt aktualisiert', 'Verantwortlich für die Website', 'Telefon'), 'ru': ('Последнее обновление', 'Редактор сайта', 'Телефон')}[L['kod'].strip('/')])}
</footer>
<a class="wafloat" data-wa href="#" target="_blank" rel="noopener" aria-label="WhatsApp">{WA}</a>
<div class="cookie" id="cookie" role="dialog" aria-live="polite" hidden>
 <p>{cerez}</p>
 <div class="row"><button class="btn" type="button" data-cerez-karar="kabul">{e(L['cerez_kabul'])}</button><button class="btn line" type="button" data-cerez-karar="red">{e(L['cerez_red'])}</button></div>
</div>
<script src="site.js?v={VER_JS}" defer></script>
</body>
</html>
'''

def _yaz(kod, ad, s):
    os.makedirs(os.path.join(O, kod), exist_ok=True)
    write(f'{kod}/{ad}', s)
    EK_URLS.append(_abs(kod, '' if ad == 'index.html' else ad))

def _kart(L, s):
    k = L['kod']; t = _TD[s]
    return (f'<article class="card kart"><img src="img/kart/{s}.jpg" alt="" loading="lazy" width="480" height="360">'
            f'<div class="kb"><h4><a href="{k}/{s}.html">{e(t["ad"])}</a></h4><p>{e(t["kisa"])}</p>'
            f'<span class="more">{e(L["ayrinti"])} <span aria-hidden="true">→</span></span></div></article>')

def _ul(items, cls='list'):
    return f'<ul class="{cls}">' + ''.join(f'<li>{e(x)}</li>' for x in items) + '</ul>'

def _kaynak_ad(a, kod):
    return a.replace(' ve ark.', ' et al.') if kod != 'tr' else a

def _ana(L):
    k = L['kod']; n = len(T)
    hero_li = ''.join(f'<li>{e(x.replace("{n}", str(n)))}</li>' for x in L['hero_li'])
    hk = ''.join(f'<p>{e(p)}</p>' for p in L['hk_p'])
    belge = ''
    for (y, c, kur), key in zip(L['belgeler'], ['diploma', 'uzmanlik', 'sertifika']):
        belge += (f'<li><button type="button" class="yt-frame" data-belge="img/belge/{key}-3.jpg" data-belge-ad="{y} · {e(c)}" aria-label="{e(c)} – {e(L["belge_buyut"])}">'
                  f'<img src="img/belge/{key}-3k.jpg" srcset="img/belge/{key}-3k.jpg 1000w, img/belge/{key}-3.jpg 2000w" sizes="(max-width:760px) 92vw, 30vw" width="1000" height="707" loading="lazy" alt="{e(c)}, {e(kur)}"></button>'
                  f'<p class="yt-cap"><span>{y}</span>{e(c)}<small>{e(kur)}</small></p></li>')
    kartlar = ''.join(_kart(L, s) for s in ONE_CIKAN)
    ld = [{"@context": "https://schema.org", "@type": "WebPage", "url": _abs(k), "inLanguage": L['html_lang'], "name": L['ana_title'],
           "about": {"@id": SITE + '/#hekim'}, "author": YAZAR}]
    s = _head(L, L['ana_title'], L['ana_desc'], 'index.html', 'index.html', ld)
    s += _nav(L, _TD, 'index.html', 'index.html')
    s += f'''<main id="icerik">
<section class="hero" aria-labelledby="h1">
 <picture><source media="(max-width:760px)" srcset="img/hero-mobil.jpg"><img src="img/hero.jpg" alt="{AD}" width="1672" height="941" fetchpriority="high"></picture>
 <div class="wrap"><div class="txt">
  <p class="who"><span>{AD}<span class="who-u">{e(L['unvan'])}</span></span></p>
  <h1 id="h1">{e(L['hero_h1'])}</h1>
  <p>{e(L['hero_p1'])}</p>
  <p>{e(L['hero_p2'])}</p>
  <div class="acts"><a class="btn gold" href="{k}/treatments.html">{e(L['hero_btn1'])}</a><a class="btn ghost" href="{k}/#hakkimda">{e(L['hero_btn2'])}</a></div>
  <ul>{hero_li}</ul>
 </div></div>
</section>
<section class="about band" id="hakkimda" aria-labelledby="h-about">
 <div class="wrap grid">
  <div class="portrait"><img src="img/doktor.jpg" alt="{AD}" width="900" height="1125" loading="lazy"></div>
  <div>
   <p class="kicker">{e(L['hk_kicker'])}</p>
   <h2 id="h-about">{AD}</h2>
   <p class="role">{e(L['hk_rol'])}</p>
   {hk}
   <blockquote>{e(L['alinti'])}</blockquote>
   <p class="cv-link"><a class="btn line" href="{k}/cv.html">{e(L['cv_btn'])}</a></p>
  </div>
 </div>
</section>
<section class="yetkin" id="yetkinlikler" aria-labelledby="h-yetkin">
 <div class="wrap">
  <p class="yt-k"><span aria-hidden="true"></span>{e(L['yt_k'])}<span aria-hidden="true"></span></p>
  <h2 id="h-yetkin">{e(L['yt_h2'])}</h2>
  <div class="yt-div" aria-hidden="true"><span></span><i></i><span></span></div>
  <ul class="yt-list">{belge}</ul>
  <div class="yt-dots" aria-hidden="true"><span class="on"></span><span></span><span></span></div>
  <p class="yt-ipucu">{e(L['kaydir'])}</p>
 </div>
 <dialog class="belgemodal" id="belgemodal" aria-label="{e(L['yt_h2'])}">
  <button type="button" class="bm-x" aria-label="{e(L['kapat'])}">×</button>
  <img alt="" src="">
  <p class="bm-cap"></p>
 </dialog>
</section>
<section class="band ivory" id="uygulamalar" aria-labelledby="h-apps">
 <div class="wrap">
  <h2 class="sec-title" id="h-apps">{e(L['uyg_h2'])}</h2>
  <p class="sec-lead">{e(L['uyg_lead'])}</p>
  <div class="cards">{kartlar}</div>
  <p class="tum-uyg"><a class="btn" href="{k}/treatments.html">{e(L['tum_uyg_n'].replace('{n}', str(n)))} <span aria-hidden="true">→</span></a></p>
 </div>
</section>
<section class="band ivory contact" id="iletisim" aria-labelledby="h-contact">
 <div class="wrap grid">
  <div>
   <h2 class="sec-title" id="h-contact">{e(L['il_h2'])}</h2>
   <p class="sec-lead">{e(L['il_p'])}</p>
   <div class="wabox">
    <h3>{e(L['wa_h'])}</h3>
    <p>{e(L['wa_p'])}</p>
    <a class="wabtn" data-wa href="#" target="_blank" rel="noopener">{WA}{e(L['wa_btn'])}</a>
    <p class="urgent"><b>{e(L['acil_b'])}</b> {e(L['acil_p'])}</p>
   </div>
  </div>
  <div class="form dil-iletisim">
   <h3>{e(L['tel_h'])}</h3>
   <p class="dil-tel"><a href="tel:+905382070532">{e(L['tel'])}</a></p>
   <p>{e(L['konum'])}</p>
   <p class="f-uyari">{e(L['tr_not'])} <a href="/" hreflang="tr" lang="tr">{e(L['tr_not_link'])}</a></p>
  </div>
 </div>
</section>
<section class="dijital" aria-labelledby="h-dij">
 <div class="wrap"><div class="dj-box">
  <p class="dj-k">{e(L['dj_k'])}</p>
  <h2 id="h-dij">{e(L['dj_h2'])}</h2>
  <p class="dj-alt">{e(L['dj_p'])}</p>
  <ul class="dj-list">
   <li><a data-ig href="https://www.instagram.com/uzmdrmehmetsah/" target="_blank" rel="noopener"><span class="dj-c">{IG}</span><span class="dj-l">Instagram</span></a></li>
   <li><a href="https://maps.google.com/?cid=4412768080414819847" target="_blank" rel="noopener"><span class="dj-c"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg></span><span class="dj-l">Google</span></a></li>
   <li><a data-yt href="https://www.youtube.com/@sahdalaman" target="_blank" rel="noopener"><span class="dj-c"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><rect x="2.5" y="5.5" width="19" height="13" rx="3.5"/><path d="M10 9.2v5.6l4.8-2.8z" fill="currentColor" stroke="none"/></svg></span><span class="dj-l">YouTube</span></a></li>
  </ul>
 </div></div>
</section>
</main>
'''
    s += _foot(L)
    _yaz(k, 'index.html', s)

def _uygulamalar(L):
    k = L['kod']; n = len(T)
    h = ''
    for g in GR:
        ts = [t for t in T if t['grup'] == g]
        h += (f'<div class="grp" id="{tslug(g)}"><h3>{e(_GRUP[g])}<small>{e(L["adet"].replace("{n}", str(len(ts))))}</small></h3><div class="cards">'
              + ''.join(_kart(L, t['slug']) for t in ts) + '</div></div>')
    s = _head(L, L['uygs_title'], L['uygs_desc'].replace('{n}', str(n)), 'treatments.html', 'uygulamalar.html')
    s += _nav(L, _TD, 'treatments.html', 'uygulamalar.html', 'uyg')
    s += f'''<main id="icerik">
<section class="phero"><div class="wrap"><ol class="crumbs"><li><a href="{k}/">{e(L['bc_ana'])}</a></li><li aria-current="page">{e(L['bc_uyg'])}</li></ol><h1>{e(L['uygs_h1'])}</h1><p class="lead">{e(L['uygs_lead'].replace('{n}', str(n)).replace('{g}', str(len(GR))))}</p></div></section>
<section class="band ivory uyg-tum"><div class="wrap">{h}</div></section>
</main>
'''
    s += _foot(L)
    _yaz(k, 'treatments.html', s)

def _tedavi(L, t):
    k = L['kod']; slug = t['slug']; x = _TD[slug]; ad = x['ad']
    url = _abs(k, f'{slug}.html')
    sss = _SSS.get(slug, [])
    ks = KAYNAK_UYG.get(slug, [])
    benzer = ''.join(f'<li><a href="{k}/{y["slug"]}.html">{e(_TD[y["slug"]]["ad"])}</a></li>' for y in T if y['grup'] == t['grup'] and y['slug'] != slug)
    ld = [{"@context": "https://schema.org", "@type": "MedicalWebPage", "name": x['baslik'], "description": x['aciklama'], "url": url, "inLanguage": L['html_lang'],
           "lastReviewed": UYG_GUNCELLEME, "about": {"@type": "MedicalProcedure", "name": ad}, "author": YAZAR, "reviewedBy": YAZAR,
           **({"citation": [u for _, u in ks]} if ks else {})},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": L['bc_ana'], "item": _abs(k)},
              {"@type": "ListItem", "position": 2, "name": L['bc_uyg'], "item": _abs(k, 'treatments.html')},
              {"@type": "ListItem", "position": 3, "name": ad, "item": url}]}]
    if sss:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": L['html_lang'], "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in sss]})
    adk = ad
    faq = qitems(sss)
    kay = ''
    if ks:
        kay = (f'<section class="kaynak" id="kaynaklar" aria-labelledby="h-kay"><h2 id="h-kay">{e(L["h_kaynak"])}</h2><p>{e(L["kaynak_p"])}</p><ol>'
               + ''.join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(_kaynak_ad(a, k))}</a></li>' for a, u in ks) + '</ol></section>')
    tarih = UYG_GUNCELLEME
    s = _head(L, x['baslik'], x['aciklama'], f'{slug}.html', f'{slug}.html', ld)
    s += _nav(L, _TD, f'{slug}.html', f'{slug}.html', 'uyg')
    s += f'''<main id="icerik">
<section class="phero">
 <div class="wrap">
  <ol class="crumbs"><li><a href="{k}/">{e(L['bc_ana'])}</a></li><li><a href="{k}/treatments.html">{e(L['bc_uyg'])}</a></li><li aria-current="page">{e(ad)}</li></ol>
  <h1>{e(L['t_h1'].replace('{ad}', adk))}</h1>
  <p class="lead">{e(x['ozet'])} {e(L['t_lead'].replace('{ad}', adk))}</p>
  <dl class="facts"><div><dt>{e(L['f_etki'])}</dt><dd>{e(x['etki'])}</dd></div><div><dt>{e(L['f_sure'])}</dt><dd>{e(x['sure'])}</dd></div><div><dt>{e(L['f_yapamaz'])}</dt><dd>{e(x['yapamaz'])}</dd></div></dl>
  <p class="meta">{e(L['yazan'])} <a href="{k}/cv.html">{AD}</a>. {e(L['son_gg'])}: {tarih}.</p>
 </div>
</section>
<div class="wrap page">
 <article class="art">
  <h2 id="nedir">{e(L['h_nedir'].replace('{ad}', adk))}</h2>
  <p>{e(x['nedir'])}</p>
  <h2 id="nasil">{e(L['h_nasil'])}</h2>
  <p>{e(x['nasil'])}</p>
  <h2 id="kimler">{e(L['h_kimler'])}</h2>
  {_ul(x['kimler'])}
  <h2 id="uygun-degil">{e(L['h_degil'])}</h2>
  {_ul(x['uygun_degil'])}
  <h2 id="arti-eksi">{e(L['h_arti'])}</h2>
  <div class="pc"><div class="plus"><h3>{e(L['arti'])}</h3>{_ul(x['artilar'], '')}</div><div class="minus"><h3>{e(L['eksi'])}</h3>{_ul(x['eksiler'], '')}</div></div>
  <h2 id="yan-etkiler">{e(L['h_yan'])}</h2>
  {_ul(x['yan_etkiler'])}
  <div class="warnbox"><p>{L['acil_kutu']}</p></div>
  <h2 id="sonrasi">{e(L['h_sonra'])}</h2>
  {_ul(x['sonrasi'])}
  <h2 id="ankara">{e(L['h_secim'].replace('{ad}', adk))}</h2>
  {_ul(L['secim'])}
  <div class="infobox"><p>{e(L['bilgi_kutu'])}</p></div>
  {kay}
  <div class="author"><img src="img/doktor-kucuk.jpg" alt="" width="58" height="58" loading="lazy"><p><b><a href="{k}/cv.html">{AD}</a></b>{e(L['rol'])}</p></div>
  <section class="faq" id="sss" aria-labelledby="h-sss">
   <div class="faqhead"><h2 id="h-sss">{e(L['h_sss'].replace('{ad}', adk))}</h2></div>
   <div class="qlist">{faq}</div>
   <p style="margin-top:14px"><a href="{slug}.html#sss" hreflang="tr" lang="tr">{e(L['sss_daha'])}</a></p>
  </section>
 </article>
 <aside class="side">
  <div class="box"><h3>{e(L['bu_sayfa'])}</h3><ol><li><a href="{k}/{slug}.html#nedir">{e(L['h_nedir'].replace('{ad}', adk))}</a></li><li><a href="{k}/{slug}.html#kimler">{e(L['h_kimler'])}</a></li><li><a href="{k}/{slug}.html#yan-etkiler">{e(L['h_yan'])}</a></li>{f'<li><a href="{k}/{slug}.html#kaynaklar">{e(L["h_kaynak"])}</a></li>' if ks else ''}<li><a href="{k}/{slug}.html#sss">{e(L['h_sss'].replace('{ad}', adk))}</a></li></ol></div>
  {f'<div class="box"><h3>{e(L["benzer"])}</h3><ul>{benzer}</ul></div>' if benzer else ''}
  <div class="box soft"><h3>{e(L['soru_kutu_h'])}</h3><p>{e(L['soru_kutu_p'])}</p><a class="wabtn" data-wa href="#" target="_blank" rel="noopener">{WA}{e(L['wa_btn'])}</a></div>
 </aside>
</div>
</main>
'''
    s += _foot(L)
    _yaz(k, f'{slug}.html', s)

def _ozgecmis(L):
    k = L['kod']
    AV = 'https://avesis.ogu.edu.tr/yayin/9b1774aa-f365-41b5-906d-49015bd05511/frequency-of-multipl-and-inappropriate-drug-use-in-patients-over-65-years-of-age-who-applied-to-eskisehir-family-health-centers'
    lis = ''.join(f'<li><span class="cv-y">{y}</span><div><strong>{e(a)}</strong><p>{e(b)}</p></div></li>' for y, a, b in L['cv_list'])
    yok = f'<a href="https://tez.yok.gov.tr/UlusalTezMerkezi/" target="_blank" rel="noopener">{e(L["cv_yok"])}</a>'
    ld = [{"@context": "https://schema.org", "@type": "ProfilePage", "url": _abs(k, 'cv.html'), "inLanguage": L['html_lang'], "mainEntity": KISI}]
    s = _head(L, L['cv_title'], L['cv_desc'], 'cv.html', 'ozgecmis.html', ld)
    s += _nav(L, _TD, 'cv.html', 'ozgecmis.html', 'cv')
    s += f'''<main id="icerik">
<section class="phero"><div class="wrap"><ol class="crumbs"><li><a href="{k}/">{e(L['bc_ana'])}</a></li><li aria-current="page">{e(L['cv_h1'])}</li></ol><h1>{e(L['cv_h1'])}</h1><p class="lead">{e(L['cv_lead'])}</p></div></section>
<div class="wrap page"><article class="art cv">
<h2 id="egitim">{e(L['cv_h_egitim'])}</h2>
<ol class="cv-list">{lis}</ol>
<p><a href="{k}/#yetkinlikler">{e(L['cv_belge_link'])}</a></p>
<h2 id="uzmanlik">{e(L['cv_h_uzm'])}</h2>
{''.join(f'<p>{e(p)}</p>' for p in L['cv_uzm'])}
<p><strong>{e(L['cv_tez_h'])}</strong></p>
<ul class="list"><li>{L['cv_tez'].replace('{yok}', yok)}</li></ul>
<p>{e(L['cv_bildiri_p'])}</p>
<ul class="list"><li><a href="{AV}" target="_blank" rel="noopener">Şahdalaman M., Ünlüoğlu İ. Frequency of Multiple and Inappropriate Drug Use in Patients over 65 Years of Age Who Applied to Eskisehir Family Health Centers. 7th Conference of A GP/FM SEE, 2022, p. 71.</a> {e(L['cv_bildiri_k'])}</li></ul>
<h2 id="estetik">{e(L['cv_h_est'])}</h2>
<p>{e(L['cv_est'])}</p>
<h2 id="yaklasim">{e(L['cv_h_yak'])}</h2>
{''.join(f'<p>{e(p)}</p>' for p in L['cv_yak'])}
<blockquote>{e(L['alinti'])}</blockquote>
</article><aside class="side"><div class="box soft"><h3>{e(L['nav_iletisim'])}</h3><p>{e(L['cv_il_p'])}</p><a class="btn" href="{k}/#iletisim">{e(L['nav_iletisim'])}</a></div></aside></div>
</main>
'''
    s += _foot(L)
    _yaz(k, 'cv.html', s)

def _gizlilik(L):
    k = L['kod']
    body = ''.join(f'<h2>{e(h)}</h2><p>{e(p)}</p>' for h, p in L['gz'])
    s = _head(L, L['gz_title'], L['gz_desc'], 'privacy.html', 'kvkk.html')
    s += _nav(L, _TD, 'privacy.html', 'kvkk.html')
    s += f'''<main id="icerik">
<section class="phero"><div class="wrap"><ol class="crumbs"><li><a href="{k}/">{e(L['bc_ana'])}</a></li><li aria-current="page">{e(L['gz_h1'])}</li></ol><h1>{e(L['gz_h1'])}</h1></div></section>
<div class="wrap page"><article class="art">{body}
<p>{e(L['gz_tr'])} <a href="kvkk.html" hreflang="tr" lang="tr">{e(L['gz_tr_link'])}</a></p>
</article></div>
</main>
'''
    s += _foot(L)
    _yaz(k, 'privacy.html', s)

_T_TUM = T
AD = 'Dr. Mehmet Şahdalaman'  # yabancı dillerde 'Uzm.' yerine unvan ayrıca yazılır
for _kod in DILLER_AKTIF:
    if _kod == 'tr':
        continue
    L, _TD, _GRUP, _SSS = _yukle(_kod)
    T = [t for t in _T_TUM if t['slug'] in _TD]
    _ana(L); _uygulamalar(L); _ozgecmis(L); _gizlilik(L)
    for t in T:
        _tedavi(L, t)
    print('dil', _kod, 'sayfa üretildi')
