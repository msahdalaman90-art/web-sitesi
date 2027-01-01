# -*- coding: utf-8 -*-
"""drmehmetsahdalaman.com sayfalarını üretir: anasayfa, 21 uygulama sayfası, SSS sayfası, KVKK, 404, sitemap."""
import runpy, os, html, json, datetime

B = os.path.dirname(os.path.abspath(__file__))
O = os.environ.get('OUT', '/home/claude/site')
STATIK = os.environ.get('STATIC', '')  # doluysa site.css, site.js, img/, CNAME buradan O'ya kopyalanır
import hashlib as _hl
def _surum(ad):
    # dosya içeriğinden kısa sürüm kodu: dosya değişince tarayıcı önbelleği yenilenir
    for d in (STATIK, O):
        p = os.path.join(d, ad) if d else ''
        if p and os.path.exists(p):
            return _hl.md5(open(p, 'rb').read()).hexdigest()[:8]
    return '1'
VER_CSS, VER_JS = _surum('site.css'), _surum('site.js')
# Google İşletme Profili: puan ve yorum sayısı elle güncellenir (Google Haritalar'daki değerler)
GOOGLE_PLACE_ID = 'ChIJ7-9EmjVP0xQRB8ZOdTBNPT0'
GOOGLE_PUAN = '5,0'
GOOGLE_YORUM = 54
ADRES = {"@type": "PostalAddress", "streetAddress": "Seyranbağları, Bağlar Cd. No:77/A", "postalCode": "06690", "addressLocality": "Çankaya", "addressRegion": "Ankara", "addressCountry": "TR"}
ADRES_METIN = 'Seyranbağları, Bağlar Cd. No:77/A, 06690 Çankaya/Ankara'
HARITA = 'https://maps.google.com/?cid=4412768080414819847'
GEO = {"@type": "GeoCoordinates", "latitude": 39.9143726, "longitude": 32.868859}
SITE = 'https://drmehmetsahdalaman.com'
AD = 'Uzm. Dr. Mehmet Şahdalaman'
ROL = 'Medikal estetik sertifikalı hekim'
EPOSTA = os.environ.get('SITE_EPOSTA', '')  # iletişim adresi ortam değişkeninden okunur
AYLAR = ['Ocak', 'Şubat', 'Mart', 'Nisan', 'Mayıs', 'Haziran', 'Temmuz', 'Ağustos', 'Eylül', 'Ekim', 'Kasım', 'Aralık']
try:
    from zoneinfo import ZoneInfo
    BUGUN = datetime.datetime.now(ZoneInfo('Europe/Istanbul')).date()
except Exception:
    BUGUN = datetime.date.today()
if os.environ.get('BUGUN'):
    BUGUN = datetime.date.fromisoformat(os.environ['BUGUN'])
TARIH = f'{BUGUN.day} {AYLAR[BUGUN.month - 1]} {BUGUN.year}'
e = lambda s: html.escape(str(s), quote=True)

T = []
for f in ('icerik1.py', 'icerik2.py', 'icerik3.py', 'icerik4.py'):
    T += runpy.run_path(os.path.join(B, f))['TEDAVILER']
for t in T:
    p = os.path.join(B, 'sss', t['slug'] + '.py')
    t['sss'] = runpy.run_path(p)['SSS'] if os.path.exists(p) else []
GR = []
for t in T:
    if t['grup'] not in GR:
        GR.append(t['grup'])
TOPLAM = sum(len(t['sss']) for t in T)
BYSLUG = {t['slug']: t for t in T}


# ---------- çok dil ----------
DILLER = [('tr', 'Türkçe'), ('en', 'English'), ('ru', 'Русский'), ('de', 'Deutsch')]
DILLER_AKTIF = [k for k, _ in DILLER if k == 'tr' or os.path.exists(os.path.join(B, 'dil', f'{k}_ui.py'))]
EK_URLS = []
_DIL_EQ = {'index.html': 'index.html', 'uygulamalar.html': 'treatments.html', 'ozgecmis.html': 'cv.html', 'kvkk.html': 'privacy.html'}
YALNIZ_TR = {'dudak-dolgusu', 'cene-dolgusu'}  # henüz çevirisi olmayan sayfalar
_DIL_EQ.update({f'{t["slug"]}.html': f'{t["slug"]}.html' for t in T if t['slug'] not in YALNIZ_TR})
def _dil_url(kod, tr_yol):
    if kod == 'tr':
        return '/' if tr_yol in ('index.html', '') else '/' + tr_yol
    y = _DIL_EQ.get(tr_yol, 'index.html')
    return f'/{kod}/' + ('' if y == 'index.html' else y)
def dil_alternatifleri(tr_yol):
    if tr_yol not in _DIL_EQ or len(DILLER_AKTIF) < 2:
        return []
    out = [(k, SITE + _dil_url(k, tr_yol)) for k in DILLER_AKTIF]
    return out + [('x-default', SITE + _dil_url('tr', tr_yol))]
GLOBE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.6 2.6 3.9 5.6 3.9 9s-1.3 6.4-3.9 9c-2.6-2.6-3.9-5.6-3.9-9S9.4 5.6 12 3z"/></svg>'
def dil_secici(kod, tr_yol):
    if len(DILLER_AKTIF) < 2:
        return ''
    ad = dict(DILLER)
    li = ''.join(
        f'<li><a href="{_dil_url(k, tr_yol)}" hreflang="{k}" lang="{k}"' + (' aria-current="true"' if k == kod else '') +
        f'><b>{k.upper()}</b><span>{ad[k]}</span>' + ('<i aria-hidden="true">✓</i>' if k == kod else '') + '</a></li>'
        for k in DILLER_AKTIF)
    return (f'<div class="dil"><button type="button" class="dil-btn" aria-expanded="false" aria-controls="dil-menu" aria-label="Dil / Language: {ad[kod]}">{GLOBE}<span>{kod.upper()}</span>{CHEV}</button>'
            f'<ul class="dil-menu" id="dil-menu" hidden><li class="dil-k">Language · Dil seçimi</li>{li}</ul></div>')
_AKTIF_YOL = 'index.html'

# YouTube kanalı (@sahdalaman) kısa videoları: (video kimliği, başlık)
YT_VIDEOLAR = [
    ('WaUzee7TJWg', 'Botoks nasıl çalışır?'),
    ('ofges67DVJU', 'Botoks yaptırmazsak ne olur?'),
    ('N_WKlxz3CiE', 'Botoks neden işe yaramaz?'),
    ('QPfq6UX_Zm0', 'Yaşlanma'),
    ('QKvGua0umY0', 'Gıdı ve jawline sarkmalarının asıl nedeni'),
    ('UK74jH3SBto', 'Güneş sadece bronzlaştırmaz, yaşlandırır da'),
]

# YouTube kanalı: her derlemede RSS'ten en son videolar çekilir (erişilemezse YT_VIDEOLAR kullanılır)
# Yazar kimliği (Google E-E-A-T): tüm sayfalarda aynı @id ile Person
KISI_ID = SITE + '/ozgecmis.html#kisi'
KISI = {
    "@type": "Person", "@id": KISI_ID, "name": "Mehmet Şahdalaman", "honorificPrefix": "Uzm. Dr.",
    "jobTitle": "Medikal estetik sertifikalı hekim", "url": SITE + '/ozgecmis.html', "image": SITE + '/img/doktor.jpg',
    "knowsAbout": ["Medikal estetik", "Botulinum toksini", "Dermal dolgu", "Sıvı yüz germe"],
    "sameAs": ["https://www.doktorsitesi.com/mehmet-sahdalaman/sertifikali-medikal-estetik/ankara", "https://avesis.ogu.edu.tr/2552", "https://www.instagram.com/uzmdrmehmetsah/", "https://www.youtube.com/@sahdalaman", "https://www.linkedin.com/in/mehmet-%C5%9Fahdalaman-609371279/"],
    "alumniOf": [{"@type": "CollegeOrUniversity", "name": "Hacettepe Üniversitesi Tıp Fakültesi"},
                 {"@type": "CollegeOrUniversity", "name": "Eskişehir Osmangazi Üniversitesi Tıp Fakültesi"}],
    "hasCredential": [
        {"@type": "EducationalOccupationalCredential", "credentialCategory": "degree", "name": "Tıp Fakültesi Diploması", "dateCreated": "2016",
         "recognizedBy": {"@type": "CollegeOrUniversity", "name": "Hacettepe Üniversitesi"}},
        {"@type": "EducationalOccupationalCredential", "credentialCategory": "Uzmanlık belgesi", "name": "Aile Hekimliği Uzmanlık Belgesi", "dateCreated": "2020",
         "recognizedBy": {"@type": "GovernmentOrganization", "name": "T.C. Sağlık Bakanlığı"}},
        {"@type": "EducationalOccupationalCredential", "credentialCategory": "Sertifika", "name": "Estetik ve Kozmetik Uygulamaları Sertifikası", "dateCreated": "2026",
         "recognizedBy": {"@type": "GovernmentOrganization", "name": "T.C. Sağlık Bakanlığı"}}],
    "workLocation": {"@type": "Place", "address": ADRES, "geo": GEO, "hasMap": HARITA},
}
YAZAR = {"@type": "Person", "@id": KISI_ID, "name": AD, "url": SITE + '/ozgecmis.html'}

KAYNAK_UYG = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kaynaklar_uyg.py'))['KAYNAK']
EK_BOLUM = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ek_bolumler.py'))['EK']
UYG_GUNCELLEME = '2026-12-28'  # uygulama sayfalarının son gözden geçirme tarihi

YT_KANAL = 'UCLjer8fIlHCnFLVrXM0GbYA'
# YouTube'daki başlığı sitede farklı göstermek için: video kimliği → başlık
YT_BASLIK = {
    'c7ZHNnbVZDg': 'Sıvı yüz germe nedir?',
    'q4R1N4c5l1A': 'Mimik çizgileri ve botoks',
    'WaUzee7TJWg': 'Botoks nasıl etki eder?',
    'QPfq6UX_Zm0': 'Cilt yaşlanması nasıl gerçekleşir?',
    'ofges67DVJU': 'Botoks uygulanmadığında mimik çizgileri',
    'N_WKlxz3CiE': 'Botoksun etkisi neden kişiden kişiye değişir?',
    'QKvGua0umY0': 'Gıdı ve çene hattı sarkmasının nedenleri',
    'UK74jH3SBto': 'Güneş ışığı ve cilt yaşlanması',
    '-Fz_N4f9iAY': 'Botoksta doz ve uygulama tekniği',
    'Tp5jzbXQr9A': 'Küçük hacimli dolgunun etkisi',
    'jJpJuSW_lfI': 'Dolgu her durumda uygun mu?',
    'PoGxm-yp7aI': 'Botoks uygulanan yüz kasları',
    'pFGTJZwYpv0': 'Botoks sonrası dikkat edilmesi gerekenler',
}
_YT_CACHE = None
def youtube_guncel():
    global _YT_CACHE
    if _YT_CACHE is None:
        _YT_CACHE = _youtube_guncel()
    return _YT_CACHE

def _youtube_guncel():
    import urllib.request, urllib.error, xml.etree.ElementTree as ET, re as _r
    basliklar = dict(YT_VIDEOLAR); basliklar.update(YT_BASLIK)
    try:
        req = urllib.request.Request(f'https://www.youtube.com/feeds/videos.xml?channel_id={YT_KANAL}', headers={'User-Agent': 'Mozilla/5.0'})
        xml_ = os.environ.get('YT_RSS_FILE') and open(os.environ['YT_RSS_FILE'], 'rb').read() or urllib.request.urlopen(req, timeout=20).read()
        ns = {'a': 'http://www.w3.org/2005/Atom', 'yt': 'http://www.youtube.com/xml/schemas/2015', 'm': 'http://search.yahoo.com/mrss/'}
        kok = ET.fromstring(xml_)
        liste = []
        for en in kok.findall('a:entry', ns):
            vid = en.find('yt:videoId', ns).text
            t = basliklar.get(vid) or html.unescape(en.find('a:title', ns).text or '')
            t = _r.sub(r'\s*\|\s*Uzm\.? ?Dr\.?.*$', '', t).strip(' "“”')
            liste.append((vid, t))
    except Exception as ex:
        print('youtube RSS alınamadı:', ex)
        return [], [(v, YT_BASLIK.get(v, a)) for v, a in YT_VIDEOLAR]
    class _NR(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *a, **k): return None
    op = urllib.request.build_opener(_NR)
    uzun, kisa = [], []
    for vid, t in liste:
        tur = os.environ.get('YT_TUR_' + vid.replace('-', '_'))
        if not tur:
            try:
                r = op.open(urllib.request.Request(f'https://www.youtube.com/shorts/{vid}', method='HEAD', headers={'User-Agent': 'Mozilla/5.0'}), timeout=15)
                tur = 'kisa' if r.status == 200 else 'uzun'
            except urllib.error.HTTPError as he:
                tur = 'uzun' if 300 <= he.code < 400 else 'kisa'
            except Exception:
                tur = 'kisa'
        (kisa if tur == 'kisa' else uzun).append((vid, t))
    if not kisa:  # kısa/uzun ayrımı yapılamadıysa hepsini kısa say
        kisa, uzun = uzun, []
    print('youtube:', len(uzun), 'uzun,', len(kisa), 'kısa video')
    return uzun, (kisa or [(v, YT_BASLIK.get(v, a)) for v, a in YT_VIDEOLAR])

# Instagram (@uzmdrmehmetsah) reels: (gönderi kodu, başlık)
IG_VIDEOLAR = [
    ('DgZWFhRxRCA', 'Sıvı yüz germe: ameliyatsız yüz gençleştirme'),
    ('DgFDYt-R-lV', 'Tavşan çizgileri (bunny lines) botoksu'),
    ('DdM1K4Lx-Os', 'PLLA dolgu değildir, peki ne yapar?'),
    ('DdJWLt5gqdM', 'Burun dolgusu ile ameliyatsız profil dokunuşu'),
    ('DdGMjvWAFBF', 'Dudak dolgusu'),
    ('Db2nxJbMN_C', 'Kök hücre, eksozom ve PDRN arasındaki fark'),
]

# ---------- blog yazıları: yalnızca tarihi gelmiş olanlar yayımlanır ----------
TUM_YAZI = []
_temiz_baslik = runpy.run_path(os.path.join(B, 'baslik_temiz.py'))['temiz']; _GAL = json.load(open(os.path.join(B, 'galeri.json'), encoding='utf-8')) if os.path.exists(os.path.join(B, 'galeri.json')) else {}; galeri_html = lambda slug: ('<h2 id="galeri">Uygulamalardan görseller</h2><style>.galeri{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:14px;margin:14px 0 6px}.galeri figure{margin:0}.galeri img{width:100%;height:auto;border-radius:10px;display:block}.galeri figcaption{font-size:.85em;opacity:.75;margin-top:6px}</style><div class="galeri">' + ''.join(f'<figure><img src="img/galeri/{g["dosya"]}" alt="{e(g["alt"])}" width="{g["w"]}" height="{g["h"]}" loading="lazy"><figcaption>{e(g["alt"])}</figcaption></figure>' for g in _GAL[slug]) + '</div><p class="meta">Görseller bilgilendirme amaçlıdır; sonuçlar kişiden kişiye değişir.</p>') if _GAL.get(slug) else ''
_bd = os.path.join(B, 'blog')
if os.path.isdir(_bd):
    for f in sorted(os.listdir(_bd)):
        if f.endswith('.py'):
            y = runpy.run_path(os.path.join(_bd, f))['YAZI']
            y['_tarih'] = datetime.date.fromisoformat(y['tarih'])
            y['baslik'] = _temiz_baslik(y['slug'], y['baslik'])
            TUM_YAZI.append(y)
YAYIN = sorted([y for y in TUM_YAZI if y['_tarih'] <= BUGUN], key=lambda y: (y['_tarih'], y['slug']), reverse=True)
YAYIN_SLUG = {y['slug'] for y in YAYIN}
BEKLEYEN = {y['slug'] for y in TUM_YAZI} - YAYIN_SLUG

def say(n):
    return f'{n:,}'.replace(',', '.')

def soru_etiketi(t):
    return f"{len(t['sss'])} soru" if t['sss'] else 'Hazırlanıyor'

# ---------- simgeler ----------
CHEV = '<svg viewBox="0 0 10 10" aria-hidden="true"><path d="M1 3l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>'
ARA = '<svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="8.5" cy="8.5" r="6" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M13 13l5 5" stroke="currentColor" stroke-width="1.8"/></svg>'
_ICA = 'viewBox="0 0 64 40" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round"'
IC_LISE = f'<svg {_ICA}><path d="M4 38h56M6 38V22h52v16M6 22l26-10 26 10"/><path d="M32 12V3l6 2-6 2"/><circle cx="32" cy="19" r="2.5"/><path d="M28 38v-8h8v8"/><path d="M11 26h4v4h-4zM18 26h4v4h-4zM42 26h4v4h-4zM49 26h4v4h-4zM11 32h4v4h-4zM18 32h4v4h-4zM42 32h4v4h-4zM49 32h4v4h-4z"/></svg>'
IC_UNI = f'<svg {_ICA}><path d="M6 38h52M8 35h48M8 17h48L32 5 8 17z"/><path d="M13 20v15M21 20v15M29 20v15M35 20v15M43 20v15M51 20v15"/><path d="M27 13c2-1.5 4-1.5 5 0 1-1.5 3-1.5 5 0v-3c-2-1.5-4-1.5-5 0-1-1.5-3-1.5-5 0z"/></svg>'
IC_KUBBE = f'<svg {_ICA}><path d="M2 38h60M4 38V22h18M60 38V22H42"/><path d="M22 38V16h20v22"/><path d="M24 16a8 8 0 0 1 16 0"/><path d="M32 8v-3"/><path d="M28 38v-9a4 4 0 0 1 8 0v9"/><path d="M7 26h3v3H7zM12 26h3v3h-3zM17 26h3v3h-3zM44 26h3v3h-3zM49 26h3v3h-3zM54 26h3v3h-3zM7 32h3v3H7zM12 32h3v3h-3zM17 32h3v3h-3zM44 32h3v3h-3zM49 32h3v3h-3zM54 32h3v3h-3z"/></svg>'
IC_BAKANLIK = f'<svg {_ICA}><path d="M2 38h60M5 38V20h16M59 38V20H43"/><path d="M21 38V12h22v26"/><path d="M19 12l13-6 13 6"/><path d="M34.5 18.5a4 4 0 1 0 0 5 3.2 3.2 0 1 1 0-5z"/><path d="M37 21l.6 1.4 1.4.1-1.1.9.4 1.4-1.3-.8-1.3.8.4-1.4-1.1-.9 1.4-.1z" fill="currentColor"/><path d="M29 38v-6h6v6"/><path d="M8 24h3v3H8zM13 24h3v3h-3zM48 24h3v3h-3zM53 24h3v3h-3zM8 30h3v3H8zM13 30h3v3h-3zM48 30h3v3h-3zM53 30h3v3h-3z"/></svg>'

WA = '<svg viewBox="0 0 24 24" fill="#fff" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.3-.4.8-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/></svg>'
IGL = '<svg viewBox="0 0 24 24" width="64" height="64" aria-hidden="true"><defs><linearGradient id="igg" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#f09433"/><stop offset=".5" stop-color="#dc2743"/><stop offset="1" stop-color="#bc1888"/></linearGradient></defs><rect x="1" y="1" width="22" height="22" rx="6" fill="url(#igg)"/><rect x="5.5" y="5.5" width="13" height="13" rx="4" fill="none" stroke="#fff" stroke-width="1.6"/><circle cx="12" cy="12" r="3.2" fill="none" stroke="#fff" stroke-width="1.6"/><circle cx="16.3" cy="7.7" r=".9" fill="#fff"/></svg>'
IG = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="#fff" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="#fff" stroke="none"/></svg>'
PLAY = '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><circle cx="24" cy="24" r="21"/><path d="M20 16v16l12-8z" fill="currentColor" stroke="none"/></svg>'
STRIP_ICONS = {
    'botoks': '<svg viewBox="0 0 52 52" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="M14 30c0-12 5-22 13-22s12 9 12 20c0 8-2 13-5 16-3 2-6 3-8 3-6 0-12-6-12-17z"/><path d="M18 17h18M17 21h20M19 25h16" stroke-dasharray="2 3"/><path d="M40 6l6 6M43 9l-8 8"/></svg>',
    'dolgu': '<svg viewBox="0 0 52 52" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="M8 27c6-6 12-9 18-5 6-4 12-1 18 5-6 8-12 11-18 11S14 35 8 27z"/><path d="M8 27h36"/><path d="M38 8l-6 10M34 6l8 4"/></svg>',
    'sivi-yuz-germe': '<svg viewBox="0 0 52 52" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="M20 6c-7 4-10 12-10 21 0 10 6 19 16 19s16-9 16-19c0-9-3-17-10-21"/><path d="M16 30l6-8M36 30l-6-8M26 40V30"/><path d="M22 22l-1 3 3-1M30 22l1 3-3-1"/></svg>',
    'sss': '<svg viewBox="0 0 52 52" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><circle cx="26" cy="26" r="19"/><path d="M20.5 21a5.5 5.5 0 1 1 7.6 5.1c-1.4.6-2.1 1.6-2.1 3.1V31"/><circle cx="26" cy="36.5" r="1.2" fill="currentColor"/></svg>',
}

# ---------- ortak parçalar ----------
def head(title, desc, path, jsonld=(), ana=False):
    global _AKTIF_YOL
    _AKTIF_YOL = path
    canon = SITE + '/' + ('' if path == 'index.html' else path)
    alts = ''.join(f'<link rel="alternate" hreflang="{a}" href="{u}">\n' for a, u in dil_alternatifleri(path))
    ld = ''.join(f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>\n' for j in jsonld)
    pre = '<meta name="google-site-verification" content="j1ewpaDGzOrH53RCQDf-I1G7c3NNeFV4ue6knv6GDRc">\n<meta name="msvalidate.01" content="99A4D23A4A831A587446854AAC1865BB">\n<link rel="preload" as="image" href="img/hero.jpg" media="(min-width:761px)">\n<link rel="preload" as="image" href="img/hero-mobil.jpg" media="(max-width:760px)">\n' if ana else ''
    return f'''<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canon}">
{alts}<meta property="og:type" content="website">
<meta property="og:locale" content="tr_TR">
<meta property="og:site_name" content="{AD}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}/img/hero.jpg">
<meta name="theme-color" content="#0a1020">
<link rel="icon" type="image/png" href="img/favicon.png">
<link rel="apple-touch-icon" href="img/favicon.png">
{pre}<link rel="preload" href="/img/fonts/dm-sans-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/img/fonts/marcellus-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="site.css?v={VER_CSS}">
{ld}</head>
<body>
<a class="skip" href="#icerik">İçeriğe geç</a>
'''

def nav(aktif=''):
    gruplar = ''.join(
        f'<div><h3>{e(g)}</h3><ul>' + ''.join(f'<li><a href="{t["slug"]}.html">{e(t["ad"])}</a></li>' for t in T if t['grup'] == g) + '</ul></div>'
        for g in GR)
    n = len(T); k = -(-n // 3)
    sss_cols = ''.join(
        '<ul>' + ''.join(f'<li><a href="sik-sorulan-sorular.html#{t["slug"]}">{e(t["ad"])}<small>{soru_etiketi(t)}</small></a></li>' for t in T[i:i + k]) + '</ul>'
        for i in range(0, n, k))
    cur = lambda x: ' aria-current="page"' if aktif == x else ''
    return f'''<header class="hdr">
 <div class="wrap">
  <a class="logo" href="/"><img src="img/logo-beyaz.png" alt="{AD}, Medikal Estetik" width="420" height="134"></a>
  <nav class="menu" id="menu" aria-label="Ana menü">
   <a href="/#hakkimda">Hakkımda</a>
   <div class="dd"><button type="button" aria-expanded="false" aria-controls="p-uyg"{cur('uyg')}>Uygulamalar {CHEV}</button>
    <div class="panel" id="p-uyg"><div class="cols">{gruplar}</div><a class="all" href="uygulamalar.html">Tüm uygulamalara genel bakış</a></div></div>
   <div class="dd"><button type="button" aria-expanded="false" aria-controls="p-sss"{cur('sss')}>Sık sorulan sorular {CHEV}</button>
    <div class="panel" id="p-sss"><div class="cols three">{sss_cols}</div><a class="all" href="sik-sorulan-sorular.html">Tüm sorular ve arama</a></div></div>
   <a href="sozluk.html"{cur('soz')}>Sözlük</a>
   <a href="videolar.html">Videolar</a>
   <a href="blog.html"{cur('blog')}>Blog</a>
   <a href="/#iletisim">İletişim</a>
  </nav>
  {dil_secici('tr', _AKTIF_YOL)}
  <button class="mbtn" id="mbtn" aria-expanded="false" aria-controls="menu" data-ac="Menü" data-kapat="Kapat">Menü</button>
 </div>
</header>
'''

def son_guncelleme():
    d = datetime.date.fromisoformat(UYG_GUNCELLEME)
    try:
        if YAYIN: d = max(d, YAYIN[0]['_tarih'])
    except NameError:
        pass
    return d

def editor_satiri(etiket_tarih='Son güncelleme', etiket_ed='Site editörü', tel_etiket='Telefon'):
    d = son_guncelleme()
    tarih = f'{d.day} {AYLAR[d.month - 1]} {d.year}' if etiket_tarih == 'Son güncelleme' else d.isoformat()
    ep = f' · <a href="mailto:{EPOSTA}">{EPOSTA}</a>' if EPOSTA else ''
    return (f'<p class="editor">{etiket_tarih}: <time datetime="{d.isoformat()}">{tarih}</time> · '
            f'{etiket_ed}: {AD} · {tel_etiket}/WhatsApp: <a href="tel:+905382070532">0538 207 05 32</a>{ep}</p>')

def foot():
    one = ['botoks', 'dolgu', 'sivi-yuz-germe', 'genclik-asisi', 'somon-dna', 'mezoterapi', 'lazer']
    li = ''.join(f'<li><a href="{s}.html">{e(BYSLUG[s]["ad"])}</a></li>' for s in one)
    return f'''<footer class="foot">
 <div class="wrap">
  <div>
   <img class="flogo" src="img/logo-beyaz.png" alt="{AD}, Medikal Estetik" width="420" height="134" loading="lazy">
   <p>Bu sitedeki yazı, video ve cevaplar genel bilgilendirme amaçlıdır; tanı, tedavi önerisi ya da bir işleme davet değildir. Kendi durumunuz için yüz yüze muayene olun.</p>
  </div>
  <div><h3>Uygulamalar</h3><ul>{li}<li><a href="uygulamalar.html">Tüm uygulamalar</a></li></ul></div>
  <div><h3>Bilgi</h3><ul><li><a href="sik-sorulan-sorular.html">Sık sorulan sorular</a></li><li><a href="sozluk.html">Medikal estetik sözlüğü</a></li><li><a href="/#hakkimda">Hakkımda</a></li><li><a href="ozgecmis.html">Detaylı özgeçmiş</a></li><li><a href="videolar.html">Videolar</a></li><li><a href="blog.html">Blog</a></li><li><a href="icerik-ilkeleri.html">İçerik ilkeleri</a></li><li><a href="kvkk.html">KVKK ve çerez politikası</a></li></ul></div>
  <div><h3>İletişim</h3><ul><li><a href="{HARITA}" target="_blank" rel="noopener">{ADRES_METIN}</a></li><li><a data-wa href="#" target="_blank" rel="noopener">WhatsApp</a>: <span data-tel></span></li>{f'<li><a href="mailto:{EPOSTA}">{EPOSTA}</a></li>' if EPOSTA else ''}<li><a data-ig href="https://www.instagram.com/uzmdrmehmetsah/" target="_blank" rel="noopener">Instagram</a></li><li><a data-yt href="https://www.youtube.com/@sahdalaman" target="_blank" rel="noopener">YouTube</a></li><li><a href="/#iletisim">Soru ve bilgi formu</a></li></ul></div>
 </div>
 <div class="copy">© <span data-yil>{BUGUN.year}</span> {AD}. Tüm hakları saklıdır.<span class="cerez-wrap">, <button type="button" data-cerez>çerez tercihleri</button></span></div>
 {editor_satiri()}
</footer>
<a class="wafloat" data-wa href="#" target="_blank" rel="noopener" aria-label="WhatsApp'tan yazın">{WA}</a>
<dialog class="gmodal igmodal" id="igmodal" aria-label="Instagram videosu">
 <div class="gm-head"><div><h2 id="igm-h">Instagram</h2></div><a class="btn gm-yaz" id="igm-ac" href="https://www.instagram.com/uzmdrmehmetsah/" target="_blank" rel="noopener">Instagram'da aç</a><button type="button" class="gm-x" aria-label="Videoyu kapat">×</button></div>
 <div class="igm-body"></div>
</dialog>
<div class="cookie" id="cookie" role="dialog" aria-live="polite" aria-label="Çerez tercihi" hidden>
 <p>Sitenin nasıl kullanıldığını anlamak için, izin verirseniz Google Analytics çerezlerini kullanıyorum. Bu çerezler sağlık bilgisi toplamaz. Ayrıntılar <a href="kvkk.html#cerezler">çerez politikasında</a>.</p>
 <div class="row"><button class="btn" type="button" data-cerez-karar="kabul">Kabul ediyorum</button><button class="btn line" type="button" data-cerez-karar="red">Reddediyorum</button></div>
</div>
<script src="site.js?v={VER_JS}" defer></script>
</body>
</html>
'''

def qitems(sss):
    return ''.join(
        f'<details><summary><span class="n">{i}.</span><span class="q">{e(q)}</span></summary><p class="a">{e(a)}</p></details>'
        for i, (q, a) in enumerate(sss, 1))

def ul(items, cls='list'):
    return f'<ul class="{cls}">' + ''.join(f'<li>{e(x)}</li>' for x in items) + '</ul>'

import re as _rw
def _webp(s):
    # HTML'deki yerel jpg/png görselleri, WebP karşılığı varsa WebP ile değiştirir (og:image gibi tam URL'lere dokunmaz)
    def tek(m):
        yol = m.group(0)
        w = yol.rsplit('.', 1)[0] + '.webp'
        return w if os.path.exists(os.path.join(O, w)) else yol
    def attr(m):
        return m.group(1) + '="' + _rw.sub(r'(?<![\w/:.])img/[\w/.-]+\.(?:jpg|png)', tek, m.group(2)) + '"'
    return _rw.sub(r'\b(src|srcset)="([^"]*)"', attr, s)

def write(name, s):
    if name.endswith('.html'):
        s = _webp(s)
    with open(os.path.join(O, name), 'w', encoding='utf-8') as fh:
        fh.write(s)

# ---------- anasayfa ----------
VIDEOLAR = [
    ('Botoks nedir, ne değildir?', 'Etki süresi, beklentiler ve yan etkiler.'),
    ('Dudak dolgusunda doğal sonuç', 'Hacim, oran ve gerçekçi beklentiler.'),
    ('Sıvı yüz germe kimler için uygun?', 'Cerrahi ile farkları ve sınırları.'),
]
YAZILAR = [
    ('Botoks', 'Botoks yaptırmadan önce sorulması gereken 7 soru', 'Doz, uygulama noktaları, ürün ve kontrol hakkında bilmeniz gerekenler.'),
    ('Dolgu', 'Dudak dolgusunda doğal görünümün sırrı: oran', 'Dudak hacmi neden yüzle birlikte planlanmalı?'),
    ('Sıvı yüz germe', 'Sıvı yüz germe mi, cerrahi mi?', 'Hangi durumda hangisi düşünülür, sınırları nelerdir?'),
]

KISA = {
    'dudak-dolgusu': 'Dudak hacmi, sınırı ve asimetrisi için dolgu.',
    'cene-dolgusu': 'Çene ucu ve çene hattı (jawline) dolgusu.',
    'botoks': 'Mimik çizgileri ve botulinum toksini hakkında bilgiler.',
    'masseter-botoksu': 'Diş sıkma, çene kası ve yüz hattı üzerine bilgiler.',
    'terleme-botoksu': 'Aşırı terleme (hiperhidroz) ve botoks yaklaşımı.',
    'dolgu': 'Yüz anatomisi, hacim kaybı ve dolgu uygulamaları.',
    'goz-alti-isik-dolgusu': 'Göz altı çukurluğu ve morluk görünümü hakkında.',
    'ameliyatsiz-burun-estetigi': 'Dolguyla burun profilinin dengelenmesi.',
    'sivi-yuz-germe': 'Ameliyatsız yüz gençleştirme yaklaşımları.',
    'genclik-asisi': 'Cilt kalitesi ve nemlenmeye yönelik enjeksiyonlar.',
    'somon-dna': 'Polinükleotitler ve cilt yenilenmesi hakkında.',
    'kolajen-asisi': 'Kolajen üretimini destekleyen biyostimülanlar.',
    'eksozom': 'Eksozom içerikli cilt uygulamaları hakkında bilgiler.',
    'mezoterapi': 'Cilt ve saç için mikroenjeksiyon yaklaşımı.',
    'prp': 'Kendi kanınızdan hazırlanan plazma uygulaması.',
    'cene-alti-yag-eritme': 'Çene altı dolgunluğu ve lipoliz uygulaması.',
    'kimyasal-peeling': 'Leke, doku ve ton eşitsizliğine yönelik peeling.',
    'dermapen': 'Mikroiğneleme ile cilt yenilenmesi hakkında.',
    'medikal-cilt-bakimi': 'Hekim kontrolünde düzenli cilt bakımı.',
    'lazer': 'Epilasyon, leke ve damar için lazer uygulamaları.',
    'hifu': 'Odaklı ultrasonla cilt sıkılaştırma hakkında.',
    'radyofrekans': 'Isı enerjisiyle cilt sıkılaştırma yaklaşımı.',
    'ip-aski': 'Eriyebilir iplerle yüz askılama hakkında bilgiler.',
}


def yt_kart(vid, a, uzun=False):
    return (f'<article class="vid short{" uzun" if uzun else ""}"><button type="button" class="frame yt" data-yt-id="{vid}" aria-label="{e(a)} videosunu oynat">'
            f'<img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" alt="" loading="lazy" width="480" height="360"><span class="playbtn">{PLAY}</span></button>'
            f'<div class="cap"><h3>{e(a)}</h3></div></article>')

def ig_kart(kod, a):
    return (f'<article class="vid short ig"><button type="button" class="frame igf" data-ig-id="{kod}" aria-label="{e(a)} Instagram videosunu aç">'
            f'<img src="img/ig/{kod}.jpg" alt="" loading="lazy" width="357" height="637"><span class="igf-in"><span class="igf-logo">{IG}</span></span><span class="playbtn">{PLAY}</span></button>'
            f'<div class="cap"><h3>{e(a)}</h3></div></article>')

def videolar_sayfa():
    yt_uzun, yt_kisa = youtube_guncel()
    uz = ''.join(yt_kart(v, a, True) for v, a in yt_uzun[:2])
    s = head(f'Videolar | {AD}', 'Botoks, dolgu, sıvı yüz germe ve diğer medikal estetik konularında kısa bilgilendirici videolar.', 'videolar.html')
    s += nav()
    s += f'''<main id="icerik">
<section class="phero"><div class="wrap"><ol class="crumbs"><li><a href="/">Anasayfa</a></li><li aria-current="page">Videolar</li></ol><h1>Video arşivi</h1><p class="lead">Medikal estetik uygulamaları ve en çok sorulan sorular hakkında kısa, bilgilendirici videolar.</p></div></section>
<section class="band" id="videolar"><div class="wrap">
  <h2 class="vid-kaynak">YouTube</h2>
  {f'<div class="vid-one">{uz}</div>' if uz else ''}
  <div class="vids shorts">{''.join(yt_kart(v, a) for v, a in yt_kisa)}</div>
  <p style="margin-top:20px"><a class="btn line" data-yt href="https://www.youtube.com/@sahdalaman" target="_blank" rel="noopener">YouTube kanalına git</a></p>
  <h2 class="vid-kaynak">Instagram</h2>
  <div class="vids shorts">{''.join(ig_kart(k, a) for k, a in IG_VIDEOLAR)}</div>
  <p style="margin-top:20px"><a class="btn line" data-ig href="https://www.instagram.com/uzmdrmehmetsah/reels/" target="_blank" rel="noopener">Instagram hesabına git</a></p>
</div></section>
</main>
'''
    s += foot()
    write('videolar.html', s)

KART_IMG = {'dudak-dolgusu': 'img/kart/dolgu.jpg', 'cene-dolgusu': 'img/kapak/sivi-2.webp'}
def kart(t):
    return (f'<article class="card kart"><img src="{KART_IMG.get(t["slug"], "img/kart/" + t["slug"] + ".jpg")}" alt="" loading="lazy" width="480" height="360">'
            f'<div class="kb"><h3><a href="{t["slug"]}.html">{e(t["ad"])}</a></h3><p>{e(KISA.get(t["slug"], t["ozet"]))}</p>'
            f'<span class="more">Ayrıntılı bilgi <span aria-hidden="true">→</span></span></div></article>')

ONE_CIKAN = ['botoks', 'dolgu', 'sivi-yuz-germe', 'somon-dna', 'genclik-asisi', 'eksozom']
KISA_AD = {'dolgu': 'Dolgu'}

def one_cikanlar():
    ts = {t['slug']: t for t in T}
    h = '<div class="cards">' + ''.join(kart(ts[k]) for k in ONE_CIKAN if k in ts) + '</div>'
    return h + f'<p class="tum-uyg"><a class="btn" href="uygulamalar.html">Tüm {len(T)} uygulamayı inceleyin <span aria-hidden="true">→</span></a></p>'

def tum_kartlar():
    h = ''
    for g in GR:
        ts = [t for t in T if t['grup'] == g]
        h += f'<div class="grp" id="{tslug(g)}"><h3>{e(g)}<small>{len(ts)} uygulama</small></h3><div class="cards">' + ''.join(kart(t) for t in ts) + '</div></div>'
    return h

def uygulamalar_sayfa():
    s = head(f'Medikal Estetik Uygulamaları (Tümü) | {AD}', f'Botoks, dolgu, sıvı yüz germe ve diğer {len(T)} medikal estetik uygulaması hakkında ayrıntılı bilgi: ne yapar, ne yapamaz, sık sorulan sorular.', 'uygulamalar.html')
    s += nav()
    s += f'''<main id="icerik">
<section class="phero"><div class="wrap"><ol class="crumbs"><li><a href="/">Anasayfa</a></li><li aria-current="page">Uygulamalar</li></ol><h1>Medikal estetik uygulamaları</h1><p class="lead">{len(T)} uygulama, {len(GR)} kategoride. Her uygulamanın ne yaptığını ve neyi yapamadığını bilmek, gerçekçi bir beklentiyle karar vermenin ilk adımı.</p></div></section>
<section class="band ivory uyg-tum"><div class="wrap">{tum_kartlar()}</div></section>
</main>
'''
    s += foot()
    write('uygulamalar.html', s)

def index():
    cards = one_cikanlar()
    _ts = {t['slug']: t for t in T}
    chips = ''.join(f'<li><a href="sik-sorulan-sorular.html#{t["slug"]}"><span class="bm-ad">{e(KISA_AD.get(t["slug"], t["ad"]))}</span><small>{soru_etiketi(t)}</small>{CHEV}</a></li>' for t in (_ts[k] for k in ONE_CIKAN if k in _ts))
    yt_uzun, yt_kisa = youtube_guncel()
    vids = ''.join(yt_kart(v, a) for v, a in yt_kisa[:3])
    igvids = ''.join(ig_kart(k, a) for k, a in IG_VIDEOLAR[:3])
    if YAYIN:
        _kul = set()
        posts = ''.join(post_kart_ana(y, _kul) for y in YAYIN[:3])
    else:
        posts = ''.join(f'<article class="post"><span class="tag">{e(k)}</span><h3>{e(a)}</h3><p>{e(b)}</p><span class="d">Yakında</span></article>' for k, a, b in YAZILAR)
    strip = [('botoks.html', 'botoks', 'Botoks'), ('dolgu.html', 'dolgu', 'Dolgu'), ('sivi-yuz-germe.html', 'sivi-yuz-germe', 'Sıvı yüz germe'), ('sik-sorulan-sorular.html', 'sss', 'Sık sorulan sorular')]
    strip_html = ''.join(f'<li><a href="{h}">{STRIP_ICONS[i]}<span>{e(n)}</span></a></li>' for h, i, n in strip)
    konu = ''.join(f'<option>{e(t["ad"])} hakkında bilgi</option>' for t in T)
    ld = [{
        "@context": "https://schema.org", "@type": "Physician", "@id": SITE + '/#hekim', "name": AD, "url": SITE + '/', "founder": {"@id": KISI_ID}, "employee": KISI,
        "image": SITE + '/img/doktor.jpg', "logo": SITE + '/img/logo.png', "medicalSpecialty": "https://schema.org/PrimaryCare", "hasMap": "https://maps.google.com/?cid=4412768080414819847",
        "description": "Ankara'da medikal estetik sertifikalı hekim. Botoks, dolgu, sıvı yüz germe ve diğer uygulamalar hakkında tarafsız bilgilendirme.",
        "address": ADRES, "geo": GEO, "telephone": "+90 538 207 05 32",
        "sameAs": ["https://maps.google.com/?cid=4412768080414819847", "https://www.doktorsitesi.com/mehmet-sahdalaman/sertifikali-medikal-estetik/ankara", "https://avesis.ogu.edu.tr/2552", "https://www.instagram.com/uzmdrmehmetsah/", "https://www.youtube.com/@sahdalaman", "https://www.linkedin.com/in/mehmet-%C5%9Fahdalaman-609371279/"],
        "alumniOf": [{"@type": "CollegeOrUniversity", "name": "Hacettepe Üniversitesi Tıp Fakültesi"},
                     {"@type": "CollegeOrUniversity", "name": "Eskişehir Osmangazi Üniversitesi Tıp Fakültesi"}],
        "hasCredential": [{"@type": "EducationalOccupationalCredential", "name": "Aile Hekimliği Uzmanlığı", "dateCreated": "2020"},
                          {"@type": "EducationalOccupationalCredential", "name": "Estetik ve Kozmetik Uygulamaları Sertifikası", "dateCreated": "2026",
                           "recognizedBy": {"@type": "GovernmentOrganization", "name": "T.C. Sağlık Bakanlığı"}}],
        **({"email": EPOSTA} if EPOSTA else {}), "telephone": "+90 538 207 05 32", "areaServed": "Ankara"}]
    s = head(f'{AD} | Ankara Medikal Estetik, Çankaya',
             "Uzm. Dr. Mehmet Şahdalaman, Ankara'da medikal estetik sertifikalı hekim. Botoks, dolgu ve sıvı yüz germe hakkında bilimsel, tarafsız bilgiler.",
             'index.html', ld, ana=True)
    s += nav('ana')
    s += f'''<main id="icerik">
<section class="hero" aria-labelledby="h1">
 <picture><source media="(max-width:760px)" srcset="img/hero-mobil.jpg"><img src="img/hero.jpg" alt="{AD}" width="1672" height="941" fetchpriority="high"></picture>
 <div class="wrap"><div class="txt">
  <p class="who">{AD} · Medikal estetik sertifikalı hekim · Ankara</p>
  <h1 id="h1">Ankara'da medikal estetik: doğru bilgi, gerçekçi beklenti</h1>
  <p>Medikal estetik sertifikalı bir hekim olarak botoks, dolgu ve sıvı yüz germe gibi uygulamaların etkilerini, sınırlarını ve risklerini sade bir dille anlatıyorum.</p>
  <p>Amacım, karar verirken elinizde doğru bilgi olması.</p>
  <div class="acts"><a class="btn gold" href="#uygulamalar">Uygulamaları inceleyin</a><a class="btn ghost" href="sik-sorulan-sorular.html">Sık sorulan sorular</a></div>
  <ul><li>{len(T)} uygulama hakkında ayrıntılı bilgi</li><li>{say(TOPLAM)} soru ve cevap</li><li>Bilimsel kaynaklara dayalı bilgiler</li></ul>
 </div></div>
</section>

<nav class="strip" aria-label="Öne çıkan konular"><ul>{strip_html}</ul></nav>

<section class="about band" id="hakkimda" aria-labelledby="h-about">
 <div class="wrap grid">
  <div class="portrait"><img src="img/doktor.jpg" alt="{AD}" width="900" height="1125" loading="lazy"></div>
  <div>
   <p class="kicker">Hakkımda</p>
   <h2 id="h-about">{AD}</h2>
   <p class="role">Medikal Estetik</p>
   <p>2016 yılında Hacettepe Üniversitesi Tıp Fakültesinden mezun oldum; 2020 yılında Eskişehir Osmangazi Üniversitesi Tıp Fakültesinde Aile Hekimliği uzmanlığımı tamamladım.</p>
   <p>2026 yılında T.C. Sağlık Bakanlığı Estetik ve Kozmetik Uygulamaları Sertifikasını aldım. Yaklaşımımın temelinde bilimsel kanıtlar, hasta güvenliği ve doğal görünüm yer alır.</p>
   <p>Bu siteyi, medikal estetik uygulamalarının faydalarını, risklerini ve sınırlılıklarını tarafsız bir bakışla aktarmak için hazırladım. Mesleki çalışmalarımı Ankara'da sürdürüyorum.</p>
   <blockquote>Her yüz kendine özgüdür. Doğru yaklaşım, doğru bilgi ve gerçekçi beklentilerle başlar.</blockquote>
   <p class="cv-link"><a class="btn line" href="ozgecmis.html">Detaylı özgeçmiş</a></p>
  </div>
 </div>
</section>

<section class="yetkin" id="yetkinlikler" aria-labelledby="h-yetkin">
 <div class="wrap">
  <p class="yt-k"><span aria-hidden="true"></span>Uzm. Dr. Mehmet Şahdalaman<span aria-hidden="true"></span></p>
  <h2 id="h-yetkin">Eğitim ve Mesleki Yetkinliklerim</h2>
  <div class="yt-div" aria-hidden="true"><span></span><i></i><span></span></div>
  <ul class="yt-list">
   <li><button type="button" class="yt-frame" data-belge="img/belge/diploma-3.jpg" data-belge-ad="2016 · Tıp Fakültesi Diploması" aria-label="Tıp Fakültesi Diploması – büyüt"><img src="img/belge/diploma-3k.jpg" srcset="img/belge/diploma-3k.jpg 1000w, img/belge/diploma-3.jpg 2000w" sizes="(max-width:760px) 92vw, 30vw" width="1000" height="707" loading="lazy" alt="Hacettepe Üniversitesi Tıp Fakültesi diploması, 2016"></button>
    <p class="yt-cap"><span>2016</span>Tıp Fakültesi Diploması<small>Hacettepe Üniversitesi</small></p></li>
   <li><button type="button" class="yt-frame" data-belge="img/belge/uzmanlik-3.jpg" data-belge-ad="2020 · Aile Hekimliği Uzmanlık Belgesi" aria-label="Aile Hekimliği Uzmanlık Belgesi – büyüt"><img src="img/belge/uzmanlik-3k.jpg" srcset="img/belge/uzmanlik-3k.jpg 1000w, img/belge/uzmanlik-3.jpg 2000w" sizes="(max-width:760px) 92vw, 30vw" width="1000" height="707" loading="lazy" alt="T.C. Sağlık Bakanlığı Aile Hekimliği uzmanlık belgesi, 2020"></button>
    <p class="yt-cap"><span>2020</span>Aile Hekimliği Uzmanlık Belgesi<small>Eskişehir Osmangazi Üniversitesi</small></p></li>
   <li><button type="button" class="yt-frame" data-belge="img/belge/sertifika-3.jpg" data-belge-ad="2026 · Estetik ve Kozmetik Uygulamaları Sertifikası" aria-label="Estetik ve Kozmetik Uygulamaları Sertifikası – büyüt"><img src="img/belge/sertifika-3k.jpg" srcset="img/belge/sertifika-3k.jpg 1000w, img/belge/sertifika-3.jpg 2000w" sizes="(max-width:760px) 92vw, 30vw" width="1000" height="707" loading="lazy" alt="T.C. Sağlık Bakanlığı Estetik ve Kozmetik Uygulamaları Sertifikası, 2026"></button>
    <p class="yt-cap"><span>2026</span>Estetik ve Kozmetik Uygulamaları Sertifikası<small>T.C. Sağlık Bakanlığı</small></p></li>
  </ul>
  <div class="yt-dots" aria-hidden="true"><span class="on"></span><span></span><span></span></div>
  <p class="yt-ipucu">Diğer belgeler için yana kaydırın</p>
 </div>
 <dialog class="belgemodal" id="belgemodal" aria-label="Belge görüntüleyici">
  <button type="button" class="bm-x" aria-label="Kapat">×</button>
  <img alt="" src="">
  <p class="bm-cap"></p>
 </dialog>
</section>

<section class="band ivory" id="uygulamalar" aria-labelledby="h-apps">
 <div class="wrap">
  <h2 class="sec-title" id="h-apps">Medikal estetik uygulamaları</h2>
  <p class="sec-lead">En çok merak edilen altı uygulama. Bir uygulamaya tıklayarak ayrıntılı bilgiye ve sık sorulan sorularına ulaşabilirsiniz.</p>
  {cards}
 </div>
</section>

<section class="band ankara-me" id="medikal-estetik-ankara" aria-labelledby="h-me">
 <div class="wrap">
  <h2 class="sec-title" id="h-me">Ankara'da medikal estetik: kısaca bilmeniz gerekenler</h2>
  <div class="me-grid">
   <div>
    <h3>Medikal estetik nedir?</h3>
    <p>Medikal estetik; botoks, dolgu, sıvı yüz germe, cilt kalitesine yönelik enjeksiyonlar ve cihaz uygulamaları gibi ameliyat gerektirmeyen ya da çok az girişim içeren işlemleri kapsar. Amaç yüzü değiştirmek değil, kişinin kendi yüz yapısıyla uyumlu, ölçülü bir iyileşme sağlamaktır. Her uygulamanın bir etki süresi, sınırı ve riski vardır; hiçbiri cerrahinin yerini tam olarak tutmaz.</p>
   </div>
   <div>
    <h3>Kim, nerede uygulamalı?</h3>
    <p>Bu işlemler tıbbi uygulamalardır ve mevzuata göre hekim tarafından, ruhsatlı bir sağlık kuruluşunda yapılır; güzellik salonları sağlık kuruluşu değildir. Uygulamadan önce muayene, kullanılacak ürünün adı ve olası yan etkiler konuşulmalıdır. Nelere dikkat etmeniz gerektiğini <a href="ankarada-medikal-estetik-hekim-secimi.html">medikal estetik hekimi seçerken nelere dikkat etmeli</a> yazısında topladım.</p>
   </div>
   <div>
    <h3>Bu site ne sunar?</h3>
    <p>Bu site bilgilendirme amaçlıdır: <a href="uygulamalar.html">{len(T)} uygulamanın</a> ne yaptığını ve neyi yapamadığını, {say(TOPLAM)} soru ve cevapla birlikte bilimsel kaynaklara dayanarak anlatıyorum. İçeriklerin nasıl hazırlandığını <a href="icerik-ilkeleri.html">içerik ilkeleri</a> sayfasında, eğitim ve sertifikalarımı <a href="ozgecmis.html">özgeçmişimde</a>, terimleri <a href="sozluk.html">sözlükte</a> bulabilirsiniz. Muayenehanem Çankaya'da, Seyranbağları'ndadır.</p>
   </div>
  </div>
 </div>
</section>

<section class="band" id="videolar" aria-labelledby="h-vid">
 <div class="wrap">
  <h2 class="sec-title" id="h-vid">Videolar</h2>
  <p class="sec-lead">Uygulamaları ve en çok sorulan soruları kısa videolarla anlatıyorum.</p>
  <div class="vid-ikili">
   <div><h3 class="vid-kaynak">YouTube</h3><div class="vids shorts uc">{vids}</div></div>
   <div><h3 class="vid-kaynak">Instagram</h3><div class="vids shorts uc">{igvids}</div></div>
  </div>
  <p class="tum-uyg"><a class="btn" href="videolar.html">Tüm videolar <span aria-hidden="true">→</span></a></p>
 </div>
</section>

<section class="bilgi-merkezi" aria-labelledby="h-faq">
 <div class="wrap bm-grid">
  <div class="bm-sol">
   <p class="bm-k">Bilgi merkezi</p>
   <h2 id="h-faq">Medikal estetik hakkında merak edilenler</h2>
   <p class="bm-sayi">{say(TOPLAM)}</p>
   <p class="bm-alt">{len(T)} medikal estetik uygulaması hakkında soru ve cevap.</p>
   <a class="bm-btn" href="sik-sorulan-sorular.html">Tüm soruları inceleyin <span aria-hidden="true">→</span></a>
  </div>
  <ul class="bm-list">{chips}</ul>
 </div>
</section>

<section class="blogsec" id="blog" aria-labelledby="h-blog">
 <div class="wrap">
  <div class="bs-bas"><h2 id="h-blog">Güncel yazılar</h2>{'<a class="bs-tum" href="blog.html">Tüm yazılar <span aria-hidden="true">→</span></a>' if YAYIN else ''}</div>
  <p class="bs-lead">Medikal estetik hakkında bilimsel kaynaklara dayalı güncel bilgiler.</p>
  <div class="pk-list">{posts}</div>
  <div class="pk-dots" aria-hidden="true"><i class="on"></i><i></i><i></i></div>
 </div>
</section>

<section class="band ivory contact" id="iletisim" aria-labelledby="h-contact">
 <div class="wrap grid">
  <div>
   <h2 class="sec-title" id="h-contact">İletişim</h2>
   <p class="sec-lead">Medikal estetik uygulamaları hakkında genel bilgi almak için formu doldurabilir ya da WhatsApp'tan yazabilirsiniz. Bu kanallar üzerinden muayene, tanı ya da tedavi önerisi yapılmaz; kişisel değerlendirme yalnızca yüz yüze muayenede mümkündür.</p>
   <div class="wabox">
    <h3>WhatsApp</h3>
    <p>Uygulamalar hakkındaki genel sorularınız için WhatsApp'tan yazabilirsiniz. WhatsApp hattı acil durum değerlendirmesi için kullanılmaz ve mesajlara anında dönüş yapılamayabilir. Lütfen sağlık bilgisi ve fotoğraf paylaşmayın.</p>
    <a class="wabtn" data-wa href="#" target="_blank" rel="noopener">{WA}WhatsApp'tan yaz</a>
    <p class="urgent"><b>Acil durumda WhatsApp'tan yazmayın.</b> Nefes darlığı, yutma güçlüğü, uygulama bölgesinde şiddetli ağrı, ciltte solukluk ya da morarma veya görme bozukluğu olursa mesaj beklemeden 112'yi arayın ya da en yakın acil servise başvurun.</p>
   </div>
   <div class="adresbox">
    <h3>Adres</h3>
    <address>{AD}<br>{ADRES_METIN}</address>
    <p><a class="btn line" href="{HARITA}" target="_blank" rel="noopener">Google Haritalar'da yol tarifi</a></p>
   </div>
  </div>
  <form class="form" id="form" novalidate>
   <h3>Soru ve bilgi formu</h3>
   <div class="f"><label for="f-ad">Adınız soyadınız</label><input id="f-ad" name="ad" autocomplete="name" required></div>
   <div class="f"><label for="f-tel">Telefon ya da e-posta</label><input id="f-tel" name="iletisim" autocomplete="tel" required></div>
   <div class="f full"><label for="f-konu">Konu</label>
    <select id="f-konu" name="konu" required><option value="">Seçin</option>{konu}<option>Diğer</option></select></div>
   <div class="f full"><label for="f-mesaj">Mesajınız</label><textarea id="f-mesaj" name="mesaj" required maxlength="1000" aria-describedby="f-uyari" placeholder="Genel sorunuzu kısaca yazın"></textarea>
    <p class="f-uyari" id="f-uyari">Lütfen hastalık, ilaç, tahlil gibi sağlık bilgilerinizi, kimlik numaranızı ve fotoğraf paylaşmayın. Form fotoğraf ya da dosya kabul etmez.</p></div>
   <label class="chk"><input type="checkbox" id="f-aydinlatma" name="aydinlatma_okundu" required><span><a href="kvkk.html">KVKK aydınlatma metnini</a> okudum.</span></label>
   <label class="chk"><input type="checkbox" id="f-kvkk" name="yurtdisi_aktarim_acik_riza" required><span>Mesajımın iletilebilmesi için ad, iletişim bilgisi ve mesajımın, sunucuları yurt dışında bulunan form ve e-posta hizmet sağlayıcılarına aktarılmasına <a href="kvkk.html#aktarim">açık rıza veriyorum</a>. Rıza vermek istemezseniz 0538 207 05 32 numaralı telefonu arayabilirsiniz.</span></label>
   <p class="msg" id="fmsg" role="status"></p>
   <button class="btn" type="submit">Gönder</button>
  </form>
 </div>
</section>
<section class="dijital" aria-labelledby="h-dij">
 <div class="wrap">
  <div class="dj-box">
   <p class="dj-k">Dijital platformlar</p>
   <h2 id="h-dij">Instagram ve YouTube'da bilgilendirici videolar</h2>
   <p class="dj-alt">Bilgilendirici içerikler ve güncel paylaşımlar.</p>
   <ul class="dj-list">
    <li><a data-ig href="https://www.instagram.com/uzmdrmehmetsah/" target="_blank" rel="noopener"><span class="dj-c">{IG}</span><span class="dj-l">Instagram</span></a></li>
    <li><a href="https://maps.google.com/?cid=4412768080414819847" target="_blank" rel="noopener" data-gprofil><span class="dj-c"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg></span><span class="dj-l">Google</span></a></li>
    <li><a data-yt href="https://www.youtube.com/@sahdalaman" target="_blank" rel="noopener"><span class="dj-c"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><rect x="2.5" y="5.5" width="19" height="13" rx="3.5"/><path d="M10 9.2v5.6l4.8-2.8z" fill="currentColor" stroke="none"/></svg></span><span class="dj-l">YouTube</span></a></li>
   </ul>
  </div>
 </div>
</section>
</main>
'''
    s += foot()
    write('index.html', s)

# ---------- uygulama sayfaları ----------
def trlow(x):
    return ('i' if x[0]=='İ' else 'ı' if x[0]=='I' else x[0].lower()) + x[1:]

def kaynak_html(slug):
    ks = KAYNAK_UYG.get(slug)
    if not ks: return ''
    li = ''.join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(a)}</a></li>' for a, u in ks)
    return f'<section class="kaynak" id="kaynaklar" aria-labelledby="h-kay"><h2 id="h-kay">Kaynaklar</h2><p>Bu sayfadaki bilgiler aşağıdaki bilimsel yayınlar ve resmî kuruluş kaynakları gözetilerek hazırlanmıştır.</p><ol>{li}</ol></section>'

def treatment(t):
    slug, ad = t['slug'], t['ad']
    adl = trlow(ad)
    url = f'{SITE}/{slug}.html'
    benzer = [x for x in T if x['grup'] == t['grup'] and x['slug'] != slug]
    benzer_html = ''.join(f'<li><a href="{x["slug"]}.html">{e(x["ad"])}</a></li>' for x in benzer)
    n = len(t['sss'])
    if n:
        faq = (f'<div class="search">{ARA}<input type="search" id="faq-ara" placeholder="Sorularda arayın, örneğin: ne kadar kalıcı" aria-label="{e(ad)} sorularında arayın"></div>'
               f'<div class="qlist" id="faq-list">{qitems(t["sss"])}<p class="empty" hidden>Aramanızla eşleşen soru bulunamadı. Farklı bir kelime deneyin ya da sorunuzu <a href="/#iletisim">formdan</a> veya WhatsApp\'tan iletin.</p></div>')
    else:
        faq = f'<div class="qlist"><p class="empty">{e(ad)} hakkındaki sorular hazırlanıyor. Merak ettiğiniz bir şey varsa <a href="/#iletisim">formdan</a> ya da WhatsApp\'tan sorabilirsiniz.</p></div>'
    ld = [
        {"@context": "https://schema.org", "@type": "MedicalWebPage", "name": t['baslik'], "description": t['aciklama'], "url": url, "inLanguage": "tr",
         "lastReviewed": UYG_GUNCELLEME, "about": {"@type": "MedicalProcedure", "name": ad},
         "author": YAZAR, "reviewedBy": YAZAR, **({"citation": [u for _, u in KAYNAK_UYG[slug]]} if KAYNAK_UYG.get(slug) else {})},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Anasayfa", "item": SITE + '/'},
            {"@type": "ListItem", "position": 2, "name": "Uygulamalar", "item": SITE + '/uygulamalar.html'},
            {"@type": "ListItem", "position": 3, "name": ad, "item": url}]},
    ]
    if n:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t['sss']]})
    s = head(t['baslik'], t['aciklama'], f'{slug}.html', ld)
    s += nav('uyg')
    s += f'''<main id="icerik">
<section class="phero">
 <div class="wrap">
  <ol class="crumbs"><li><a href="/">Anasayfa</a></li><li><a href="uygulamalar.html">Uygulamalar</a></li><li aria-current="page">{e(ad)}</li></ol>
  <h1>Ankara'da {e(adl)}</h1>
  <p class="lead">{e(t['ozet'])} Bu sayfada {e(adl)} hakkında Ankara'dan bir hekim olarak bilmeniz gerekenleri tarafsız bir dille anlatıyorum.</p>
  <dl class="facts"><div><dt>Etkisi ne zaman görülür?</dt><dd>{e(t['etki'])}</dd></div><div><dt>Ne kadar sürer?</dt><dd>{e(t['sure'])}</dd></div><div><dt>Neyi yapamaz?</dt><dd>{e(t['yapamaz'])}</dd></div></dl>
  <p class="meta">Yazan ve gözden geçiren <a href="ozgecmis.html">{AD}</a>. Son gözden geçirme {tarih_tr(datetime.date.fromisoformat(UYG_GUNCELLEME))}.</p>
 </div>
</section>
<div class="wrap page">
 <article class="art">
  {_ust_rehber(slug)}<h2 id="nedir">{e(ad)} nedir?</h2>
  <p>{e(t['nedir'])}</p>
  <h2 id="nasil">Nasıl uygulanır?</h2>
  <p>{e(t['nasil'])}</p>
  <h2 id="kimler">Kimler için uygun olabilir?</h2>
  {ul(t['kimler'])}
  <h2 id="uygun-degil">Kimler için uygun değildir?</h2>
  {ul(t['uygun_degil'])}
  <h2 id="arti-eksi">Artıları ve eksileri</h2>
  <div class="pc"><div class="plus"><h3>Artıları</h3>{ul(t['artilar'], '')}</div><div class="minus"><h3>Eksileri</h3>{ul(t['eksiler'], '')}</div></div>
  <h2 id="yan-etkiler">Olası yan etkiler</h2>
  {ul(t['yan_etkiler'])}
  <div class="warnbox"><p><b>Acil durumda:</b> uygulamadan sonra nefes darlığı, yutma güçlüğü, hızla yayılan şişlik, şiddetli ağrı, ciltte solukluk ya da morarma veya görme bozukluğu olursa beklemeden 112'yi arayın ya da en yakın acil servise başvurun.</p></div>
  <h2 id="sonrasi">Uygulama sonrası nelere dikkat edilmeli?</h2>
  {ul(t['sonrasi'])}
  {''.join(f'<h2 id="{b["id"]}">{e(b["h2"])}</h2>' + link_temizle(b['html']) for b in EK_BOLUM.get(slug, []))}
  {galeri_html(slug)}<h2 id="ankara">Ankara'da {e(adl)} yaptırmayı düşünüyorsanız</h2>
  <p>Ankara'da {e(adl)} için karar vermeden önce yalnızca fiyata ya da sosyal medyadaki görsellere bakmak yerine, uygulamanın kim tarafından, nerede ve hangi ürünle yapılacağını sormanız önemlidir.</p>
  <p>Muayenehanem Çankaya'dadır: {ADRES_METIN}. <a href="{HARITA}" target="_blank" rel="noopener">Google Haritalar'da yol tarifi</a></p>
  {ul(['Uygulamanın Sağlık Bakanlığı ruhsatlı bir sağlık kuruluşunda ve yetkili bir hekim tarafından yapıldığından emin olun', 'Kullanılacak ürünün adını ve Türkiye\'de onaylı olup olmadığını sorun', 'Muayenede beklentinizi, sağlık geçmişinizi ve kullandığınız ilaçları konuşun', 'Olası yan etkiler ve bir sorun olursa kime, nasıl ulaşacağınız hakkında bilgi alın', 'Kontrol randevusunun planlanıp planlanmadığını sorun'])}
  <div class="infobox"><p>Bu sayfa genel bilgilendirme amaçlıdır; muayene ve kişisel değerlendirmenin yerini tutmaz. Süreler ve etkiler kişiye, kullanılan ürüne ve uygulama tekniğine göre değişir.</p></div>
  {kaynak_html(slug)}
  <div class="author"><img src="img/doktor-kucuk.jpg" alt="" width="58" height="58" loading="lazy"><p><b><a href="ozgecmis.html">{AD}</a></b>{ROL}</p></div>
  <section class="faq" id="sss" aria-labelledby="h-sss">
   <div class="faqhead"><h2 id="h-sss">{e(ad)} hakkında sık sorulan sorular</h2><span class="cnt" id="faq-cnt">{soru_etiketi(t)}</span></div>
   {faq}
  </section>
 </article>
 <aside class="side" aria-label="Sayfa yan menüsü">
  <div class="box"><h3>Bu sayfada</h3><ol><li><a href="#nedir">Nedir?</a></li><li><a href="#nasil">Nasıl uygulanır?</a></li><li><a href="#kimler">Kimler için uygun?</a></li><li><a href="#uygun-degil">Kimler için uygun değil?</a></li><li><a href="#arti-eksi">Artıları ve eksileri</a></li><li><a href="#yan-etkiler">Olası yan etkiler</a></li><li><a href="#sonrasi">Uygulama sonrası</a></li>{''.join(f'<li><a href="#{b["id"]}">{e(b["kisa"])}</a></li>' for b in EK_BOLUM.get(slug, []))}<li><a href="#ankara">Ankara'da {e(adl)}</a></li>{'<li><a href="#kaynaklar">Kaynaklar</a></li>' if KAYNAK_UYG.get(slug) else ''}<li><a href="#sss">Sık sorulan sorular</a></li></ol></div>
  {f'<div class="box"><h3>{e(t["grup"])}</h3><ul>{benzer_html}</ul></div>' if benzer else ''}
  {konu_yazilari(slug)}
  <div class="box soft"><h3>Aklınıza takılan bir şey mi var?</h3><p>Bu uygulamayla ilgili sorunuzu WhatsApp'tan ya da formdan iletebilirsiniz.</p><a class="wabtn" data-wa href="#" target="_blank" rel="noopener">{WA}WhatsApp'tan yaz</a></div>
 </aside>
</div>
</main>
'''
    s += foot()
    write(f'{slug}.html', s)

# ---------- SSS sayfası ----------
def sss_page():
    tabs = ''
    for g in GR:
        tabs += f'<h3>{e(g)}</h3>' + ''.join(
            f'<button type="button" id="tab-{t["slug"]}" data-slug="{t["slug"]}" aria-controls="p-{t["slug"]}" aria-current="false">{e(t["ad"])}<small>{soru_etiketi(t)}</small></button>'
            for t in T if t['grup'] == g)
    opts = ''.join(f'<optgroup label="{e(g)}">' + ''.join(f'<option value="{t["slug"]}">{e(t["ad"])} ({soru_etiketi(t)})</option>' for t in T if t['grup'] == g) + '</optgroup>' for g in GR)
    panels = ''
    for t in T:
        body = f'<div class="qlist">{qitems(t["sss"])}</div>' if t['sss'] else f'<div class="qlist"><p class="empty">{e(t["ad"])} hakkındaki sorular hazırlanıyor.</p></div>'
        panels += (f'<section class="tpanel" id="p-{t["slug"]}" data-slug="{t["slug"]}" aria-labelledby="h-{t["slug"]}">'
                   f'<h2 id="h-{t["slug"]}">{e(t["ad"])}</h2><p class="sub">{e(t["ozet"])} <a href="{t["slug"]}.html">{e(t["ad"])} sayfasını okuyun</a></p>{body}</section>')
    s = head('Medikal Estetik Sık Sorulan Sorular | ' + AD,
             f'Botoks, dolgu, sıvı yüz germe, somon DNA, mezoterapi, lazer ve diğer medikal estetik uygulamaları hakkında {say(TOPLAM)} soru ve cevap. Uygulamaya göre seçin ya da arayın.',
             'sik-sorulan-sorular.html')
    s += nav('sss')
    s += f'''<main id="icerik">
<section class="phero">
 <div class="wrap">
  <ol class="crumbs"><li><a href="/">Anasayfa</a></li><li aria-current="page">Sık sorulan sorular</li></ol>
  <h1>Sık sorulan sorular</h1>
  <p class="lead">{len(T)} uygulama hakkında {say(TOPLAM)} soru ve cevap. Bir uygulama seçin ya da aşağıdaki kutuya yazarak tüm sorularda arayın.</p>
  <div class="search" style="max-width:720px;margin:26px 0 0">{ARA}<input type="search" id="ara" placeholder="Tüm sorularda arayın, örneğin: hamilelikte yapılır mı" aria-label="Tüm sorularda arayın"></div>
 </div>
</section>
<div class="wrap faqpage">
 <nav class="tabs" id="tabs" aria-label="Uygulamalar">{tabs}</nav>
 <div class="tsel"><label for="tsec">Uygulama seçin</label><select id="tsec">{opts}</select></div>
 <div id="paneller">
  <p class="results" id="sonuc" hidden></p>
  {panels}
  <p class="empty" id="bos" hidden>Aramanızla eşleşen soru bulunamadı. Farklı bir kelime deneyin ya da sorunuzu <a href="/#iletisim">formdan</a> veya WhatsApp'tan iletin.</p>
 </div>
</div>
</main>
'''
    s += foot()
    write('sik-sorulan-sorular.html', s)

# ---------- KVKK ve çerez politikası ----------
def kvkk():
    s = head('KVKK Aydınlatma Metni ve Çerez Politikası | ' + AD, 'Kişisel verilerin korunması hakkında aydınlatma metni ve çerez politikası.', 'kvkk.html')
    s += nav()
    s += f'''<main id="icerik">
<section class="phero"><div class="wrap"><ol class="crumbs"><li><a href="/">Anasayfa</a></li><li aria-current="page">KVKK ve çerez politikası</li></ol><h1>KVKK aydınlatma metni ve çerez politikası</h1><p class="meta">Son güncelleme {TARIH}.</p></div></section>
<div class="wrap page"><article class="art">
<h2 id="sorumlu">Veri sorumlusu</h2>
<p>6698 sayılı Kişisel Verilerin Korunması Kanunu (KVKK) kapsamında veri sorumlusu {AD}'dır (Ankara). Başvurularınız için {f'e-posta: <a href="mailto:{EPOSTA}">{EPOSTA}</a>' if EPOSTA else '<a href="/#iletisim">iletişim formunu</a> kullanabilirsiniz'}.</p>
<h2 id="veriler">Hangi verileri işliyorum?</h2>
<ul class="list"><li><b>Soru ve bilgi formu:</b> adınız soyadınız, telefon numaranız ya da e-posta adresiniz, seçtiğiniz konu, mesajınız ve onay kutularına ilişkin tercihiniz.</li><li><b>WhatsApp:</b> telefon numaranız ve yazışma içeriği.</li><li><b>Onay verirseniz:</b> siteyi nasıl kullandığınıza dair istatistiksel bilgiler (Google Analytics).</li></ul>
<p>Form ve WhatsApp yalnızca uygulamalar hakkında <b>genel bilgi</b> içindir. Bu kanallardan sağlık verisi (hastalık, ilaç, tahlil bilgisi vb.), kimlik numarası ya da fotoğraf istenmez; formda dosya ya da fotoğraf yükleme alanı yoktur. Mesajınızda yine de sağlık bilgisi yer alırsa, bu bilgi hekimlik sır saklama yükümlülüğü kapsamında yalnızca sorunuzu yanıtlamak için kullanılır, başka bir amaçla işlenmez ve aşağıdaki saklama süresi sonunda silinir. Muayene, tanı ve tedavi önerisi bu kanallar üzerinden yapılmaz.</p>
<h2 id="amac">Hangi amaçla ve hangi hukuki sebeple?</h2>
<p>İletişim bilgileriniz ve mesajınız, sorunuzu yanıtlamak ve size dönüş yapmak amacıyla, KVKK'nın 5. maddesinin 2. fıkrasının (f) bendi uyarınca temel hak ve özgürlüklerinize zarar vermemek kaydıyla veri sorumlusunun meşru menfaati hukuki sebebine dayanılarak işlenir. Verilerinizin yurt dışındaki hizmet sağlayıcılara aktarılması ise KVKK'nın 9. maddesi kapsamında açık rızanıza dayanır. Analiz çerezleri yalnızca açık rızanızla kullanılır.</p>
<h2 id="aktarim">Verileriniz kimlere aktarılır?</h2>
<p>Verileriniz satılmaz ve tanıtım ya da reklam amacıyla kullanılmaz. Aşağıdaki hizmet sağlayıcıların sunucuları yurt dışındadır (ağırlıklı olarak ABD):</p>
<ul class="list"><li><b>Form iletimi:</b> FormSubmit (formsubmit.co). Formu gönderdiğinizde bilgileriniz bu hizmet aracılığıyla e-posta olarak iletilir.</li><li><b>E-posta:</b> Google (Gmail). Form mesajları bu e-posta hesabında saklanır.</li><li><b>WhatsApp:</b> WhatsApp yazışmaları Meta Platforms tarafından sağlanan hizmet üzerinden iletilir ve WhatsApp'ın kendi gizlilik koşullarına da tabidir.</li><li><b>Google Analytics:</b> yalnızca çerez onayı verirseniz.</li></ul>
<p><b>Olası riskler:</b> Bu ülkeler için Türkiye'de bir yeterlilik kararı bulunmamaktadır; verileriniz Türkiye'deki koruma düzeyine eşdeğer bir korumaya tabi olmayabilir ve bulunduğu ülkenin mevzuatı kapsamında yetkili makamların erişimine açık olabilir.</p>
<p>Formdan yurt dışına aktarım için açık rıza vermek istemezseniz formu kullanmak zorunda değilsiniz; 0538 207 05 32 numaralı telefonu arayabilirsiniz. Kanunen yetkili kurum ve kuruluşların talebi halinde ilgili mevzuat çerçevesinde paylaşım yapılabilir.</p>
<h2 id="sure">Ne kadar süre saklanır?</h2>
<p>Form ve WhatsApp mesajları, sorunuz yanıtlandıktan sonra en geç 6 ay içinde silinir. Yasal bir saklama yükümlülüğü doğması halinde ilgili mevzuatta öngörülen süre uygulanır. Süre sona erdiğinde verileriniz silinir, yok edilir ya da anonim hale getirilir.</p>
<h2 id="haklar">Haklarınız ve başvuru</h2>
<p>KVKK'nın 11. maddesi uyarınca; kişisel verilerinizin işlenip işlenmediğini öğrenme, işlenmişse buna ilişkin bilgi talep etme, işlenme amacını ve amacına uygun kullanılıp kullanılmadığını öğrenme, yurt içinde veya yurt dışında aktarıldığı üçüncü kişileri bilme, eksik veya yanlış işlenmişse düzeltilmesini, şartları oluştuğunda silinmesini veya yok edilmesini isteme, bu işlemlerin aktarıldığı üçüncü kişilere bildirilmesini isteme, otomatik sistemlerle analiz edilmesi sonucu aleyhinize bir sonuç çıkmasına itiraz etme ve kanuna aykırı işleme nedeniyle zarara uğramanız halinde zararın giderilmesini talep etme haklarına sahipsiniz. Açık rızanızı dilediğiniz zaman geri alabilirsiniz; geri alma, o tarihe kadar yapılan işlemleri etkilemez.</p>
<p>Başvurularınızı {f'<a href="mailto:{EPOSTA}">{EPOSTA}</a> adresine' if EPOSTA else '<a href="/#iletisim">iletişim formu</a> aracılığıyla'} yazılı olarak iletebilirsiniz. Başvurunuz, Veri Sorumlusuna Başvuru Usul ve Esasları Hakkında Tebliğ uyarınca en geç 30 gün içinde ücretsiz olarak sonuçlandırılır.</p>
<h2 id="cerezler">Çerez politikası</h2>
<p>Bu site, tercihinizi hatırlamak için tarayıcınızda küçük bir kayıt tutar. Onay vermeniz halinde, sitenin nasıl kullanıldığını anlamak için Google Analytics çerezleri kullanılır; bu çerezler sağlık bilgisi toplamaz, reklam ve kişiselleştirme amacıyla kullanılmaz. Onay vermezseniz analiz çerezleri hiç yüklenmez. Tercihinizi sayfanın en altındaki "çerez tercihleri" bağlantısından istediğiniz zaman değiştirebilirsiniz.</p>
</article><aside class="side"><div class="box soft"><h3>Sorunuz mu var?</h3><p>Kişisel verilerinizle ilgili her türlü soru için e-posta ile yazabilirsiniz.</p><a class="btn" href="{f'mailto:{EPOSTA}' if EPOSTA else '/#iletisim'}">{'E-posta gönder' if EPOSTA else 'Formdan yazın'}</a></div></aside></div>
</main>
'''
    s += foot()
    write('kvkk.html', s)

def ozgecmis():
    ld = {"@context": "https://schema.org", "@type": "ProfilePage", "url": SITE + "/ozgecmis.html",
          "mainEntity": KISI}
    s = head('Detaylı Özgeçmiş | ' + AD, AD + ' – eğitim, uzmanlık, akademik çalışmalar ve Estetik ve Kozmetik Uygulamaları Sertifikası.', 'ozgecmis.html', jsonld=[ld])
    s += nav()
    s += f'''<main id="icerik">
<section class="phero"><div class="wrap"><ol class="crumbs"><li><a href="/">Anasayfa</a></li><li aria-current="page">Detaylı özgeçmiş</li></ol><h1>Detaylı özgeçmiş</h1><p class="lead">{AD} – Medikal Estetik, Ankara</p></div></section>
<div class="wrap page"><article class="art cv">
<h2 id="egitim">Eğitim ve yetkinlikler</h2>
<ol class="cv-list">
 <li><span class="cv-y">2008</span><div><strong>Mersin Fen Lisesi</strong><p>Lise eğitimi</p></div></li>
 <li><span class="cv-y">2016</span><div><strong>Hacettepe Üniversitesi Tıp Fakültesi</strong><p>Tıp Fakültesi Diploması</p></div></li>
 <li><span class="cv-y">2020</span><div><strong>Eskişehir Osmangazi Üniversitesi Tıp Fakültesi</strong><p>Aile Hekimliği Anabilim Dalı – Aile Hekimliği Uzmanlık Belgesi</p></div></li>
 <li><span class="cv-y">2026</span><div><strong>T.C. Sağlık Bakanlığı, Sağlık Hizmetleri Genel Müdürlüğü</strong><p>Estetik ve Kozmetik Uygulamaları Sertifikası (eğitim programı: 20.04.2026 – 07.05.2026; tescil tarihi: 18.05.2026)</p></div></li>
</ol>
<p><a href="/#yetkinlikler">Belgeleri görüntüleyin</a></p>
<h2 id="uzmanlik">Uzmanlık eğitimi ve akademik çalışmalar</h2>
<p>2016 yılında Hacettepe Üniversitesi Tıp Fakültesinden mezun oldum. Uzmanlık eğitimimi Eskişehir Osmangazi Üniversitesi Tıp Fakültesi Aile Hekimliği Anabilim Dalında tamamlayarak 2020 yılında Aile Hekimliği Uzmanı unvanını aldım.</p>
<p>Uzmanlık eğitimim süresince koruyucu hekimlik, kronik hastalıkların yönetimi ve bütüncül hasta değerlendirmesi alanlarında çalışmalar yürüttüm. Uzmanlık tezimi, 65 yaş üzerindeki bireylerde çoklu ilaç kullanımı ve uygunsuz ilaç kullanımı üzerine hazırladım.</p>
<p><strong>Uzmanlık tezi:</strong></p>
<ul class="list"><li>Şahdalaman M. <em>Eskişehir aile sağlığı merkezlerine başvuran 65 yaş ve üstü hastalarda çoklu ve uygunsuz ilaç kullanımı sıklığı.</em> Tıpta Uzmanlık Tezi. Eskişehir Osmangazi Üniversitesi Tıp Fakültesi, Aile Hekimliği Anabilim Dalı, 2020. Danışmanlar: Prof. Dr. İlhami Ünlüoğlu, Doç. Dr. Hüseyin Balcıoğlu. <a href="https://tez.yok.gov.tr/UlusalTezMerkezi/" target="_blank" rel="noopener">YÖK Ulusal Tez Merkezi</a>, Tez No: 648423.</li></ul>
<p>Uzmanlık tezimden üretilen ve Eskişehir'deki aile sağlığı merkezlerine başvuran 65 yaş üzeri hastalarda çoklu ve uygunsuz ilaç kullanımı sıklığını ele alan çalışmamız, 7. Güneydoğu Avrupa Aile Hekimliği Konferansı'nda (A GP/FM SEE, Ohri, 2022) özet bildiri olarak yayımlandı:</p>
<ul class="list"><li><a href="https://avesis.ogu.edu.tr/yayin/9b1774aa-f365-41b5-906d-49015bd05511/frequency-of-multipl-and-inappropriate-drug-use-in-patients-over-65-years-of-age-who-applied-to-eskisehir-family-health-centers" target="_blank" rel="noopener">Şahdalaman M., Ünlüoğlu İ. Frequency of Multiple and Inappropriate Drug Use in Patients over 65 Years of Age Who Applied to Eskisehir Family Health Centers. 7th Conference of A GP/FM SEE, 2022, s. 71.</a> (Eskişehir Osmangazi Üniversitesi akademik veri sistemi AVESİS)</li></ul>

<h2 id="estetik">Medikal estetik</h2>
<p>Mesleki gelişimimi medikal estetik alanında sürdürerek 2026 yılında T.C. Sağlık Bakanlığı Sağlık Hizmetleri Genel Müdürlüğü tarafından düzenlenen Estetik ve Kozmetik Uygulamaları Sertifikasını aldım. Bu kapsamda botulinum toksini, dermal dolgu, mezoterapi ve lazer uygulamalarına yönelik eğitimlerimi tamamladım.</p>
<h2 id="yaklasim">Yaklaşımım</h2>
<p>Medikal estetiğe yaklaşımımın temelinde bilimsel kanıtlar, hasta güvenliği, doğal görünüm, yüz anatomisine saygı ve kişiye özgü değerlendirme yer almaktadır.</p>
<p>Bu web sitesini, medikal estetik uygulamaları hakkında doğru ve anlaşılır bilgiye ulaşmak isteyen bireyler için hazırladım. Amacım, uygulamaların olası faydalarını, risklerini ve sınırlılıklarını bilimsel ve tarafsız bir bakış açısıyla aktarmaktır.</p>
<p>Mesleki çalışmalarımı Ankara'da sürdürmekteyim.</p>
<blockquote>Her yüz kendine özgüdür. Doğru yaklaşım, doğru bilgi ve gerçekçi beklentilerle başlar.</blockquote>
</article><aside class="side"><div class="box soft"><h3>İletişim</h3><p>Medikal estetik uygulamalarıyla ilgili sorularınızı iletebilirsiniz.</p><a class="btn" href="/#iletisim">İletişim</a></div></aside></div>
</main>
'''
    s += foot()
    write('ozgecmis.html', s)

def notfound():
    s = head('Sayfa bulunamadı | ' + AD, 'Aradığınız sayfa bulunamadı.', '404.html')
    s += nav()
    s += '''<main id="icerik"><section class="phero"><div class="wrap"><h1>Aradığınız sayfa bulunamadı</h1><p class="lead">Adres değişmiş ya da yanlış yazılmış olabilir. Anasayfaya dönebilir ya da sık sorulan sorularda arama yapabilirsiniz.</p><p style="margin-top:24px;display:flex;flex-wrap:wrap;gap:12px"><a class="btn" href="/">Anasayfa</a><a class="btn line" href="sik-sorulan-sorular.html">Sık sorulan sorular</a></p></div></section></main>
'''
    s += foot()
    write('404.html', s)

def icerik_ilkeleri():
    s = head('Bu sitedeki bilgiler nasıl hazırlanıyor? | ' + AD, 'Bu sitedeki uygulama sayfaları, sık sorulan sorular ve blog yazılarının hangi ilkelerle ve hangi kaynaklara dayanarak hazırlandığı.', 'icerik-ilkeleri.html')
    s += nav()
    s += f"""<main id="icerik">
<section class="phero"><div class="wrap"><ol class="crumbs"><li><a href="/">Anasayfa</a></li><li aria-current="page">İçerik ilkeleri</li></ol><h1>Bu sitedeki bilgiler nasıl hazırlanıyor?</h1><p class="lead">Sağlıkla ilgili bir bilgiye güvenebilmek için o bilginin nereden geldiğini bilmek gerekir. Bu sayfada sitedeki içeriklerin hangi ilkelerle hazırlandığını açıklıyorum.</p><p class="meta">Son güncelleme {TARIH}.</p></div></section>
<div class="wrap page"><article class="art">
<h2 id="amac">Sitenin amacı</h2>
<p>Bu site bir bilgilendirme sitesidir. Amacı, medikal estetik uygulamalarının ne olduğunu, kimlere uygun olabileceğini, sınırlarını ve risklerini tarafsız bir dille anlatmaktır. Sitedeki bilgiler tanı ya da tedavi önerisi değildir ve muayenenin yerini tutmaz.</p>
<h2 id="kaynaklar">Hangi kaynaklara dayanıyor?</h2>
<p>İçerikler hazırlanırken öncelikle şu tür kaynaklar kullanılır:</p>
<ul class="list">
<li>Hakemli tıp dergilerinde yayımlanmış klinik çalışmalar, sistematik derlemeler ve meta-analizler (PubMed / PMC üzerinden erişilebilenler),</li>
<li>Sağlık otoritelerinin yayınları ve güvenlik uyarıları (örneğin ABD Gıda ve İlaç Dairesi FDA),</li>
<li>Meslek kuruluşlarının hasta bilgilendirme metinleri (örneğin Amerikan Dermatoloji Akademisi, Amerikan Plastik Cerrahlar Derneği),</li>
<li>Türkiye'deki yasal düzenlemeler ve Sağlık Bakanlığı mevzuatı.</li>
</ul>
<p>Her blog yazısının ve uygulama sayfasının sonunda o içerikte başvurulan kaynakların listesi bağlantılarıyla birlikte yer alır. Kanıtın zayıf ya da tartışmalı olduğu konularda bu durum açıkça belirtilir.</p>
<h2 id="ilkeler">Yazım ilkeleri</h2>
<ul class="list">
<li><b>Tarafsızlık:</b> Her uygulamanın olası faydaları kadar riskleri, sınırları ve alternatifleri de anlatılır.</li>
<li><b>Vaat yok:</b> "Kesin sonuç", "garanti", "en iyi" gibi ifadeler kullanılmaz; sonuçların kişiden kişiye değiştiği vurgulanır.</li>
<li><b>Fiyat ve kampanya yok:</b> Sitede fiyat, indirim ya da kampanya bilgisi yer almaz.</li>
<li><b>Güvenlik önce:</b> Acil belirtiler ve hekime başvurulması gereken durumlar ilgili sayfalarda ayrıca belirtilir.</li>
<li><b>Sade dil:</b> Tıbbi terimler açıklanır; terimler için ayrıca bir <a href="sozluk.html">sözlük</a> bulunur.</li>
</ul>
<h2 id="sorumluluk">Kim yayımlıyor?</h2>
<p>Sitedeki içerikler, T.C. Sağlık Bakanlığı Estetik ve Kozmetik Uygulamaları Sertifikası sahibi {AD} sorumluluğunda yayımlanır. Eğitim ve mesleki geçmişim <a href="ozgecmis.html">detaylı özgeçmiş</a> sayfasında, belgelerimle birlikte yer alıyor.</p>
<h2 id="guncelleme">Güncelleme ve düzeltme</h2>
<p>Tıbbi bilgi zamanla değişir. Yeni çalışmalar ya da düzenlemeler çıktığında ilgili içerikler gözden geçirilir. Bir sayfada hata ya da eksik gördüğünüzü düşünüyorsanız <a href="/#iletisim">iletişim formundan</a> bildirebilirsiniz; gerekli düzeltme yapılır.</p>
</article></div>
</main>
"""
    s += foot()
    write('icerik-ilkeleri.html', s)

def sitemap():
    urls = [SITE + '/', SITE + '/sik-sorulan-sorular.html', SITE + '/sozluk.html'] + [f'{SITE}/{t["slug"]}.html' for t in T] + [SITE + '/kvkk.html', SITE + '/icerik-ilkeleri.html', SITE + '/ozgecmis.html', SITE + '/uygulamalar.html', SITE + '/videolar.html']
    if YAYIN:
        urls += [SITE + '/blog.html'] + [f'{SITE}/{y["slug"]}.html' for y in YAYIN]
    urls += EK_URLS
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
        f'  <url><loc>{u}</loc><lastmod>{BUGUN.isoformat()}</lastmod></url>\n' for u in urls) + '</urlset>\n'
    write('sitemap.xml', xml)
    write('robots.txt', f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')

    llms = [f'# {AD}', '', f'> {AD}, Ankara\'da çalışan, T.C. Sağlık Bakanlığı Estetik ve Kozmetik Uygulamaları Sertifikası sahibi bir hekimdir. Bu site medikal estetik uygulamaları hakkında kaynaklı, tarafsız bilgilendirme içerir; fiyat ya da kampanya bilgisi içermez.', '',
            '## Hekim', f'- [Detaylı özgeçmiş]({SITE}/ozgecmis.html): eğitim (Hacettepe Üniversitesi Tıp Fakültesi 2016; Eskişehir Osmangazi Üniversitesi Aile Hekimliği uzmanlığı 2020), sertifika ve belgeler',
            f'- [İçerik ilkeleri]({SITE}/icerik-ilkeleri.html): içeriklerin hangi kaynaklara ve ilkelere göre hazırlandığı', '',
            '## Uygulama rehberleri'] + [f'- [{t["ad"]}]({SITE}/{t["slug"]}.html): {t["ozet"]}' for t in T] + ['',
            '## Bilgi', f'- [Sık sorulan sorular]({SITE}/sik-sorulan-sorular.html)', f'- [Medikal estetik sözlüğü]({SITE}/sozluk.html)', f'- [Blog]({SITE}/blog.html)', '',
            '## Diğer diller', f'- [English]({SITE}/en/)', f'- [Deutsch]({SITE}/de/)', f'- [Русский]({SITE}/ru/)', '']
    write('llms.txt', '\n'.join(llms))

HARFLER = 'ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZ'
def trup(c):
    return {'i': 'İ', 'ı': 'I'}.get(c, c.upper())
def trkey(w):
    return [HARFLER.index(trup(c)) if trup(c) in HARFLER else 100 + ord(c) for c in w]
def tslug(w):
    tr = str.maketrans('çğıöşüÇĞİÖŞÜ', 'cgiosuCGIOSU')
    import re
    return re.sub('[^a-z0-9]+', '-', w.translate(tr).lower()).strip('-')

def sozluk():
    terms = sorted(runpy.run_path(os.path.join(B, 'sozluk.py'))['TERIMLER'], key=lambda x: trkey(x[0]))
    groups = {}
    for t in terms:
        groups.setdefault(trup(t[0][0]), []).append(t)
    letters = ''.join((f'<a href="#harf-{tslug(h) or "x"}">{h}</a>' if h in groups else f'<span>{h}</span>') for h in HARFLER)
    body = ''
    for h in HARFLER:
        if h not in groups: continue
        items = ''
        for term, defn, rel in groups[h]:
            link = f' <a class="rel" href="{rel}.html">{e(BYSLUG[rel]["ad"])} sayfası</a>' if rel in BYSLUG else ''
            items += f'<div class="term" id="{tslug(term)}"><dt>{e(term)}</dt><dd>{e(defn)}{link}</dd></div>'
        body += f'<section class="harf" id="harf-{tslug(h) or "x"}"><h2>{h}</h2><dl>{items}</dl></section>'
    ld = [{"@context": "https://schema.org", "@type": "DefinedTermSet", "name": "Medikal estetik sözlüğü", "url": SITE + '/sozluk.html', "inLanguage": "tr",
           "hasDefinedTerm": [{"@type": "DefinedTerm", "name": t, "description": d, "url": f"{SITE}/sozluk.html#{tslug(t)}"} for t, d, r in terms]}]
    s = head(f'Medikal Estetik Sözlüğü: {len(terms)} Terim ve Anlamı | ' + AD,
             f'Botoks, dolgu, hyaluronik asit, biyostimülatör, PRP, lazer, peeling ve daha fazlası: medikal estetikte geçen {len(terms)} terimin sade Türkçe açıklaması.',
             'sozluk.html', ld)
    s += nav('soz')
    s += f'''<main id="icerik">
<section class="phero">
 <div class="wrap">
  <ol class="crumbs"><li><a href="/">Anasayfa</a></li><li aria-current="page">Sözlük</li></ol>
  <h1>Medikal estetik sözlüğü</h1>
  <p class="lead">Muayenede, broşürlerde ve internette karşınıza çıkan {len(terms)} terimin sade bir dille açıklaması. Harfe tıklayın ya da aradığınız terimi yazın.</p>
  <div class="search" style="max-width:720px;margin:26px 0 0">{ARA}<input type="search" id="sozluk-ara" placeholder="Terim arayın, örneğin: hyaluronik asit" aria-label="Sözlükte arayın"></div>
  <nav class="letters" aria-label="Harfler">{letters}</nav>
 </div>
</section>
<div class="wrap glossary">
 <p class="results" id="soz-sonuc" hidden></p>
 {body}
 <p class="empty" id="soz-bos" hidden>Aradığınız terim sözlükte yok. Sorunuzu <a href="/#iletisim">formdan</a> ya da WhatsApp'tan iletebilirsiniz; sözlüğe eklerim.</p>
</div>
</main>
'''
    s += foot()
    write('sozluk.html', s)
    return len(terms)

# ---------- blog ----------
import re as _re, shutil as _sh

def tarih_tr(d):
    return f'{d.day} {AYLAR[d.month - 1]} {d.year}'

def post_kart(y):
    return (f'<article class="post"><span class="tag">{e(y["konu"])}</span><h3><a href="{y["slug"]}.html">{e(y["baslik"])}</a></h3>'
            f'<p>{e(y["ozet"])}</p><span class="d"><time datetime="{y["tarih"]}">{tarih_tr(y["_tarih"])}</time></span></article>')

def kisa_baslik(y):
    if y.get('kisa'):
        return y['kisa']
    t = y['baslik']
    if ':' in t:
        t = t.split(':')[0]
    elif '? ' in t:
        t = t.split('? ')[0] + '?'
    t = _re.sub(r"\s*\(Ankara\)$", '', t)
    t = _re.sub(r"^Ankara'da\s+", '', t)
    t = _re.sub(r",?\s+Ankara'da\s+", ' ', t)
    return t.strip()

KAPAK = {  # konu -> img/kapak/ altındaki görseller (Unsplash lisansı, ortak renk tonuyla işlendi)
    'Botoks': ['botoks'], 'Dolgu': ['dolgu'], 'Dolgu güvenliği': ['dolgu-guvenligi'],
    'Sıvı yüz germe': ['sivi-1', 'sivi-2', 'sivi-3', 'sivi-4'], 'Hasta bilgilendirme': ['hasta-bilgilendirme'],
    'Eksozom': ['eksozom'], 'Somon DNA': ['somon-dna'], 'PRP': ['prp'], 'Dermapen': ['dermapen'],
    'Saç dökülmesi': ['sac'], 'Göz altı ışık dolgusu': ['goz-alti'], 'Cilt bakımı': ['cilt-bakimi'],
    'Cilt kalitesi': ['cilt-kalitesi'], 'Kimyasal peeling': ['kimyasal-peeling'],
}
_YEDEK = ['sivi-1', 'sivi-2', 'sivi-3', 'sivi-4', 'cilt-bakimi', 'cilt-kalitesi', 'hasta-bilgilendirme']

def post_kapak(y, kullanilan):
    if y.get('kapak') and y['kapak'] not in kullanilan:  # yazıya özel kapak: img/kapak/<kapak>.webp
        kullanilan.add(y['kapak'])
        return f"img/kapak/{y['kapak']}.webp"
    havuz = KAPAK.get(y.get('konu'), [])
    if havuz:  # aynı konudaki yazılar havuzda sırayla farklı görsel alır
        i = int(_hl.md5(y['slug'].encode()).hexdigest(), 16) % len(havuz)
        havuz = havuz[i:] + havuz[:i]
    for k in havuz + _YEDEK:
        if k not in kullanilan:
            kullanilan.add(k)
            return f'img/kapak/{k}.webp'
    return f'img/kapak/{(havuz or _YEDEK)[0]}.webp'

def post_kart_ana(y, kullanilan):
    img = post_kapak(y, kullanilan)
    return (f'<article class="pk"><a class="pk-a" href="{y["slug"]}.html">'
            f'<span class="pk-img"><img src="{img}" alt="" width="1200" height="750" loading="lazy"></span>'
            f'<span class="pk-ic"><span class="pk-tag">{e(y["konu"])}</span>'
            f'<span class="pk-h">{e(kisa_baslik(y))}</span>'
            f'<span class="pk-p">{e(y["ozet"])}</span>'
            f'<time class="pk-d" datetime="{y["tarih"]}">{tarih_tr(y["_tarih"])}</time>'
            f'<span class="pk-l">Yazıyı okuyun <span aria-hidden="true">→</span></span></span></a></article>')

def konu_yazilari(slug):
    _ad = BYSLUG[slug]['ad'].lower() if slug in BYSLUG else ''
    _puan = lambda y: (0 if y.get('ilgili', [''])[0] == slug else 1 if _ad and _ad.split(' (')[0] in y['baslik'].lower() else 2)
    ys = sorted([y for y in YAYIN if slug in y.get('ilgili', [])], key=lambda y: (_puan(y), -y['_tarih'].toordinal()))[:6]
    if not ys:
        return ''
    return '<div class="box"><h3>Bu konudaki yazılar</h3><ul>' + ''.join(f'<li><a href="{y["slug"]}.html">{e(y["baslik"])}</a></li>' for y in ys) + '</ul></div>'

def link_temizle(h):
    """Henüz yayımlanmamış bir yazıya giden bağlantıyı düz metne çevirir (404 olmasın)."""
    def r(m):
        hedef = m.group(1).split('#')[0][:-5]
        return m.group(3) if hedef in BEKLEYEN else m.group(0)
    h = _re.sub(r'<a href="([a-z0-9-]+\.html(?:#[^"]*)?)"([^>]*)>(.*?)</a>', r, h, flags=_re.S)
    # dış bağlantılar yeni sekmede ve güvenli açılsın
    h = _re.sub(r'<a href="(https?://[^"]+)"(?![^>]*target=)', r'<a href="\1" target="_blank" rel="noopener"', h)
    return h

_DURAK = set('ve ile mi mı mu mü ne bir bu için nasıl neden kimlere sonrası öncesi nedir kadar olur gerekir değil uygun arasında ne zaman'.split())
def _kelimeler(y):
    return {w for w in _re.findall(r"[a-zçğıöşü]{4,}", (y['baslik'] + ' ' + y['slug'].replace('-', ' ')).lower()) if w not in _DURAK}

def benzer_yazilar(y, n=5):
    """Konu benzerliğine göre ilgili yazılar: aynı ana uygulama > ortak uygulamalar > aynı kategori > başlık kelime benzerliği."""
    ilg = y.get('ilgili', []); ana = ilg[0] if ilg else None; kw = _kelimeler(y)
    def puan(x):
        xi = x.get('ilgili', [])
        p = 0
        if ana and xi and xi[0] == ana: p += 6
        p += 2 * len(set(xi) & set(ilg))
        if x['konu'] == y['konu']: p += 1
        p += 1.5 * len(kw & _kelimeler(x))
        return p
    adaylar = [x for x in YAYIN if x['slug'] != y['slug']]
    adaylar.sort(key=lambda x: (-puan(x), -x['_tarih'].toordinal()))
    return adaylar[:n]

def blog_post(y):
    slug = y['slug']; url = f'{SITE}/{slug}.html'
    bol = ''
    toc = ''
    for i, b in enumerate(y['bolumler'], 1):
        bid = f'b{i}'
        bol += f'<h2 id="{bid}">{e(b["h2"])}</h2>\n{link_temizle(b["html"])}\n'
        toc += f'<li><a href="#{bid}">{e(b["h2"])}</a></li>'
    sss = y.get('sss', [])
    if sss:
        toc += '<li><a href="#sss">Sık sorulan sorular</a></li>'
    toc += '<li><a href="#kaynaklar">Kaynaklar</a></li>'
    kay = ''.join(f'<li><a href="{e(k["url"])}" target="_blank" rel="noopener">{e(k["ad"])}</a></li>' for k in y.get('kaynaklar', []))
    ilg = [BYSLUG[s] for s in y.get('ilgili', []) if s in BYSLUG]
    tags = ''.join(f'<a href="{t["slug"]}.html">{e(t["ad"])}</a>' for t in ilg)
    diger = benzer_yazilar(y, 5)
    diger_html = ''.join(f'<li><a href="{x["slug"]}.html">{e(x["baslik"])}</a></li>' for x in diger)
    _kul = {post_kapak(y, set()).rsplit('/', 1)[1][:-5]}
    ilgili_html = ('<section class="ilgili-y" aria-labelledby="h-ilg"><h2 id="h-ilg">İlgili yazılar</h2><div class="pk-list">'
                   + ''.join(post_kart_ana(x, _kul) for x in diger[:3]) + '</div></section>') if diger else ''
    ld = [
        {"@context": "https://schema.org", "@type": "BlogPosting", "headline": y['baslik'], "description": y['aciklama'], "url": url,
         "mainEntityOfPage": url, "inLanguage": "tr", "datePublished": y['tarih'] + 'T09:00:00+03:00', "dateModified": y['tarih'] + 'T09:00:00+03:00',
         "image": SITE + '/' + post_kapak(y, set()), "about": [{"@type": "MedicalProcedure", "name": t['ad']} for t in ilg],
         "author": YAZAR,
         "publisher": {"@type": "Organization", "name": AD, "logo": {"@type": "ImageObject", "url": SITE + '/img/logo.png'}},
         "citation": [k['url'] for k in y.get('kaynaklar', [])]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Anasayfa", "item": SITE + '/'},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + '/blog.html'},
            {"@type": "ListItem", "position": 3, "name": y['baslik'], "item": url}]},
    ]
    if sss:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": _re.sub('<[^>]+>', '', a)}} for q, a in sss]})
    sss_html = ''
    if sss:
        sss_html = ('<section class="faq" id="sss" aria-labelledby="h-sss"><div class="faqhead"><h2 id="h-sss">Sık sorulan sorular</h2></div><div class="qlist">'
                    + ''.join(f'<details><summary><span class="n">{i}.</span><span class="q">{e(q)}</span></summary><p class="a">{link_temizle(a) if "<" in a else e(a)}</p></details>' for i, (q, a) in enumerate(sss, 1))
                    + '</div></section>')
    s = head(y['baslik'], y['aciklama'], f'{slug}.html', ld)
    s += nav('blog')
    s += f'''<main id="icerik">
<section class="phero">
 <div class="wrap">
  <ol class="crumbs"><li><a href="/">Anasayfa</a></li><li><a href="blog.html">Blog</a></li><li aria-current="page">{e(y['konu'])}</li></ol>
  <h1>{e(y['baslik'])}</h1>
  <p class="lead">{e(y['ozet'])}</p>
  <p class="meta">Yazan {AD}. Yayın tarihi <time datetime="{y['tarih']}">{tarih_tr(y['_tarih'])}</time>.</p>
 </div>
</section>
<div class="wrap page">
 <article class="art">
  {f'<p class="ana-rehber">Bu yazı, <a href="{ilg[0]["slug"]}.html">{e(ilg[0]["ad"])} rehberinin</a> bir parçasıdır. Uygulamanın ne olduğu, kimlere uygun olduğu, riskleri ve sık sorulan sorular o sayfada bir arada.</p>' if ilg and y.get('konu') != 'Hasta bilgilendirme' else ''}
  {bol}
  {f'<p class="tags">İlgili uygulama sayfaları: {tags}</p>' if tags else ''}
  {sss_html}
  <section class="kaynak" id="kaynaklar" aria-labelledby="h-kay"><h2 id="h-kay">Kaynaklar</h2><ol>{kay}</ol></section>
  <div class="infobox"><p>Ben {AD}; medikal estetik sertifikalı bir hekimim. Bu yazı yalnızca genel bilgilendirme amacıyla hazırlanmıştır (<a href="icerik-ilkeleri.html">içerik ilkeleri</a>); tanı, tedavi önerisi ya da bir uygulamaya davet değildir ve muayenenin yerini tutmaz. Kendi durumunuz için mutlaka yüz yüze bir hekim değerlendirmesi alın. Acil bir belirti yaşıyorsanız 112'yi arayın ya da en yakın acil servise başvurun.</p></div>
  <div class="author"><img src="img/doktor-kucuk.jpg" alt="" width="58" height="58" loading="lazy"><p><b>{AD}</b>{ROL}, Ankara</p></div>
 </article>
 {ilgili_html}
 <aside class="side" aria-label="Yazı yan menüsü">
  <div class="box"><h3>Bu yazıda</h3><ol>{toc}</ol></div>
  {f'<div class="box"><h3>Diğer yazılar</h3><ul>{diger_html}</ul></div>' if diger else ''}
  <div class="box soft"><h3>Aklınıza takılan bir şey mi var?</h3><p>Bu konudaki sorunuzu WhatsApp'tan ya da <a href="/#iletisim">formdan</a> iletebilirsiniz.</p><a class="wabtn" data-wa href="#" target="_blank" rel="noopener">{WA}WhatsApp'tan yaz</a></div>
 </aside>
</div>
</main>
'''
    s += foot()
    write(f'{slug}.html', s)

def blog_index():
    ld = [{"@context": "https://schema.org", "@type": "Blog", "name": f'{AD} blog', "url": SITE + '/blog.html', "inLanguage": "tr",
           "author": YAZAR,
           "blogPost": [{"@type": "BlogPosting", "headline": y['baslik'], "url": f'{SITE}/{y["slug"]}.html', "datePublished": y['tarih'] + 'T09:00:00+03:00'} for y in YAYIN]}]
    s = head(f'Blog: Ankara medikal estetik yazıları | {AD}', 'Ankara\'da botoks, dolgu, sıvı yüz germe, eksozom ve somon DNA hakkında kaynaklı, tarafsız bilgilendirme yazıları. Artılar, eksiler ve riskler.', 'blog.html', ld)
    s += nav('blog')
    kart = ''.join(post_kart(y) for y in YAYIN) or '<p>Yazılar çok yakında burada olacak.</p>'
    s += f'''<main id="icerik">
<section class="phero"><div class="wrap">
 <ol class="crumbs"><li><a href="/">Anasayfa</a></li><li aria-current="page">Blog</li></ol>
 <h1>Blog</h1>
 <p class="lead">Medikal estetik uygulamaları hakkında, bilimsel kaynaklara dayanan bilgilendirme yazıları. Her yazıda artıları, eksileri ve riskleri aynı açıklıkla anlatıyorum.</p>
</div></section>
<div class="wrap" style="padding-block:clamp(36px,5vw,64px)"><div class="posts bloglist">{kart}</div></div>
</main>
'''
    s += foot()
    write('blog.html', s)

_UST = {'masseter-botoksu': ('botoks', 'botoks', 'Botoksun'), 'terleme-botoksu': ('botoks', 'botoks', 'Botoksun'),
        'goz-alti-isik-dolgusu': ('dolgu', 'dolgu', 'Dolgu uygulamalarının'), 'dudak-dolgusu': ('dolgu', 'dolgu', 'Dolgu uygulamalarının'), 'cene-dolgusu': ('dolgu', 'dolgu', 'Dolgu uygulamalarının'), 'ameliyatsiz-burun-estetigi': ('dolgu', 'dolgu', 'Dolgu uygulamalarının')}
def _ust_rehber(slug):
    if slug not in _UST:
        return ''
    hedef, ad, ilg = _UST[slug]
    return (f'<p class="ana-rehber">Bu uygulama bir {ad} uygulamasıdır. {ilg} genel olarak ne olduğu, etki süresi, '
            f'riskleri ve kimlere uygun olmadığı <a href="{hedef}.html">Ankara\'da {ad} rehberinde</a> bir arada anlatılıyor.</p>\n  ')

def statik_kopyala():
    if not STATIK or os.path.abspath(STATIK) == os.path.abspath(O):
        return
    for f in ('site.css', 'site.js', 'CNAME', 'favicon.ico'):
        p = os.path.join(STATIK, f)
        if os.path.exists(p):
            _sh.copy2(p, os.path.join(O, f))
    if os.path.isdir(os.path.join(STATIK, 'img')):
        _sh.copytree(os.path.join(STATIK, 'img'), os.path.join(O, 'img'), dirs_exist_ok=True)

def google_yorumlari():
    """google_yorumlar.json -> site/google-yorumlar.json (ad + soyadının baş harfi, metin, puan)"""
    kaynak = os.path.join(B, 'google_yorumlar.json')
    if not os.path.exists(kaynak):
        return 0
    import json as _j
    veri = _j.load(open(kaynak, encoding='utf-8'))
    def kisalt(ad):
        p = ad.split()
        if not p:
            return 'Google kullanıcısı'
        ilk = p[0][:1].upper() + p[0][1:].lower() if p[0].isupper() else p[0][:1].upper() + p[0][1:]
        return ilk + (' ' + p[-1][:1].upper() + '.' if len(p) > 1 else '')
    cikti = [{'ad': kisalt(a), 'puan': pu, 'metin': m} for a, pu, _t, m in veri]
    cikti.sort(key=lambda x: (not x['metin'], -len(x['metin']) if len(x['metin']) < 400 else 0))
    with open(os.path.join(O, 'google-yorumlar.json'), 'w', encoding='utf-8') as f:
        _j.dump({'puan': GOOGLE_PUAN, 'sayi': GOOGLE_YORUM, 'tarih': BUGUN.isoformat(), 'yorumlar': cikti}, f, ensure_ascii=False)
    return len(cikti)

if __name__ == '__main__':
    os.makedirs(O, exist_ok=True)
    statik_kopyala()
    for y in YAYIN:
        blog_post(y)
    blog_index()
    print('blog yayında', len(YAYIN), 'bekleyen', len(BEKLEYEN), 'bugün', BUGUN)
    print('sözlük', sozluk())
    index()
    for t in T:
        treatment(t)
    sss_page()
    kvkk()
    icerik_ilkeleri()
    ozgecmis()
    uygulamalar_sayfa()
    videolar_sayfa()
    notfound()
    runpy.run_path(os.path.join(B, 'cokdil.py'), init_globals=globals())
    sitemap()
    print('uygulama', len(T), 'toplam soru', TOPLAM, 'soru dosyası olan', sum(1 for t in T if t['sss']))
