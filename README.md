# Sanyi Lights Türkiye - Instagram takvimi

- `takvim.json`: gönderi sırası (tarih, tur, ürün, görsel adresi, metin). Saat dilimi Europe/Istanbul.
- `gorseller/tur1`, `gorseller/tur2`: yayınlanacak görseller. Tur 1 sahne ışıkları, tur 2 beyaz stüdyo ve kırmızı halka kompozisyonu.
- `kaynak/`: yeni turlar için gerçek ürün fotoğrafları (`urun_foto`), ürün verileri (`urunler.txt`, `build.py`) ve şablon (`tur.py`, `t.html`).

## Yeni tur kuralları
1. Takvim bitince bütün ürünlerle başa dönülür ve öncekilerden farklı bir kompozisyon kullanılır.
2. Ürün fotoğrafı değiştirilmez: ekran, düğme veya parça eklenmez, yapay zekâya çizdirilmez.
3. İnsan veya karakter yok. Teknik değerler yalnızca katalog verisinden alınır.
4. CONSOLE 150, CONSOLE 300 ve CONSOLE 107 hiçbir şekilde paylaşılmaz (kullanıcı talimatı).
5. SHACKLE 4.75T paylaşılmaz (katalogda ad 4.75T, çalışma yükü 3 ton yazıyor; doğrulanmadı).
6. Her gönderi aynı saatte hikâyede de paylaşılır: `hikaye` alanındaki 1080x1920 görsel (`kaynak/hikaye.py`).
