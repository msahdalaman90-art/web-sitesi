# Blog yazım kuralları (drmehmetsahdalaman.com)

Site: Uzm. Dr. Mehmet Şahdalaman — medikal estetik sertifikalı hekim (aile hekimliği uzmanı), Ankara. Bilgilendirme sitesi, satış sitesi değil.

## Zorunlu kurallar
- Önce açık kaynak araştırması yap (WebSearch/WebFetch: PubMed/PMC derlemeleri, FDA/AAD/ASPS/Cleveland Clinic gibi güvenilir kaynaklar). Uydurma çalışma, istatistik, alıntı, unvan YOK.
- Türkiye sağlık tanıtım yönetmeliği: fiyat, indirim, kampanya, "en iyi", üstünlük iddiası, garanti sonuç, öncesi/sonrası vaadi, randevu çağrısı YOK. Hasta yorumu/teşekkür YOK.
- Dürüst ve dengeli: faydalar kadar sınırlar, riskler, kimlere uygun olmadığı. Acil belirtilerde 112 / acil servis.
- Ankara odaklı SEO: başlıkta ya da ilk cümlede doğal "Ankara" geçsin, gövdede 1–2 doğal geçiş. Doldurma yok. Başlık 50–65 karakter, meta açıklama (aciklama) 140–160 karakter.
- Sıcak hekim sesi, yeri gelince birinci tekil şahıs. 900–1200 kelime, 5–8 H2, kısa paragraflar, bazı listeler.
- Kapanıştaki "aile hekimliği uzmanıyım / bilgi amaçlıdır" notunu YAZMA (şablon otomatik ekliyor).
- Doktorun kendi pratiği hakkında kesin cümle kurma (ör. "ben şunu kullanırım"); genel ifadeler kullan ("muayenede genellikle şu değerlendirilir").

## Nitelik kuralları (Aralık 2026 güncellemesi — sayı değil nitelik)
- Her yazı tek bir uygulamaya ve tek bir somut okuyucu sorusuna odaklanır (ör. "göz altı dolgusundan sonra şişlik ne kadar sürer?"). Genel "X nedir" yazılarını tekrarlama; ilgili uygulama sayfasına bağlantı ver.
- Her önemli tıbbi iddia (süre, oran, risk, kontrendikasyon) metin içinde bir kaynağa bağlanır. Mümkünse sistematik derleme, meta-analiz, uzlaşı raporu veya resmî kuruluş (FDA, AAD, ASPS, Sağlık Bakanlığı) tercih edilir; tek vaka raporu tek başına dayanak olmaz.
- Kanıt düzeyini dürüstçe ama sakin bir dille belirt ("araştırmalar sınırlıdır" gibi); sansasyonel ya da korkutucu başlık ve cümle kullanma.
- Özgün değer kat: kopyalanmış genel bilgi yerine, okuyucunun karar vermesine yardım eden kontrol listesi, karşılaştırma tablosu ya da "muayenede sorulacak sorular" gibi pratik bir bölüm ekle.
- Sayfadaki SSS sayısını artırma; mevcut cevapları daha net ve kaynaklı hale getirmek önceliklidir.
- Her yazının sonundaki kaynaklar listesi en az 3 kaynak içerir ve hepsi gerçekten açılıp okunmuş olmalıdır.

## İç bağlantı (her yazıda en az 6, göreli href)
- Uygulama sayfaları: botoks.html, masseter-botoksu.html, terleme-botoksu.html, dolgu.html, goz-alti-isik-dolgusu.html, ameliyatsiz-burun-estetigi.html, sivi-yuz-germe.html, genclik-asisi.html, somon-dna.html, kolajen-asisi.html, eksozom.html, mezoterapi.html, prp.html, cene-alti-yag-eritme.html, kimyasal-peeling.html, dermapen.html, medikal-cilt-bakimi.html, lazer.html, hifu.html, radyofrekans.html, ip-aski.html
- SSS: sik-sorulan-sorular.html#<slug> ve <slug>.html#sss
- Sözlük: sozluk.html#<terim-slug> (terim metni küçük harf ASCII: ç→c ğ→g ı/İ→i ö→o ş→s ü→u, harf/rakam dışı → "-", baş/son tire yok). Terimleri /home/claude/build/sozluk.py içinden kontrol et; listede olmayan terime bağlantı verme.
- İletişim: index.html#iletisim
- Mevcut blog yazıları (<slug>.html): ankarada-eksozom-tedavisi-nedir, ankarada-medikal-estetik-hekim-secimi, ankarada-somon-dna-nedir, botoks-yaptirmadan-once-sorulacak-sorular, dolgu-sonrasi-acil-belirtiler, eksozom-bilimsel-kanit-ne-diyor, eksozom-dermapen-lazer-kombinasyonu, eksozom-sac-dokulmesi, eksozom-urun-secimi-ve-guvenlik, goz-alti-isik-dolgusu-kimlere-uygun-degil, ip-aski-mi-sivi-yuz-germe-mi, sivi-yuz-germe-mi-cerrahi-yuz-germe-mi, sivi-yuz-germe-nedir-kimlere-uygun, sivi-yuz-germe-oncesi-ve-sonrasi, sivi-yuz-germede-kullanilan-urunler, somon-dna-akne-izi-ve-cilt-kalitesi, somon-dna-goz-alti, somon-dna-kac-seans-ne-zaman-etki, somon-dna-kimler-yaptiramaz, somon-dna-ve-genclik-asisi-farki
- Bu partideki yeni yazılar da birbirine bağlanabilir (aşağıdaki tam listeden). Henüz yayınlanmamış yazıya giden bağlantı şablon tarafından otomatik düz metne çevrilir; sorun değil.
- Mevcut yazıların konusunu tekrar etme; gerekirse onlara bağlantı ver.

## Dış kaynak (her yazıda 3–6)
- Açıp okuduğun gerçek, güvenilir URL'ler; metin içinde <a href="URL" target="_blank" rel="noopener">…</a> ve "kaynaklar" listesinde. Klinik reklam sayfası yok. Kopyalama yok, kendi cümlelerinle anlat.

## Çıktı biçimi
/home/claude/build/blog/<slug>.py — ORNEK_FORMAT.md ile aynı: YAZI = {slug, tarih, baslik, aciklama, konu, ilgili:[uygulama slugları], ozet, bolumler:[{h2, html}], sss:[(soru, cevap)] 4–6, kaynaklar:[{ad, url}]}
Doğrula: python3 -I -c "import runpy,sys; y=runpy.run_path(sys.argv[1])['YAZI']; print(y['slug'], y['tarih'], len(y['bolumler']), len(y['kaynaklar']))" <dosya>
Başka dosyaya dokunma.

## Bu partinin tam listesi (tarih — slug)
2026-12-26 sivi-yuz-germe-kac-yasinda-yapilir
2026-12-27 sivi-yuz-germe-ne-kadar-kalici
2026-12-28 alin-botoksu-dogal-sonuc
2026-12-29 sivi-yuz-germe-agrili-mi
2026-12-30 sivi-yuz-germe-mi-yanak-dolgusu-mu
2026-12-31 kaz-ayagi-botoksu
2027-01-01 sivi-yuz-germe-ve-cene-hatti
2027-01-02 sivi-yuz-germe-ve-botoks-birlikte
2027-01-03 masseter-botoksu-ve-dis-sikma
2027-01-04 erkeklerde-sivi-yuz-germe
2027-01-05 sivi-yuz-germe-sonrasi-sislik-ve-morarma
2027-01-06 dudak-dolgusu-dogal-gorunum
2027-01-07 sivi-yuz-germe-riskleri-ve-damar-tikanikligi
2027-01-08 sivi-yuz-germe-hiyaluronidaz-ile-eritme
2027-01-09 burun-dolgusu-riskleri
2027-01-10 sivi-yuz-germe-mi-hifu-mu
2027-01-11 sivi-yuz-germe-mi-radyofrekans-mi
2027-01-12 sac-dokulmesinde-mezoterapi
2027-01-13 sivi-yuz-germede-kanul-mu-igne-mi
2027-01-14 sivi-yuz-germede-dogal-gorunum
2027-01-15 yuzde-prp-ne-yapar
2027-01-16 sivi-yuz-germe-hastaliklar-ve-ilaclar
2027-01-17 sivi-yuz-germe-orta-yuz-ve-goz-alti
2027-01-18 dermapen-ve-akne-izleri
2027-01-19 sivi-yuz-germe-tekrar-ve-bakim
2027-01-20 sivi-yuz-germe-ve-biyostimulanlar
2027-01-21 kisin-kimyasal-peeling
2027-01-22 kilo-verme-sonrasi-sivi-yuz-germe
2027-01-23 sivi-yuz-germe-oncesi-yuz-analizi
2027-01-24 estetik-uygulamalarda-gunes-korumasi


## Kapak görseli
- Her yeni yazıya konuya özel bir kapak görseli hazırlanır ve `img/kapak/<ad>.webp` olarak yüklenir; yazı dosyasına `"kapak": "<ad>"` eklenir.
- Görsel 1200×750 (16:10), aydınlık beyaz-bej klinik tonda; aynı renk ayarı uygulanır (saturate .85, brightness 1.04, contrast .96, sepia .08).
- Öncesi-sonrası fotoğrafı, sonuç vaadi, marka/logo ve tanınabilir kamu figürü kullanılmaz. Ücretsiz ticari lisanslı kaynak (ör. Unsplash) tercih edilir.
