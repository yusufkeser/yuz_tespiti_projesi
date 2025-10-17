# 🧠 Basit Yüz Tespit Uygulaması (Python + OpenCV)

Bu proje, bilgisayar kamerasından alınan canlı görüntü üzerinde **gerçek zamanlı yüz tespiti** yapar. Python’un OpenCV kütüphanesini kullanır ve “öğrenci işi” seviyesinde sade, anlaşılır bir örnektir.

---

## 📂 Proje Yapısı

```
YuzTespitiProjesi/
├─ requirements.txt       → Gerekli kütüphaneler
├─ README.md              → Bu açıklama dosyası
├─ src/
│   ├─ main.py            → Programın ana dosyası (çalıştırılacak dosya)
│   ├─ face_detector.py   → Yüz tespit işlemlerini yapan sınıf
│   └─ utils.py           → Kamera kontrolü ve yardımcı fonksiyonlar
└─ screenshots/           → (Opsiyonel) Ekran görüntülerini koymak için klasör
```

---

## ⚙️ Kurulum Adımları

1️⃣ **Python sürümünü kontrol et**
Terminale şunu yaz:

```bash
python --version
```

➡️ 3.8 veya üzeri bir sürüm görmelisin.

2️⃣ **Gerekli kütüphaneleri yükle**
Proje klasöründe şu komutu çalıştır:

```bash
pip install -r requirements.txt
```

3️⃣ **Kameranın çalıştığından emin ol**
Laptop veya harici kameran bağlı olmalı. Eğer başka bir program (Zoom, Discord vb.) kamerayı kullanıyorsa kapat.

4️⃣ **Projeyi çalıştır**
Proje ana klasöründeyken terminale şunu yaz:

```bash
python src/main.py
```

> 💡 Eğer Windows kullanıyorsan: `py src/main.py` da çalışır.

---

## 🧩 Programın Çalışma Mantığı

1. Program, bilgisayarının kamerasını açar.
2. Görüntü gri tonlamaya dönüştürülür (yüz tespiti bu şekilde daha hızlıdır).
3. OpenCV’nin hazır **Haar Cascade** modelini kullanarak görüntüdeki yüzleri arar.
4. Yüz bulunduğunda:

   * Yüzün etrafına yeşil dikdörtgen çizilir.
   * Üst kısmına **“Yuz Tespit Edildi”** yazısı eklenir.
   * Sol üst köşede **“Yuz sayisi: X”** bilgisi gösterilir.
5. Klavyeden **`q`** tuşuna basıldığında program kapanır.

---

## 💻 Kullanım Örneği

1️⃣ Uygulamayı başlat:

```
python src/main.py
```

2️⃣ Terminalde şu yazıyı göreceksin:

```
Kamera başlatıldı — çıkmak için 'q' tuşuna bas.
```

3️⃣ Kamera penceresi açılacak.

* Eğer kamerada yüz görünüyorsa, ekranda yeşil bir kutu belirir.
* "Yuz Tespit Edildi" yazısı çıkar.
* Üstte “Yuz sayisi: 1” gibi bir bilgi yazar.

4️⃣ Uygulamadan çıkmak için `q` tuşuna bas.
Terminalde:

```
Çıkış yapılıyor...
```

mesajı görünecek ve pencere kapanacaktır.

---

## 🧾 Örnek Ekran Görüntüsü

```
------------------------------------
|  📷 Kameradan görüntü             |
|  🟩 [Yuz Tespit Edildi]          |
|  👤 Yuz sayisi: 1                |
------------------------------------
```

Gerçek pencerede, yüzünün etrafında yeşil bir dikdörtgen çıkar ve üst kısmında yazı görünür.

---

## 🧱 Dosyaların Kısa Açıklamaları

| Dosya Adı          | Açıklama                                                                  |
| ------------------ | ------------------------------------------------------------------------- |
| `main.py`          | Kamerayı başlatır, yüz tespitini yönetir, kullanıcı etkileşimini sağlar.  |
| `face_detector.py` | OpenCV’nin Haar Cascade modelini kullanarak yüzleri tespit eder ve çizer. |
| `utils.py`         | Kamera çalışıyor mu diye kontrol eder ve küçük log mesajları üretir.      |
| `requirements.txt` | Projeyi çalıştırmak için gereken Python kütüphanelerini listeler.         |
| `screenshots/`     | (İsteğe bağlı) Çalışan uygulamanın ekran görüntülerini koyabilirsin.      |

---

## ⚠️ Sık Karşılaşılan Hatalar & Çözümler

**1️⃣ Kamera Açılmıyor:**

* Başka bir uygulama kamerayı kullanıyor olabilir. Zoom, Discord, Teams gibi programları kapat.
* `cv2.VideoCapture(0)` yerine `cv2.VideoCapture(1)` deneyebilirsin (harici kamera için).

**2️⃣ ModuleNotFoundError: 'cv2' yok:**

* Kütüphane yüklenmemiştir. Terminale:

  ```bash
  pip install opencv-python
  ```

  yaz.

**3️⃣ IndentationError:**

* Python girintiye duyarlıdır. Fonksiyon içindeki satırların 4 boşluk içeriden başladığından emin ol.

**4️⃣ Yüz algılama çok yavaş:**

* `scaleFactor=1.3` değerini `1.5` yapabilirsin. Daha az hassas ama daha hızlı olur.

---


## ✅ Özet

| Özellik        | Açıklama                          |
| -------------- | --------------------------------- |
| Dil            | Python 3                          |
| Kütüphaneler   | OpenCV, NumPy                     |
| Zorluk         | Başlangıç düzeyi                  |
| Çalışma Ortamı | Tüm işletim sistemlerinde çalışır |
| Çıkış Tuşu     | `q`                               |

---
