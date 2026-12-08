# Berber Demo Şablonu

Berberler için tek sayfalık, statik (HTML/CSS/JS) tanıtım siteleri. Derleme adımı yok, dış kütüphane yok.

## Yeni berber eklemek

1. Mevcut klasörü kopyalayın: `cp -r sihirli-eller yeni-berber`
2. `yeni-berber/index.html` dosyasının başındaki `CONFIG` nesnesini değiştirin (ad, adres, telefon/WhatsApp, saatler, harita, hizmetler, DEMO şeridi ve KVKK metni).
3. Tarayıcıda açın; başka bir değişiklik gerekmez.

Örnek: `sihirli-eller/` — önizleme: `sihirli-eller/preview-mobile.png`.

Sayfalar `noindex, nofollow` içerir; arama motorlarına açılmaz.

## Mevcut demolar

- `sihirli-eller/` — şablon (altın + antrasit)
- `lara-erkek-berberi/` — lacivert + bakır
- `by-sems/` — beyaz/siyah + kırmızı (minimal)
- `marjinal/` — koyu yeşil + altın

Yeni demolar saç modeli fotoğraflarını `../sihirli-eller/img/` klasöründen ortak kullanır. Karşılaştırma görseli: `demolar-mobil-yan-yana.png`.

## Toplu üretim

`tools/sites.json` (işletme + palet) → `python3 tools/generate.py` ile 12 demo üretilir; taban `marjinal/index.html`'dir. Yeni işletme eklemek için JSON'a kayıt ekleyip scripti çalıştırın. Önizleme: `demolar-yeni-12-ornek.png` (3 örnek).

- `bsaa-barbers/` — B.Saa Barber's (#1d0f14 + #e59aa5)
- `barbers-paris/` — Barber's Paris (#12122b + #a99bff)
- `the-fade-barbers/` — The Fade Barbers (#0b0b0b + #b6f23a)
- `rasih-yigit/` — Rasih Yiğit Barber's Saç Tasarım (#24170f + #e8b27a)
- `goksu-men-barber/` — Goksu Men Barber (#082a3a + #ff7a59)
- `bay-barber/` — Bay Barber Döşemealtı (#1c2530 + #8fb8de)
- `veysel-tepebasi/` — Veysel Tepebaşı Hair Design (#24102a + #f0b429)
- `emir-atilgan/` — Emir Atılgan Hair Studio (#16181d + #ff5a4d)
- `ds-berber/` — DS Berber (#0d1b2a + #ffd166)
- `altintas-hair/` — Altıntaş Hair Studio (#f5efe3 + #a8741a)
- `as-team-barbershop/` — A.S Team Barbershop (#eef2f7 + #1f6feb)
- `legend-mens-hair/` — Legend Man's Hair Salon (#1b1b1f + #d5d9e0)

## Üçüncü grup (12 demo)

Üretici `close_sat` alanını da destekler (Cumartesi farklı kapanış). Önizleme: `demolar-yeni-12-ornek-2.png` (Pablos, ER-SE, İlker). Pazar hepsi kapalı.

- `muhammet-sac-tasarimi/` (#190808 + #ff4d4d) · `barber-ilker/` (#0a2622 + #5eead4) · `er-se-hair/` (açık #fdf0f4 + #c2255c) · `sait-erkek-kuaforu/` (#1e2210 + #d9c35a)
- `barbers-tefo/` (#06222b + #22d3ee) · `pablos-barber/` (#240a24 + #ff4fd8) · `berber-ibrahim/` (açık #eaf1e6 + #2f6b3a) · `no7barbers/` (#0e0e10 + #ff8c1a)
- `roma-erkek-kuaforu/` (açık #f6ede1 + #c2562a) · `berber-volkan/` (açık #e9edf0 + #0f766e) · `furkan-celebi/` (#2a2622 + #d6c2a8) · `cy-barber/` (açık #f1ecfa + #6d3fd1)
