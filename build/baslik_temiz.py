import re
KORU = {'ankarada-medikal-estetik-hekim-secimi'}
OZEL = {
 'sivi-yuz-germe-nedir-kimlere-uygun': 'Sıvı Yüz Germe Kimlere Uygun, Kimlere Değil?',
 'ankarada-somon-dna-nedir': 'Polinükleotid ve PDRN: Somon DNA Terimleri Ne Anlama Geliyor?',
 'ankarada-eksozom-tedavisi-nedir': 'Eksozom Ürünleri Neden Farklı? Bilinenler ve Bilinmeyenler',
 'eksozom-bilimsel-kanit-ne-diyor': 'Eksozom Araştırmaları: Kanıt Düzeyi ve Güvenlik Uyarıları',
 'sivi-yuz-germe-dolgu-neden-azalir': 'Dolgu Azalırken Yüzde Ne Olur? Kalıcı Olmamanın Avantajı',
 'sivi-yuz-germe-ne-kadar-kalici': 'Sıvı Yüz Germe Ne Kadar Kalıcı? Ürüne Göre Süreler',
 'somon-dna-ve-genclik-asisi-farki': 'Somon DNA ve Gençlik Aşısı Farkı: Tarafsız Bir Karşılaştırma',
 'sivi-yuz-germe-kac-yasinda-yapilir': 'Sıvı Yüz Germe Kaç Yaşında Yapılır? Bir Hekim Notu',
 'goz-alti-isik-dolgusu-kimlere-uygun-degil': 'Göz Altı Işık Dolgusu Kimlere Uygun Değil?',
 'ip-aski-mi-sivi-yuz-germe-mi': 'İp Askı mı Sıvı Yüz Germe mi? Farklar ve Sınırlar',
 'sivi-yuz-germe-ve-cene-hatti': 'Sıvı Yüz Germede Çene Hattı ve Çene Ucu',
 'alin-botoksu-dogal-sonuc': 'Alın Botoksu ve Doğal İfade: Kaş Düşmesi Riski',
 'kaz-ayagi-botoksu': 'Kaz Ayağı Botoksu: Göz Kenarı Çizgileri İçin Rehber',
 'sivi-yuz-germe-agrili-mi': 'Sıvı Yüz Germe Ağrılı mı? Uyuşturma ve Seans Süreci',
 'sivi-yuz-germe-mi-yanak-dolgusu-mu': 'Sıvı Yüz Germe mi, Yanak Dolgusu mu? Farkı Ne?',
 'sivi-yuz-germe-ve-botoks-birlikte': 'Sıvı Yüz Germe ve Botoks Birlikte: Neden, Ne Sırayla?',
 'masseter-botoksu-ve-dis-sikma': 'Masseter Botoksu ve Diş Sıkma: Bilinmesi Gerekenler',
 'erkeklerde-sivi-yuz-germe': 'Erkeklerde Sıvı Yüz Germe: Maskülen ve Doğal Sonuç',
}
def temiz(slug, b):
    if slug in KORU: return b
    if slug in OZEL: return OZEL[slug]
    b = re.sub(r"^Ankara'da ", '', b)
    b = re.sub(r"\s*\(Ankara\)$", '', b)
    b = b.replace("Ankara'da ", '')
    return b[0].upper()+b[1:]
