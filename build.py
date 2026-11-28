#!/usr/bin/env python3
"""Katre su deposu sitesi. python3 build.py ile docs/ altına üretir."""
import json, os, re, shutil, time
VER = str(int(time.time()))
from pathlib import Path

ROOT = Path(__file__).parent
DIST = Path(os.environ["KATRE_CIKTI"]) if os.environ.get("KATRE_CIKTI") else ROOT / "docs"
SITE = "https://www.katresudeposu.com"
PHONE = "+90 (536) 027 68 66"
TEL = "+905360276866"
WA = "https://wa.me/905360276866?text=" + "Merhaba%2C%20su%20deposu%20temizli%C4%9Fi%20i%C3%A7in%20bilgi%20almak%20istiyorum."
MAIL = "info@katresudeposu.com"
FIRM = "Katre Su Deposu Temizliği ve Yalıtımı"
DEMO = True  # yayına alınırken False yap (noindex kalkar)

# ---------- ikonlar ----------
def ic(name):
    p = {
        "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
        "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
        "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
        "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
        "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
        "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
        "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
        "tank": '<ellipse cx="12" cy="5" rx="7" ry="2.5"/><path d="M5 5v13c0 1.4 3.1 2.5 7 2.5s7-1.1 7-2.5V5"/><path d="M5 12c0 1.4 3.1 2.5 7 2.5s7-1.1 7-2.5"/><path d="M12 15.8c0 0-1.6 1.8-1.6 2.7a1.6 1.6 0 0 0 3.2 0c0-.9-1.6-2.7-1.6-2.7z"/>',
        "spray": '<path d="M9 21V11h6v10z"/><path d="M10 11V7h4v4"/><path d="M14 8h3"/><path d="M19 5.5v.01M21 8v.01M19 10.5v.01M16.5 4v.01"/>',
        "layers": '<path d="M12 3 2.5 8 12 13l9.5-5z"/><path d="m2.5 12.5 9.5 5 9.5-5"/><path d="m2.5 17 9.5 5 9.5-5"/>',
        "wrench": '<path d="M14.7 6.3a4 4 0 0 0-5.2 5.2L3.6 17.4a1.4 1.4 0 0 0 0 2l1 1a1.4 1.4 0 0 0 2 0l5.9-5.9a4 4 0 0 0 5.2-5.2l-2.6 2.6-2.4-.6-.6-2.4z"/>',
        "search": '<circle cx="11" cy="11" r="6.5"/><path d="m20 20-4.4-4.4"/>',
        "drain": '<path d="M4 4h16v6a8 8 0 0 1-16 0z"/><path d="M12 18v3M8 8h8"/><path d="M9 12c1 1 5 1 6 0"/>',
        "jet": '<path d="M3 15h7l2-3h3"/><path d="M15 12h6M15 9l6-2M15 15l6 2"/><path d="M5 15v4h4"/>',
        "shield": '<path d="M12 3 4.5 6v5.5c0 4.6 3.2 8 7.5 9.5 4.3-1.5 7.5-4.9 7.5-9.5V6z"/><path d="m8.5 12 2.5 2.5 4.5-5"/>',
        "doc": '<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M10 12h5M10 16h5"/>',
        "camera": '<path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/>',
        "calendar": '<rect x="4" y="5" width="16" height="16" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/>',
        "drop": '<path d="M12 3s6.5 7.2 6.5 11.5a6.5 6.5 0 0 1-13 0C5.5 10.2 12 3 12 3z"/>',
        "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.6-3.6 3.2-5.5 6.5-5.5s5.9 1.9 6.5 5.5"/><path d="M16 4.6a3.5 3.5 0 0 1 0 6.8M18 14.8c2 .6 3.2 2.3 3.5 5.2"/>',
        "key": '<circle cx="8" cy="14" r="4"/><path d="m11 11 9-9M17 5l2 2M15 7l2 2"/>',
        "bell": '<path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4z"/><path d="M10 21h4"/>',
        "bolt": '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
    }[name]
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'

WA_ICON = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.04 2a9.9 9.9 0 0 0-8.5 14.98L2 22l5.17-1.5A9.9 9.9 0 1 0 12.04 2zm0 18.1a8.2 8.2 0 0 1-4.2-1.15l-.3-.18-3.07.9.92-3-.2-.31a8.2 8.2 0 1 1 6.85 3.74zm4.5-6.14c-.25-.12-1.46-.72-1.69-.8-.23-.08-.39-.12-.55.12-.16.25-.63.8-.78.97-.14.16-.29.18-.53.06a6.7 6.7 0 0 1-3.32-2.9c-.25-.43.25-.4.71-1.33.08-.16.04-.3-.02-.42-.06-.12-.55-1.33-.76-1.82-.2-.48-.4-.41-.55-.42h-.47a.9.9 0 0 0-.65.3 2.7 2.7 0 0 0-.85 2.02c0 1.19.87 2.34.99 2.5.12.16 1.7 2.6 4.13 3.65 1.53.66 2.13.72 2.9.6.47-.07 1.46-.6 1.66-1.17.2-.58.2-1.07.14-1.17-.06-.1-.22-.16-.47-.28z"/></svg>'

LOGO = '''<svg viewBox="0 0 120 120" aria-hidden="true">
<circle cx="60" cy="60" r="56" fill="#fff" stroke="#0a2347" stroke-width="5"/>
<path d="M18 66a42 42 0 0 1 68-37" fill="none" stroke="#46aaeb" stroke-width="4" stroke-linecap="round"/>
<path d="M102 54a42 42 0 0 1-60 40" fill="none" stroke="#bfe2f8" stroke-width="4" stroke-linecap="round"/>
<path d="M60 24 85 33v22c0 17-11 28-25 34-14-6-25-17-25-34V33z" fill="#eef6fc" stroke="#16417c" stroke-width="4" stroke-linejoin="round"/>
<path d="M60 38s12 14 12 23a12 12 0 0 1-24 0c0-9 12-23 12-23z" fill="#2a93d8"/>
<path d="M54 62a6 6 0 0 0 5 6" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"/>
<path d="M95 30l1.6 4 4 1.6-4 1.6-1.6 4-1.6-4-4-1.6 4-1.6z" fill="#46aaeb"/>
</svg>'''

def brand(dark=False):
    return f'<a href="index.html" class="brand" aria-label="Katre anasayfa">{LOGO}<span><b>KATRE</b><small>Su Deposu Temizliği</small></span></a>'

# ---------- dalgalar ----------
def waves(fill="#0a2347", fill2="#16417c"):
    a = "M0 20 Q 90 0 180 20 " + "".join(f"T {360+180*i} 20 " for i in range(15)) + "V40 H0Z"
    b = "M0 20 Q 120 40 240 20 " + "".join(f"T {480+240*i} 20 " for i in range(11)) + "V40 H0Z"
    return (f'<svg class="wave" viewBox="0 0 2880 40" preserveAspectRatio="none"><path d="{a}" fill="{fill}"/></svg>'
            f'<svg class="wave wave2" viewBox="0 0 2880 40" preserveAspectRatio="none"><path d="{b}" fill="{fill2}"/></svg>')
WAVES = waves()

# ---------- hero çizimi ----------
HERO_ART = '''<svg viewBox="0 0 560 480" role="img" aria-label="Su deposu temizlik aşamalarını gösteren çizim">
<defs>
 <linearGradient id="wg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#46aaeb" stop-opacity=".75"/><stop offset="1" stop-color="#2a93d8" stop-opacity=".25"/></linearGradient>
 <clipPath id="inner"><rect x="92" y="132" width="336" height="248" rx="10"/></clipPath>
</defs>
<rect x="72" y="112" width="376" height="288" rx="20" fill="#16417c" stroke="#46aaeb" stroke-opacity=".5" stroke-width="2"/>
<rect x="92" y="132" width="336" height="248" rx="10" fill="#071a36"/>
<g clip-path="url(#inner)">
 <g class="wave"><path d="M40 238q25-12 50 0t50 0 50 0 50 0 50 0 50 0 50 0 50 0 50 0V400H40z" fill="url(#wg)"/></g>
 <path d="M92 380v-14q40-12 80-4t90 2 90-6 76 6V380z" fill="#5a7392" opacity=".55"/>
 <circle cx="180" cy="300" r="4" fill="#bfe2f8" opacity=".6"/><circle cx="196" cy="326" r="2.5" fill="#bfe2f8" opacity=".5"/><circle cx="340" cy="290" r="3" fill="#bfe2f8" opacity=".55"/><circle cx="360" cy="320" r="5" fill="#bfe2f8" opacity=".35"/>
 <g stroke="#46aaeb" stroke-opacity=".7" stroke-width="2.2" stroke-linecap="round" stroke-dasharray="2 8">
  <path d="M318 182 428 150"/><path d="M318 186 428 182"/><path d="M318 190 428 214"/>
 </g>
</g>
<g stroke="#9cc2e8" stroke-width="3" stroke-linecap="round"><path d="M118 132v214M140 132v214"/><path d="M118 156h22M118 180h22M118 204h22M118 228h22M118 252h22M118 276h22M118 300h22M118 324h22"/></g>
<rect x="224" y="98" width="88" height="18" rx="5" fill="#2a93d8"/>
<path d="M268 60v40" stroke="#bfe2f8" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M268 100 312 182" stroke="#fff" stroke-width="5" stroke-linecap="round"/>
<circle cx="314" cy="186" r="6" fill="#46aaeb"/>
<rect x="18" y="160" width="58" height="16" rx="4" fill="#16417c" stroke="#46aaeb" stroke-opacity=".5"/>
<rect x="444" y="358" width="78" height="16" rx="4" fill="#16417c" stroke="#46aaeb" stroke-opacity=".5"/>
<path class="drip" d="M512 380s5 6 5 9a5 5 0 0 1-10 0c0-3 5-9 5-9z" fill="#46aaeb"/>
<g font-family="Inter,sans-serif" font-size="13" font-weight="600" fill="#0a2347">
 <g><path d="M420 168 470 70" stroke="#bfe2f8" stroke-width="1.5"/><circle cx="420" cy="168" r="4" fill="#bfe2f8"/>
  <rect x="380" y="38" width="176" height="36" rx="18" fill="#fff"/><text x="468" y="61" text-anchor="middle">Basınçlı yıkama</text></g>
 <g><path d="M430 270 470 262" stroke="#bfe2f8" stroke-width="1.5"/><circle cx="430" cy="270" r="4" fill="#bfe2f8"/>
  <rect x="404" y="244" width="152" height="36" rx="18" fill="#fff"/><text x="480" y="267" text-anchor="middle">Dezenfeksiyon</text></g>
 <g><path d="M260 372 250 430" stroke="#bfe2f8" stroke-width="1.5"/><circle cx="260" cy="372" r="4" fill="#bfe2f8"/>
  <rect x="150" y="424" width="200" height="36" rx="18" fill="#fff"/><text x="250" y="447" text-anchor="middle">Tortu ve çamur alımı</text></g>
 <g><path d="M92 250 40 300" stroke="#bfe2f8" stroke-width="1.5"/><circle cx="92" cy="250" r="4" fill="#bfe2f8"/>
  <rect x="4" y="296" width="150" height="36" rx="18" fill="#fff"/><text x="79" y="319" text-anchor="middle">Yalıtım kaplama</text></g>
</g>
</svg>'''

def banner(icon, label):
    return f'''<div class="figure"><svg viewBox="0 0 800 300" aria-hidden="true">
<defs><radialGradient id="bg{icon}" cx=".8" cy=".2" r=".9"><stop offset="0" stop-color="#1a4f93"/><stop offset="1" stop-color="#071a36"/></radialGradient></defs>
<rect width="800" height="300" fill="url(#bg{icon})"/>
<g fill="none" stroke="#46aaeb" stroke-opacity=".25" stroke-width="2">
<path d="M0 220q50-22 100 0t100 0 100 0 100 0 100 0 100 0 100 0 100 0"/><path d="M0 248q50-22 100 0t100 0 100 0 100 0 100 0 100 0 100 0 100 0"/><path d="M0 276q50-22 100 0t100 0 100 0 100 0 100 0 100 0 100 0 100 0"/></g>
<circle cx="150" cy="130" r="74" fill="#46aaeb" fill-opacity=".14" stroke="#46aaeb" stroke-opacity=".45" stroke-width="2"/>
<g transform="translate(108 88) scale(3.5)" color="#bfe2f8">{ic(icon).replace('<svg ','<svg width="24" height="24" ')}</g>
<text x="270" y="122" font-family="Montserrat,sans-serif" font-weight="800" font-size="40" fill="#fff">{label}</text>
<text x="272" y="160" font-family="Inter,sans-serif" font-size="18" fill="#9cc2e8">Yalova ve çevresinde konut, site ve işletmeler</text>
</svg></div>'''

# ---------- içerik ----------
SERVICES = [
    dict(slug="su-deposu-temizligi", img="temizlik.jpg", icon="tank", name="Su Deposu Temizliği",
         short="Depodaki tortu ve çamur alınır, iç yüzeyler basınçlı suyla yıkanır, dezenfekte edilir ve durulanır.",
         title="Su Deposu Temizliği Yalova",
         desc="Apartman, site ve işletmelerde su deposu temizliği yapılır. Tortu alımı, basınçlı yıkama, dezenfeksiyon ve durulama tek ekip tarafından yapılır.",
         body="""
<h2>Su deposu neden temizlenmeli?</h2>
<p>Su deposunun dibinde zamanla tortu, çamur, pas ve biyofilm tabakası birikir. Bu tabaka bakteri ve yosun oluşumuna zemin hazırlar ve musluktan akan suyun kalitesini doğrudan etkiler.</p>
<p>Katre, apartman, site, iş yeri, otel ve fabrikalardaki beton, polietilen, galvaniz ve paslanmaz çelik depoların temizliğini yapar. Temizlik, dezenfeksiyon ve durulama aynı ekip tarafından aynı gün içinde tamamlanır.</p>
<h2>Uygulama adımları</h2>
<ul>
<li>Depo girişi kapatılır ve depodaki su tahliye edilir.</li>
<li>Dipteki tortu, çamur ve yabancı maddeler depodan çıkarılır.</li>
<li>Duvar, taban ve tavan yüzeyleri basınçlı suyla yıkanır.</li>
<li>İç yüzeyler ruhsatlı dezenfektanla ilaçlanır ve gerekli temas süresi beklenir.</li>
<li>Depo temiz suyla durulanır, tahliye edilir ve yeniden kullanıma açılır.</li>
</ul>
<h2>Ne sıklıkla yapılmalı?</h2>
<p>Su depolarının yılda en az iki kez temizlenmesi önerilir. Okul, hastane, otel ve gıda işletmeleri gibi yoğun kullanılan binalarda bu aralık daha kısa tutulmalıdır.</p>
<p>Suda renk, koku veya tat değişikliği fark edildiğinde ya da bölgede sel ve su baskını yaşandığında temizlik beklenmeden yapılmalıdır.</p>
<h2>Hizmet verdiğimiz binalar</h2>
<ul>
<li><b>Apartman ve sitelerde</b> temizlik tarihi bina yönetimiyle birlikte planlanır.</li>
<li><b>İş merkezleri ve plazalarda</b> uygulama mesai saatleri dışında yapılır.</li>
<li><b>Okul, yurt ve hastanelerde</b> su kesintisi mümkün olan en kısa sürede tutulur.</li>
<li><b>Otel, restoran ve gıda işletmelerine</b> denetimlerde kullanılabilecek işlem kaydı verilir.</li>
<li><b>Fabrika ve depolarda</b> büyük hacimli depoların temizliği yapılır.</li>
</ul>"""),
    dict(slug="su-deposu-dezenfeksiyonu", img="dezenfeksiyon.jpg", icon="spray", name="Dezenfeksiyon ve Hijyen",
         short="Ruhsatlı biyosidal ürünlerle depo yüzeyleri bakteri, mantar ve virüslere karşı ilaçlanır.",
         title="Su Deposu Dezenfeksiyonu Yalova",
         desc="Su deposu dezenfeksiyonunda Sağlık Bakanlığı ruhsatlı biyosidal ürünler kullanılır ve uygulama sonunda klor ölçümü yapılır.",
         body="""
<h2>Dezenfeksiyon neden gerekli?</h2>
<p>Temizlik depo yüzeyindeki kiri ve tortuyu alır. Ancak yüzeyde ve suda kalabilecek mikroorganizmaları tamamen yok etmez. Dezenfeksiyon, bakteri, mantar ve virüsleri etkisiz hale getirmek için uygulanır.</p>
<h2>Uygulama</h2>
<ul>
<li>Depo yüzeylerine Sağlık Bakanlığı ruhsatlı biyosidal ürünler uygulanır.</li>
<li>Ürünün etkili olması için gereken temas süresi beklenir.</li>
<li>Depo kapağı, havalandırma ağızları ve giriş noktaları da ilaçlanır.</li>
<li>Durulama sonrasında sudaki serbest klor seviyesi ölçülür.</li>
</ul>
<h2>Ne zaman yapılmalı?</h2>
<p>Dezenfeksiyon her depo temizliğinin son aşamasıdır. Bunun dışında sel ve su baskını sonrasında, uzun süre kullanılmayan depolar yeniden devreye alınırken ve şebekede kirlilik bildirildiğinde ayrıca yapılmalıdır.</p>"""),
    dict(slug="su-deposu-yalitimi", img="yalitim.jpg", icon="layers", name="Depo Yalıtımı",
         short="Çatlak ve sızıntılar onarılır, depo içme suyuyla temasa uygun malzemeyle kaplanır.",
         title="Su Deposu Yalıtımı Yalova",
         desc="Beton su depolarında çatlaklar onarılır ve içme suyuna uygun yalıtım kaplaması yapılır. Uygulama sızıntıyı ve su kaybını önler.",
         body="""
<h2>Yalıtım ne işe yarar?</h2>
<p>Beton depolarda zamanla çatlak, sızıntı ve yüzey aşınması oluşur. Bu durum hem su kaybına hem de pürüzlü yüzeylerde bakteri tutunmasına neden olur. Yalıtım uygulaması depo yüzeyini su geçirmez ve kolay temizlenebilir hale getirir.</p>
<h2>Uygulama adımları</h2>
<ul>
<li>Depo boşaltılır, temizlenir ve yüzey kurutulur.</li>
<li>Gevşek sıva ve aşınmış yüzeyler kazınarak temizlenir.</li>
<li>Çatlaklar ve köşe birleşimleri tamir harcıyla onarılır.</li>
<li>İçme suyuyla temasa uygun yalıtım malzemesi kat kat uygulanır.</li>
<li>Kürlenme süresi tamamlandıktan sonra depo yıkanarak kullanıma açılır.</li>
</ul>
<h2>Malzeme seçimi</h2>
<p>Kullanılacak malzeme deponun yapısına, yaşına ve hasar durumuna göre keşif sırasında belirlenir. İçme suyu depolarında yalnızca içme suyuyla temasa uygunluğu belgelenmiş ürünler kullanılır.</p>"""),
    dict(slug="onarim-ve-bakim", img="bakim.jpg", icon="wrench", name="Onarım ve Bakım",
         short="Şamandıra, vana, kapak ve conta gibi depo ekipmanları kontrol edilir ve yenilenir.",
         title="Su Deposu Onarım ve Bakım Yalova",
         desc="Su deposu şamandıra, vana, kapak ve conta onarımı yapılır. Apartman ve işletmelerle yıllık bakım anlaşması imzalanır.",
         body="""
<h2>Ekipman bakımı neden önemli?</h2>
<p>Depo temizliği kadar depo ekipmanlarının düzgün çalışması da su kalitesi için önemlidir. Bozuk bir şamandıra suyun taşmasına, iyi kapanmayan bir kapak ise depoya toz ve haşere girmesine yol açar.</p>
<h2>Yapılan işler</h2>
<ul>
<li>Şamandıra (flatör) ve vanaların kontrolü ve değişimi</li>
<li>Depo kapağı ve menhol contalarının yenilenmesi</li>
<li>Havalandırma ağızlarına sinek teli takılması</li>
<li>Taşma ve tahliye borularının kontrolü</li>
<li>Hidrofor bağlantılarının gözden geçirilmesi</li>
</ul>
<h2>Periyodik bakım anlaşması</h2>
<p>Apartman yönetimleri ve işletmeler için yıllık bakım anlaşması yapılır. Temizlik tarihleri önceden planlanır ve tarih yaklaştığında bina yönetimine hatırlatma yapılır.</p>"""),
]

STEPS = [
    ("search", "Keşif ve teklif", "Depo hacmi, yapısı ve erişim durumu incelenir, fiyat teklifi verilir."),
    ("drain", "Tahliye ve tortu alımı", "Depodaki su boşaltılır, dipteki tortu ve çamur çıkarılır."),
    ("jet", "Basınçlı yıkama", "Duvar, taban ve tavan yüzeyleri basınçlı suyla yıkanır."),
    ("spray", "Dezenfeksiyon", "Yüzeyler ruhsatlı biyosidal ürünlerle ilaçlanır."),
    ("check", "Durulama ve teslim", "Depo durulanır, klor ölçülür ve kullanıma açılır."),
]

FAQ = [
    ("Su deposu ne sıklıkla temizlenmeli?", "Su depolarının yılda en az iki kez temizlenmesi önerilir. Yoğun kullanılan binalarda ve suda renk, koku ya da tat değişikliği olduğunda bu aralık kısaltılmalıdır."),
    ("Temizlik ne kadar sürer?", "Süre deponun hacmine ve kirlilik durumuna göre değişir. Ortalama bir apartman deposunun temizliği ve dezenfeksiyonu aynı gün içinde tamamlanır."),
    ("Temizlik sırasında su kesilir mi?", "Temizlik süresince depo devre dışı kalır. Binanın tesisatı uygunsa şebeke suyu doğrudan verilerek kesinti süresi kısaltılır."),
    ("Fiyat neye göre belirlenir?", "Fiyat depo hacmine, depo malzemesine, erişim koşullarına ve kirlilik durumuna göre belirlenir. Teklif almak için telefon veya WhatsApp üzerinden bize ulaşabilirsiniz."),
    ("Hangi depo türlerinde çalışıyorsunuz?", "Beton, polietilen, galvaniz ve paslanmaz çelik depoların temizliğini ve dezenfeksiyonunu yapıyoruz. Yalıtım uygulaması beton depolar için yapılır."),
    ("Kullanılan ürünler sağlığa zararlı mı?", "Dezenfeksiyonda Sağlık Bakanlığı ruhsatlı biyosidal ürünler kullanılır. İşlem sonunda depo temiz suyla durulanır ve sudaki klor seviyesi ölçülerek kullanıma açılır."),
]

ILCELER = "Merkez Altınova Armutlu Çınarcık Çiftlikköy Termal".split()

# Müşteri yorumları ve referanslar. İlk işlerden sonra doldurulur, boşken bölüm görünmez.
# Yorum için müşterinin onayını alın. Örnek kayıt:
# dict(ad="Ahmet Y.", yer="Çınarcık, site yöneticisi", metin="...", puan=5)
YORUMLAR = []
# Referans: ad zorunlu, logo varsa src/img/ içine koyup dosya adını yazın.
# dict(ad="Örnek Sitesi", logo=None)
REFERANSLAR = []

import os
if DEMO or os.environ.get("KATRE_ORNEK"):  # örnekler sadece demoda görünür, DEMO=False olunca kalkar
    YORUMLAR = [dict(ad="Örnek Müşteri 1", yer="Çınarcık, site yöneticisi", metin="Bu alan örnek yorumdur. Gerçek müşteri yorumu geldiğinde buraya yazılacak.", puan=5),
                dict(ad="Örnek Müşteri 2", yer="Yalova Merkez, apartman yöneticisi", metin="Bu alan örnek yorumdur. Gerçek müşteri yorumu geldiğinde buraya yazılacak.", puan=5),
                dict(ad="Örnek Müşteri 3", yer="Termal, otel işletmecisi", metin="Bu alan örnek yorumdur. Gerçek müşteri yorumu geldiğinde buraya yazılacak.", puan=5)]
    REFERANSLAR = [dict(ad=f"Örnek Referans {i}", logo=None) for i in range(1, 7)]

# Belgeler. Dosyayı src/belgeler/ içine koyup "dosya" alanına adını yaz.
# Dosyası olmayan belge demoda "Belge eklenecek" olarak, yayında hiç görünmez.
BELGELER = [
    dict(icon="shield", ad="Biyosidal ürün ruhsatları", acik="Dezenfeksiyonda kullanılan ürünlerin Sağlık Bakanlığı ruhsatları", dosya=None),
    dict(icon="doc", ad="Güvenlik bilgi formları", acik="Kullanılan kimyasal ürünlerin güvenlik bilgi formları", dosya=None),
    dict(icon="check", ad="İşlem formu örneği", acik="Her uygulama sonunda bina yönetimine teslim edilen temizlik ve dezenfeksiyon formu", dosya=None),
    dict(icon="key", ad="Vergi levhası", acik="Firmanın resmi kayıt belgesi", dosya=None),
]

# Her ilçe için ayrı metin. Şablondan çoğaltılmış sayfa Google'da değer görmez.
BOLGELER = [
    dict(ad="Merkez", tam="Yalova Merkez", ek="Yalova Merkez'de", slug="yalova-merkez-su-deposu-temizligi", img="yalova-merkez.jpg",
         lead="Yalova Merkez'deki apartman, site ve iş yerlerinde su deposu temizliği, dezenfeksiyon ve yalıtım hizmeti verilir.",
         p=["Yalova Merkez'de apartman ve sitelerin büyük bölümünde çatı veya bodrum katında su deposu bulunur. Şebeke basıncının düştüğü saatlerde bina bu depodan beslenir. Depo düzenli temizlenmediğinde biriken tortu ve biyofilm binadaki tüm dairelerin suyunu etkiler.",
            "Katre, Yalova Merkez'deki apartman, site, iş yeri ve kamu binalarında su deposu temizliği, dezenfeksiyon ve yalıtım hizmeti verir. Randevular bina yönetimiyle planlanır ve su kesintisi sakinlere önceden duyurulur."],
         yapi=["Apartman ve siteler", "İş hanları ve ofis binaları", "Okul ve yurtlar", "Restoran ve kafeler"]),
    dict(ad="Çınarcık", tam="Çınarcık", ek="Çınarcık'ta", slug="cinarcik-su-deposu-temizligi", img="yalova-kiyi.jpg",
         lead="Çınarcık'taki yazlık siteler ve apartmanlar için sezon öncesi su deposu temizliği ve dezenfeksiyon hizmeti verilir.",
         p=["Çınarcık'ta konutların önemli bir kısmı yazlık olarak kullanılır. Kış boyunca kullanılmayan depolarda su durgun kalır ve tortu, yosun ve bakteri oluşumu hızlanır. Bu nedenle yazlık sitelerde depo temizliğinin sezon açılmadan önce yapılması önerilir.",
            "Sezon öncesinde talep yoğunlaştığı için site yönetimlerinin randevuyu nisan ve mayıs aylarında planlaması önerilir. Katre, Çınarcık'taki yazlık site, apartman ve konaklama tesislerinde temizlik, dezenfeksiyon ve ekipman bakımı yapar."],
         yapi=["Yazlık siteler", "Apartmanlar", "Pansiyon ve oteller", "Restoranlar"]),
    dict(ad="Armutlu", tam="Armutlu", ek="Armutlu'da", slug="armutlu-su-deposu-temizligi", img="yalova-tepeler.jpg",
         lead="Armutlu'daki yazlık konutlar, termal tesisler ve oteller için su deposu temizliği ve dezenfeksiyon hizmeti verilir.",
         p=["Armutlu'da yazlık konutlar ve termal tesisler bir arada bulunur. Yaz aylarında nüfusun artmasıyla depolardaki su tüketimi de artar. Kış aylarında ise birçok depo kullanılmadan bekler.",
            "Termal tesislerde ve otellerde depo hijyeni misafir sağlığı açısından ayrıca önem taşır. Katre, Armutlu'daki tesisler ve siteler için sezon planına uygun bir temizlik takvimi hazırlar."],
         yapi=["Termal tesisler ve oteller", "Yazlık siteler", "Pansiyonlar", "Apartmanlar"]),
    dict(ad="Termal", tam="Termal", ek="Termal'de", slug="termal-su-deposu-temizligi", img="yalova-sehir.jpg",
         lead="Termal'deki otel, kaplıca ve konaklama tesisleri için su deposu temizliği ve dezenfeksiyon hizmeti verilir.",
         p=["Termal ilçesi kaplıcaları ve otelleriyle bilinir. Otel ve konaklama tesislerinde su depoları yoğun kullanıldığı için tortu birikimi konutlara göre daha hızlı olur.",
            "Konaklama tesislerinde depo temizliği misafir yoğunluğunun düşük olduğu saatlerde planlanır. İş sonunda düzenlenen işlem formu, tesisin denetimlerde kullanabileceği bir kayıt oluşturur."],
         yapi=["Oteller ve kaplıca tesisleri", "Pansiyonlar", "Restoranlar", "Konutlar"]),
    dict(ad="Altınova", tam="Altınova", ek="Altınova'da", slug="altinova-su-deposu-temizligi", img="altinova.jpg",
         lead="Altınova'daki konutlar, tersaneler ve sanayi tesisleri için su deposu temizliği ve dezenfeksiyon hizmeti verilir.",
         p=["Altınova'da konutların yanı sıra tersaneler ve sanayi tesisleri yer alır. Fabrika ve tesislerdeki büyük hacimli depolar personelin içme ve kullanma suyunu karşıladığı için düzenli bakım ister.",
            "Katre, Altınova'da konut ve sitelerin yanında sanayi tesislerinin depolarında da temizlik ve dezenfeksiyon yapar. Büyük hacimli depolarda çalışma, üretimi aksatmayacak şekilde planlanır."],
         yapi=["Tersane ve sanayi tesisleri", "Fabrika ve depolar", "Apartman ve siteler", "İş yerleri"]),
    dict(ad="Çiftlikköy", tam="Çiftlikköy", ek="Çiftlikköy'de", slug="ciftlikkoy-su-deposu-temizligi", img="yalova-gunbatimi.jpg",
         lead="Çiftlikköy'deki yeni ve mevcut apartman ve sitelerde su deposu temizliği ve dezenfeksiyon hizmeti verilir.",
         p=["Çiftlikköy, Yalova merkezine komşu ve yeni konut projelerinin arttığı bir ilçedir. Yeni binalarda depo temizliği sık ihmal edilir. Oysa inşaat sonrasında depoda kalan toz, harç ve inşaat artıkları ilk temizlik yapılmadan suya karışır.",
            "Yeni teslim edilen sitelerde depo kullanıma açılmadan önce temizlenmeli ve dezenfekte edilmelidir. Katre, Çiftlikköy'deki apartman ve sitelerde ilk temizlik ve periyodik bakım hizmeti verir."],
         yapi=["Yeni teslim edilen siteler", "Apartmanlar", "Okul ve kurumlar", "İş yerleri"]),
]

NAV = [("index.html", "Anasayfa"), ("hakkimizda.html", "Hakkımızda"), ("hizmetlerimiz.html", "Hizmetlerimiz"), ("calisma-sureci.html", "Çalışma Süreci"), ("iletisim.html", "İletişim")]

# ---------- şablon ----------
def head(title, desc, path):
    robots = '<meta name="robots" content="noindex,nofollow">' if DEMO else ''
    return f'''<!doctype html>
<html lang="tr"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}
<link rel="canonical" href="{SITE}/{'' if path=='index.html' else path}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:locale" content="tr_TR">
<meta name="theme-color" content="#0a2347">
<link rel="icon" href="assets/logo.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css?v={VER}">
</head><body>'''

def header(active):
    links = "".join(f'<a href="{h}"{" class=on" if h==active else ""}>{t}</a>' for h, t in NAV)
    return f'''<div class="topbar"><div class="wrap">
<div class="tb-left"><a href="tel:{TEL}">{ic("phone")}Bizi arayın</a><a href="mailto:{MAIL}">{ic("mail")}{MAIL}</a></div>
<div class="tb-right"><span>{ic("clock")}7/24 destek hattı</span></div></div></div>
<header class="site"><div class="wrap">{brand()}
<nav class="main" aria-label="Ana menü">{links}</nav>
<div class="h-cta"><a class="h-phone" href="tel:{TEL}"><span class="ic">{ic("phone")}</span><span><small>Bilgi ve randevu</small><b>Hemen arayın</b></span></a>
<a class="btn btn-wa btn-sm" href="{WA}" target="_blank" rel="noopener">{WA_ICON}WhatsApp</a>
<a class="btn btn-navy btn-sm" href="iletisim.html#teklif">Teklif Al</a>
<button class="burger" aria-label="Menüyü aç">{ic("menu")}</button></div>
</div></header>'''

def cta():
    return f'''<section class="cta"><div class="wrap"><div class="box rv">
<div><h2>Deponuz için teklif alın</h2><p>Depo hacmi ve ilçe bilgisini ilettiğinizde aynı gün içinde dönüş yapılır.</p></div>
<div class="actions"><a class="btn btn-white" href="tel:{TEL}">{ic("phone")}Hemen arayın</a><a class="btn btn-wa" href="{WA}" target="_blank" rel="noopener">{WA_ICON}WhatsApp ile yazın</a></div>
</div></div></section>'''

def footer():
    svc = "".join(f'<li><a href="{s["slug"]}.html">{s["name"]}</a></li>' for s in SERVICES)
    demo = ''
    bol = "".join(f'<li><a href="{b["slug"]}.html">{b["tam"]}</a></li>' for b in BOLGELER)
    return f'''<footer class="site"><div class="wrap"><div class="fcols">
<div>{brand()}<p class="fabout">Katre, Yalova ve çevresinde konut, site ve işletmelere su deposu temizliği, dezenfeksiyon ve yalıtım hizmeti verir.</p></div>
<div><h4>Hizmetlerimiz</h4><ul>{svc}</ul></div>
<div><h4>Kurumsal</h4><ul><li><a href="hakkimizda.html">Hakkımızda</a></li><li><a href="calisma-sureci.html">Çalışma Süreci</a></li><li><a href="hakkimizda.html#belgeler">Belgelerimiz</a></li><li><a href="index.html#sss">Sıkça Sorulan Sorular</a></li><li><a href="iletisim.html">İletişim</a></li></ul></div>
<div><h4>Hizmet Bölgeleri</h4><ul>{bol}</ul></div>
<div class="fc"><h4>İletişim</h4><ul>
<li>{ic("phone")}<a href="tel:{TEL}">Telefonla arayın</a></li>
<li>{ic("mail")}<a href="mailto:{MAIL}">{MAIL}</a></li>
<li>{ic("pin")}Yalova ve çevresi</li>
<li>{ic("clock")}7/24 destek hattı</li></ul></div>
</div>
<div class="fbottom"><span>© 2026 {FIRM}. Tüm hakları saklıdır.{demo}</span><span class="credit">Web tasarım ve yazılım <a href="https://scaffoldtr.dev" target="_blank" rel="noopener">Scaffold</a></span></div></div></footer>
<a class="wa-float" href="{WA}" target="_blank" rel="noopener" aria-label="WhatsApp ile yazın">{WA_ICON}</a>
<a class="call-float" href="tel:{TEL}" aria-label="Hemen arayın">{ic("phone")}</a>
<script src="assets/main.js"></script></body></html>'''

def page(path, title, desc, active, body, extra_head=""):
    html = head(title, desc, path).replace("</head>", extra_head + "</head>") + header(active) + "<main>" + body + "</main>" + footer()
    html = re.sub(r'<span class="eyebrow">.*?</span>', '', html)
    (DIST / path).write_text(html, encoding="utf-8")

def phero(title, lead, crumbs, img="depolar.jpg"):
    c = ' / '.join([f'<a href="{h}">{t}</a>' for h, t in crumbs[:-1]] + [crumbs[-1][1]])
    return f'<section class="pband" style="background-image:url(assets/img/{img})"><div class="wrap"><div class="tbox"><h1>{title}</h1><div class="crumbs">{c}</div></div></div></section><div class="wrap plead"><p>{lead}</p></div>'

def belgeler_html():
    kart = []
    for b in BELGELER:
        if b["dosya"]:
            alt = f'<a class="more" href="belgeler/{b["dosya"]}" target="_blank" rel="noopener">Belgeyi görüntüle {ic("arrow")}</a>'
        elif DEMO:
            alt = '<span class="pending">Belge eklenecek</span>'
        else:
            continue
        kart.append(f'<div class="doc rv"><div class="ic">{ic(b["icon"])}</div><h3>{b["ad"]}</h3><p>{b["acik"]}</p>{alt}</div>')
    if not kart:
        return ""
    return f'''<section class="docs" id="belgeler"><div class="wrap"><div class="sec-head rv"><span class="eyebrow">Belgelerimiz</span><h2>Belgelerimiz</h2>
<p>Uygulamalarda kullanılan ürünlerin ruhsatları ve firmamıza ait belgeler aşağıda yer alır.</p></div><div class="doc-grid">{"".join(kart)}</div></div></section>'''

def yorumlar_html():
    if not YORUMLAR and not REFERANSLAR:
        return ""
    star = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="m12 2.8 2.8 5.8 6.3.9-4.6 4.4 1.1 6.3L12 17.2l-5.6 3 1.1-6.3L2.9 9.5l6.3-.9z"/></svg>'
    yor = "".join(f'''<figure class="quote rv"><div class="stars">{star * y.get("puan", 5)}</div><blockquote>{y["metin"]}</blockquote>
<figcaption><span class="av">{y["ad"][0]}</span><span><b>{y["ad"]}</b><small>{y["yer"]}</small></span></figcaption></figure>''' for y in YORUMLAR)
    ref = "".join((f'<div class="ref rv"><img src="assets/img/{r["logo"]}" alt="{r["ad"]}"></div>' if r.get("logo") else f'<div class="ref rv"><span>{r["ad"]}</span></div>') for r in REFERANSLAR)
    out = '<section class="testi"><div class="wrap">'
    if YORUMLAR:
        out += sh("Müşteri Yorumları") + f'<div class="quotes">{yor}</div>'
    if REFERANSLAR:
        out += '<div class="refs-head rv">Referanslarımız</div>' + f'<div class="refs">{ref}</div>'
    return out + '</div></section>'

def svc_cards():
    out = []
    for i, s in enumerate(SERVICES):
        cls = "svc main" if i == 0 else "svc"
        out.append(f'<a class="{cls} rv" href="{s["slug"]}.html"><div class="ph"><img src="assets/img/{s["img"]}" alt="{s["name"]}" loading="lazy"></div><div class="sb"><div class="ic">{ic(s["icon"])}</div><h3>{s["name"]}</h3><p>{s["short"]}</p><span class="more">Detaylı bilgi {ic("arrow")}</span></div></a>')
    return '<div class="svc-grid">' + "".join(out) + '</div>'

def steps_html():
    return '<div class="steps rv">' + "".join(f'<div class="step rv"><div class="ic">{ic(i)}</div><h4>{t}</h4><p>{d}</p></div>' for i, t, d in STEPS) + '</div>'

KISA = {"su-deposu-temizligi": "Tortu alımı, basınçlı yıkama ve durulama",
        "su-deposu-dezenfeksiyonu": "Ruhsatlı biyosidal ürünlerle ilaçlama",
        "su-deposu-yalitimi": "Çatlak onarımı ve yalıtım kaplaması",
        "onarim-ve-bakim": "Şamandıra, vana ve kapak bakımı"}

def tlist(items):
    """Referans sitedeki gibi küçük yuvarlak resimli, oklu liste. items: (href, img, ad, alt)"""
    return '<div class="tlist">' + "".join(
        f'<a class="ti rv" href="{h}"><img src="assets/img/{im}" alt="" loading="lazy"><span><b>{ad}</b><small>{alt}</small></span><i>{ic("arrow")}</i></a>'
        for h, im, ad, alt in items) + '</div>'

def sh(t, sub=""):
    """Ortalanmış, büyük harfli bölüm başlığı."""
    return f'<div class="shc rv"><h2>{t}</h2>' + (f'<p>{sub}</p>' if sub else '') + '</div>'

def quickform(fid="teklif"):
    o = "".join(f"<option>{x}</option>" for x in ILCELER)
    hz = "".join(f"<option>{x['name']}</option>" for x in SERVICES)
    return f'''<form class="qform" id="{fid}"><div class="qh">{ic("doc")}<b>Teklif İstek Formu</b></div>
<input name="ad" placeholder="Ad Soyad" required autocomplete="name"><input name="tel" type="tel" placeholder="Telefon" required autocomplete="tel">
<select name="ilce" required><option value="">İlçe seçiniz</option>{o}<option>Yalova dışı</option></select>
<select name="hizmet">{hz}</select>
<textarea name="mesaj" placeholder="Depo hacmi, depo türü veya uygun gün"></textarea>
<label class="kvkk"><input type="checkbox" required> Kişisel verilerimin teklif için işlenmesini kabul ediyorum.</label>
<button class="btn btn-wa" type="submit">{WA_ICON}WhatsApp ile Gönder</button></form>'''

def wabar():
    return f'''<a class="wabar rv" href="{WA}" target="_blank" rel="noopener"><span class="wi">{WA_ICON}</span><span><b>WhatsApp Destek Hattı</b><small>WhatsApp üzerinden yazarak depo temizliği hakkında bilgi alabilirsiniz</small></span><em>Yazın {ic("arrow")}</em></a>'''

def faq_html():
    return '<div class="faq">' + "".join(f'<details class="rv"><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ) + '</div>'

def aside(active=None, bolge=None):
    blinks = "".join(f'<a href="{b["slug"]}.html"{" class=on" if b["slug"]==bolge else ""}>{b["tam"]}{ic("arrow")}</a>' for b in BOLGELER)
    links = "".join(f'<a href="{s["slug"]}.html"{" class=on" if s["slug"]==active else ""}>{s["name"]}{ic("arrow")}</a>' for s in SERVICES)
    return f'''<aside class="aside"><a class="obtn" href="iletisim.html#teklif">{ic("doc")}<span><small>Online</small><b>Teklif Formu</b></span></a><div class="card"><h4>Hizmetlerimiz</h4><div class="links">{links}</div></div>
<div class="card"><h4>Hizmet bölgeleri</h4><div class="links">{blinks}</div></div>
<div class="card dark"><h4>Teklif alın</h4><p>Depo hacmi ve ilçe bilgisini ilettiğinizde aynı gün içinde dönüş yapılır.</p>
<a class="btn btn-primary" href="tel:{TEL}">{ic("phone")}Hemen arayın</a><a class="btn btn-wa" href="{WA}" target="_blank" rel="noopener">{WA_ICON}WhatsApp</a></div></aside>'''

# ---------- sayfalar ----------
def build():
    if DIST.exists():
        shutil.rmtree(DIST)
    (DIST / "assets").mkdir(parents=True)
    shutil.copy(ROOT / "src/style.css", DIST / "assets/style.css")
    shutil.copy(ROOT / "src/main.js", DIST / "assets/main.js")
    shutil.copytree(ROOT / "src/img", DIST / "assets/img", ignore=shutil.ignore_patterns("*.md"))
    shutil.copytree(ROOT / "src/belgeler", DIST / "belgeler", ignore=shutil.ignore_patterns(".*"))
    (DIST / "assets/logo.svg").write_text(LOGO.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" '), encoding="utf-8")

    ld = {"@context": "https://schema.org", "@type": "LocalBusiness", "name": FIRM, "url": SITE, "telephone": TEL, "email": MAIL,
          "areaServed": "Yalova", "image": SITE + "/assets/logo.svg",
          "address": {"@type": "PostalAddress", "addressLocality": "Yalova", "addressCountry": "TR"}}
    ld_tag = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>'

    facts = "".join(f'<div>{ic(i)}{t}</div>' for i, t in [("shield", "Ruhsatlı ürünler"), ("calendar", "Aynı gün teslim"), ("doc", "İşlem formu")])
    why_items = [
        ("Planlı ve hızlı hizmet", "Randevu saatine uyulur. Ortalama bir apartman deposunun temizliği aynı gün içinde tamamlanır."),
        ("Ruhsatlı ürünler", "Dezenfeksiyonda yalnızca Sağlık Bakanlığı ruhsatlı biyosidal ürünler kullanılır."),
        ("Öncesi ve sonrası fotoğraf", "Deponun temizlik öncesi ve sonrası hali fotoğraflanır ve bina yönetimiyle paylaşılır."),
        ("İşlem formu", "İş bitiminde yapılan işlemleri ve kullanılan ürünleri gösteren form düzenlenir."),
    ]
    why = "".join(f'<div class="why-item"><span class="ck">{ic("check")}</span><div><b>{t}</b><p>{d}</p></div></div>' for t, d in why_items)
    rows = "".join(f'<div class="row"><span>{a}</span><b>{b}</b></div>' for a, b in [
        ("Önerilen temizlik aralığı", "6 ayda bir"), ("Okul, hastane ve gıda işletmeleri", "Daha sık"),
        ("Sel veya su baskını sonrası", "Hemen"), ("Suda renk, koku veya tat değişikliği", "Hemen")])
    chips = "".join(f'<a class="dist rv" href="{b["slug"]}.html">{ic("pin")}<b>{b["ad"]}</b></a>' for b in BOLGELER)

    home = f'''
<section class="hero" aria-label="Katre su deposu temizliği">
<div class="stage" aria-hidden="true"><div class="word dry">KATRE</div></div>
<div class="water" aria-hidden="true">{WAVES}
<span class="bub" style="left:12%"></span><span class="bub" style="left:31%;animation-delay:2s;width:7px;height:7px"></span><span class="bub" style="left:58%;animation-delay:4s"></span><span class="bub" style="left:76%;animation-delay:5.5s;width:6px;height:6px"></span><span class="bub" style="left:88%;animation-delay:1s;width:14px;height:14px"></span></div>
<div class="stage wetstage" aria-hidden="true"><div class="word wet">KATRE</div></div>
<div class="sub"><div class="wrap">
<div><h1>Su deposu temizliği ve yalıtımı</h1><p>Yalova ve çevresinde apartman, site ve işletmelerin su depolarını temizliyor, dezenfekte ediyor ve yalıtıyoruz.</p></div>
<div class="act"><a class="btn btn-primary" href="iletisim.html#teklif">Teklif Alın {ic("arrow")}</a><a class="btn btn-ghost" href="{WA}" target="_blank" rel="noopener">{WA_ICON}WhatsApp</a></div>
</div></div>
</section>

<section class="infobar"><div class="wrap">
<a href="tel:{TEL}">{ic("phone")}<span><small>Hızlı başvuru</small><b>Hemen arayın</b></span></a>
<div>{ic("clock")}<span><small>Çalışma saatleri</small><b>7/24 destek hattı</b></span></div>
<div>{ic("pin")}<span><small>Hizmet bölgesi</small><b>Yalova ve çevresi</b></span></div>
<a class="qbtn" href="iletisim.html#teklif">{ic("doc")}Hızlı Teklif Formu</a>
</div></section>

<section class="sec"><div class="wrap">
{sh("Hizmetlerimiz", "Su deposu temizliği, dezenfeksiyon, yalıtım ve ekipman bakımı hizmetlerini aynı ekiple sunuyoruz.")}
<div class="three">
{tlist([(s["slug"]+".html", s["img"], s["name"], KISA[s["slug"]]) for s in SERVICES[:2]])}
<a class="mid rv" href="su-deposu-temizligi.html"><img src="assets/img/orta.jpg" alt="Su deposu tabanındaki tortuyu temizleyen personel" loading="lazy"><span>Su Deposu Temizliği</span></a>
{tlist([(s["slug"]+".html", s["img"], s["name"], KISA[s["slug"]]) for s in SERVICES[2:]])}
</div>
{wabar()}
</div></section>

<section class="sec grey"><div class="wrap">
<div class="three faqrow">
<div class="rv"><h3 class="bt">Sık Sorulan Sorular</h3>{faq_html()}</div>
<div class="midimg rv"><img src="assets/img/kirli-su.jpg" alt="Temizlenmemiş depodan gelen bulanık su" loading="lazy"><p>Temizlenmeyen depolarda biriken tortu ve biyofilm suyun rengini, kokusunu ve tadını bozar. Su depolarının yılda en az iki kez temizlenmesi önerilir.</p></div>
<div class="rv">{quickform()}</div>
</div></div></section>

<section class="sec" id="bolgeler"><div class="wrap">
{sh("Yalova Su Deposu Temizliği", "Yalova'nın tüm ilçelerinde apartman, site ve işletmelere hizmet veriyoruz.")}
<div class="three">
{tlist([(x["slug"]+".html", x["img"], x["tam"]+" Su Deposu Temizliği", "Detaylı bilgi") for x in BOLGELER[:3]])}
<div class="mid rv"><img src="assets/img/yalova-merkez.jpg" alt="Yalova" loading="lazy"><span>Yalova ve çevresi</span></div>
{tlist([(x["slug"]+".html", x["img"], x["tam"]+" Su Deposu Temizliği", "Detaylı bilgi") for x in BOLGELER[3:]])}
</div></div></section>

{yorumlar_html()}

<section class="map"><iframe title="Yalova haritası" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q=Yalova&z=10&output=embed"></iframe></section>'''
    page("index.html", "Katre | Su Deposu Temizliği ve Yalıtımı Yalova",
         "Yalova'da su deposu temizliği, dezenfeksiyonu ve yalıtımı. Apartman, site ve işletmelere aynı gün hizmet verilir.",
         "index.html", home, ld_tag)

    # hakkımızda
    vals = [("drop", "Hijyen", "Her uygulamada ruhsatlı ürünler kullanılır ve depo durulanmadan teslim edilmez."),
            ("camera", "Şeffaflık", "Deponun öncesi ve sonrası fotoğraflanır, yapılan işlemler formla kayıt altına alınır."),
            ("calendar", "Zamanında hizmet", "Randevu saatine uyulur ve su kesintisi mümkün olan en kısa sürede tutulur.")]
    vhtml = "".join(f'<div class="value rv"><div class="ic">{ic(i)}</div><h3>{t}</h3><p>{d}</p></div>' for i, t, d in vals)
    info = "".join(f'<div class="row"><span>{a}</span><b>{b}</b></div>' for a, b in [
        ("Yetkili", "Turan Avyüzen"), ("Hizmet bölgesi", "Yalova ve çevresi"), ("E-posta", MAIL)])
    about = phero("Hakkımızda", "Katre, Yalova'da su deposu temizliği, dezenfeksiyon ve yalıtım hizmeti veren bir firmadır.", [("index.html", "Anasayfa"), ("", "Hakkımızda")]) + f'''
<section><div class="wrap about-grid">
<div class="prose rv"><span class="eyebrow">Kurumsal</span>
<h2>Katre hakkında</h2>
<p>Binalara gelen şebeke suyu temiz olsa bile su, musluğa ulaşmadan önce depoda bekler. Bakımı yapılmayan depolarda biriken tortu ve biyofilm, suyun kalitesini bozar ve sağlık riski oluşturur.</p>
<p>Katre, Turan Avyüzen tarafından Yalova'da kurulmuştur. Firma, Yalova ve çevresinde apartman, site, iş yeri, okul, otel ve fabrikalara su deposu temizliği, dezenfeksiyon, yalıtım ve ekipman bakımı hizmeti verir.</p>
<p>Her uygulama, temizlikten teslime kadar aynı ekip tarafından yapılır. İş sonunda bina yönetimine yapılan işlemleri gösteren form ve fotoğraflar teslim edilir.</p></div>
<div><div class="figure photo rv" style="margin-bottom:22px"><img src="assets/img/depolar.jpg" alt="Yalova'da bir apartman çatısındaki su depoları" loading="lazy"></div><div class="panel rv"><h3>Firma bilgileri</h3><div class="rows">{info}</div></div></div>
</div></section>
<section style="padding-top:0"><div class="wrap"><div class="sec-head rv"><span class="eyebrow">İlkelerimiz</span><h2>Çalışma anlayışımız</h2></div><div class="values">{vhtml}</div></div></section>
{belgeler_html()}
{cta()}'''
    page("hakkimizda.html", "Hakkımızda | Katre Su Deposu Temizliği", "Katre, Yalova ve çevresinde su deposu temizliği, dezenfeksiyon ve yalıtım hizmeti verir.", "hakkimizda.html", about)

    # hizmetler
    svc = phero("Hizmetlerimiz", "Su deposunun temizliğinden ekipman bakımına kadar tüm işlemler tek ekip tarafından yapılır.", img="dezenfeksiyon.jpg", crumbs=[("index.html", "Anasayfa"), ("", "Hizmetlerimiz")]) + f'''
<section><div class="wrap">{svc_cards()}</div></section>
<section class="why"><div class="wrap" style="display:block">
<div class="sec-head center rv"><span class="eyebrow">Çalışma Süreci</span><h2>Çalışma süreci</h2></div>{steps_html()}</div></section>
<div style="height:96px"></div>{cta()}'''
    page("hizmetlerimiz.html", "Hizmetlerimiz | Katre Su Deposu Temizliği", "Yalova ve çevresinde su deposu temizliği, dezenfeksiyon, depo yalıtımı, onarım ve bakım hizmeti verilir.", "hizmetlerimiz.html", svc)

    for s in SERVICES:
        body = phero(s["name"], s["short"], img=s["img"], crumbs= [("index.html", "Anasayfa"), ("hizmetlerimiz.html", "Hizmetlerimiz"), ("", s["name"])]) + f'''
<section><div class="wrap cols"><article class="prose"><div class="figure photo rv"><img src="assets/img/{s["img"]}" alt="{s["name"]}"></div>{s["body"]}</article>{aside(s["slug"])}</div></section>
<section class="why" id="sss"><div class="wrap" style="display:block"><div class="sec-head center rv"><span class="eyebrow">SSS</span><h2>Sıkça sorulan sorular</h2></div>{faq_html()}</div></section>
<div style="height:96px"></div>{cta()}'''
        page(s["slug"] + ".html", s["title"] + " | Katre", s["desc"], "hizmetlerimiz.html", body)

    # ilçe sayfaları
    for b in BOLGELER:
        yapi = "".join(f"<li>{y}</li>" for y in b["yapi"])
        hz = "".join(f'<li><a href="{s["slug"]}.html"><b>{s["name"]}</b></a></li>' for s in SERVICES)
        body = phero(f'{b["tam"]} Su Deposu Temizliği', b["lead"], img=b["img"], crumbs=[("index.html", "Anasayfa"), ("index.html#bolgeler", "Hizmet Bölgeleri"), ("", b["tam"])]) + f'''
<section><div class="wrap cols"><article class="prose">
<div class="figure photo rv"><img src="assets/img/{b["img"]}" alt="{'Tersanede basınçlı suyla yıkama' if b['ad']=='Altınova' else 'Yalova manzarası'}"></div>
<h2>{b["ek"]} su deposu temizliği</h2>
<p>{b["p"][0]}</p><p>{b["p"][1]}</p>
<h2>{b["ek"]} hizmet verdiğimiz yapılar</h2><ul>{yapi}</ul>
<h2>Uygulanan hizmetler</h2><ul>{hz}</ul>
<p>Su depolarının yılda en az iki kez temizlenmesi önerilir. {b["ek"]} randevu almak için bizi arayabilir veya WhatsApp üzerinden yazabilirsiniz.</p>
</article>{aside(bolge=b["slug"])}</div></section>
<section class="why"><div class="wrap" style="display:block"><div class="sec-head center rv"><span class="eyebrow">Çalışma Süreci</span><h2>Çalışma süreci</h2></div>{steps_html()}</div></section>
<div style="height:96px"></div>{cta()}'''
        page(b["slug"] + ".html", f'{b["tam"]} Su Deposu Temizliği | Katre', b["lead"], "", body)

    # çalışma süreci
    det = [
        ("search", "Keşif ve teklif", "Telefon veya WhatsApp üzerinden depo hacmi, depo türü ve ilçe bilgisi alınır. Gerekli durumlarda yerinde keşif yapılır ve fiyat teklifi iletilir. Uygulama tarihi bina yönetimiyle birlikte belirlenir."),
        ("drain", "Tahliye ve tortu alımı", "Depo girişi kapatılır ve kalan su tahliye edilir. Dipte biriken tortu, çamur ve yabancı maddeler depodan çıkarılır."),
        ("jet", "Basınçlı yıkama", "Duvar, taban ve tavan yüzeyleri basınçlı suyla yıkanır. Köşeler, ek yerleri ve merdiven gibi zor alanlar ayrıca temizlenir."),
        ("spray", "Dezenfeksiyon", "İç yüzeylere Sağlık Bakanlığı ruhsatlı biyosidal ürünler uygulanır. Ürünün etkili olması için gereken temas süresi beklenir."),
        ("check", "Durulama ve teslim", "Depo temiz suyla durulanır ve sudaki klor seviyesi ölçülür. Depo kullanıma açılır, işlem formu ve fotoğraflar bina yönetimine teslim edilir."),
    ]
    dh = "".join(f'<div class="why-item rv"><span class="ck">{ic(i)}</span><div><b style="font-size:1.15rem">{t}</b><p style="margin-top:6px">{d}</p></div></div>' for i, t, d in det)
    prep = "".join(f'<div class="why-item"><span class="ck">{ic(i)}</span><div><b>{t}</b><p>{d}</p></div></div>' for i, t, d in [
        ("bell", "Sakinlere duyuru", "Su kesintisinin tarih ve saati bina sakinlerine önceden duyurulur."),
        ("key", "Erişim", "Depo odasının anahtarı hazırlanır ve depoya giden yol açık bırakılır."),
        ("bolt", "Elektrik ve su", "Depo yakınında kullanılabilecek bir elektrik prizi ve su musluğu belirlenir."),
        ("users", "Yetkili kişi", "Uygulama boyunca ulaşılabilecek bir yönetici veya görevli belirlenir.")])
    proc = phero("Çalışma Süreci", "Her depo temizliği keşiften teslime kadar aynı adımlarla yapılır.", img="yikama.jpg", crumbs=[("index.html", "Anasayfa"), ("", "Çalışma Süreci")]) + f'''
<section><div class="wrap"><div class="sec-head rv"><span class="eyebrow">Uygulama</span><h2>Adım adım depo temizliği</h2></div>
<div class="why-list big">{dh}</div></div></section>
<section class="why"><div class="wrap">
<div class="rv"><span class="eyebrow">Hazırlık</span><h2>Uygulama öncesinde bina yönetiminden beklenenler</h2><div class="why-list">{prep}</div></div>
<div class="figure photo rv"><img src="assets/img/ekip.jpg" alt="Depo kapağında klor ölçümü yapan teknisyen" loading="lazy"></div>
</div></section>
<div style="height:96px"></div>{cta()}'''
    page("calisma-sureci.html", "Çalışma Süreci | Katre Su Deposu Temizliği", "Su deposu temizliği keşif, tahliye, basınçlı yıkama, dezenfeksiyon ve teslim adımlarıyla yapılır.", "calisma-sureci.html", proc)

    # iletişim
    opts = lambda xs: "".join(f"<option>{x}</option>" for x in xs)
    contact = phero("İletişim", "Teklif almak veya randevu oluşturmak için bize telefon, WhatsApp ya da e-posta ile ulaşabilirsiniz.", img="temiz-su.jpg", crumbs=[("index.html", "Anasayfa"), ("", "İletişim")]) + f'''
<section><div class="wrap contact-grid">
<div class="cinfo rv">
<a href="tel:{TEL}"><span class="ic">{ic("phone")}</span><span><small>Telefon</small><b>Hemen arayın</b></span></a>
<a href="{WA}" target="_blank" rel="noopener"><span class="ic" style="color:var(--wa)">{WA_ICON}</span><span><small>WhatsApp</small><b>Mesaj gönderin</b></span></a>
<a href="mailto:{MAIL}"><span class="ic">{ic("mail")}</span><span><small>E-posta</small><b>{MAIL}</b></span></a>
<div class="it"><span class="ic">{ic("pin")}</span><span><small>Hizmet bölgesi</small><b>Yalova ve çevresi</b></span></div>
<div class="it"><span class="ic">{ic("clock")}</span><span><small>Çalışma saatleri</small><b>7/24 destek hattı</b></span></div>
</div>
<form class="form rv" id="teklif">
<h3>Teklif formu</h3><p>Formu doldurduğunuzda bilgileriniz WhatsApp mesajı olarak hazırlanır. Göndermeniz yeterlidir.</p>
<div class="fgrid">
<div><label for="ad">Ad Soyad</label><input id="ad" name="ad" required autocomplete="name"></div>
<div><label for="tel">Telefon</label><input id="tel" name="tel" type="tel" required autocomplete="tel"></div>
<div><label for="ilce">İlçe</label><select id="ilce" name="ilce" required><option value="">Seçiniz</option>{opts(ILCELER)}<option>Yalova dışı</option></select></div>
<div><label for="hizmet">Hizmet</label><select id="hizmet" name="hizmet">{opts([s["name"] for s in SERVICES])}</select></div>
<div><label for="bina">Bina türü</label><select id="bina" name="bina">{opts(["Apartman", "Site", "İş yeri", "Okul veya hastane", "Otel veya restoran", "Fabrika", "Diğer"])}</select></div>
<div><label for="hacim">Depo hacmi</label><select id="hacim" name="hacim">{opts(["Bilmiyorum", "5 tona kadar", "5 ile 20 ton arası", "20 ile 50 ton arası", "50 tondan fazla"])}</select></div>
<div class="full"><label for="mesaj">Notunuz</label><textarea id="mesaj" name="mesaj" placeholder="Depo türü, son temizlik tarihi veya uygun gün gibi bilgileri yazabilirsiniz."></textarea></div>
<label class="kvkk full"><input type="checkbox" required> Kişisel verilerimin teklif hazırlanması amacıyla işlenmesini kabul ediyorum.</label>
<div class="full"><button class="btn btn-wa" type="submit">{WA_ICON}WhatsApp ile gönder</button></div>
</div></form>
</div></section>'''
    page("iletisim.html", "İletişim | Katre Su Deposu Temizliği", "Su deposu temizliği teklifi için telefon, WhatsApp veya e-posta ile Katre'ye ulaşabilirsiniz.", "iletisim.html", contact)

    pages = ["", "hakkimizda.html", "hizmetlerimiz.html", "calisma-sureci.html", "iletisim.html"] + [s["slug"] + ".html" for s in SERVICES] + [b["slug"] + ".html" for b in BOLGELER]
    (DIST / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{SITE}/{p}</loc></url>" for p in pages) + "</urlset>", encoding="utf-8")
    (DIST / ".nojekyll").write_text("")
    (DIST / "robots.txt").write_text(("User-agent: *\nDisallow: /\n" if DEMO else f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n"), encoding="utf-8")
    print("tamam:", len(list(DIST.glob("*.html"))), "sayfa")

if __name__ == "__main__":
    build()
