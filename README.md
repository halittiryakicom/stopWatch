# Geri Sayım Kronometresi

PyQt5 kullanılarak geliştirilmiş, modern ve kullanımı kolay bir geri sayım kronometresi uygulaması.

## 🚀 Özellikler

- ⏱️ Dakika bazlı geri sayım
- ➕ Hızlı zaman ekleme (+1, +5, +10 dakika)
- ⏯️ Başlat/Durdur/Devam Et işlevleri
- 🔄 Sıfırlama özelliği
- 🎨 Modern ve kullanıcı dostu arayüz
- 💻 Windows için .exe formatında derleme desteği

## 📋 Gereksinimler

- Python 3.10 veya üzeri
- PyQt5

## 🔧 Kurulum

### Gerekli Paketleri Yükleme

```bash
pip install PyQt5
```

### Uygulamayı Çalıştırma

```bash
python main.py
```

## 📦 Exe Dosyası Oluşturma

Uygulamayı Windows için bağımsız bir .exe dosyası olarak derlemek için:

1. cx_Freeze paketini yükleyin:

```bash
pip install cx_Freeze
```

2. Setup dosyasını çalıştırın:

```bash
python setup.py build
```

3. Oluşturulan .exe dosyası `build/` klasörü içinde bulunacaktır.

## 🎯 Kullanım

1. **Zaman Ekleme**: +1, +5 veya +10 butonlarına tıklayarak dakika ekleyin
2. **Başlatma**: "Başlat" butonuna tıklayarak geri sayımı başlatın
3. **Duraklatma**: "Durdur" butonuna tıklayarak geri sayımı duraklatın
4. **Devam Ettirme**: Duraklatılmış durumda "Başlat" butonuna tekrar basarak devam edin
5. **Sıfırlama**: "Sıfırla" butonuna tıklayarak zamanlayıcıyı 00:00'a döndürün

## 🎨 Arayüz

- **Başlat Butonu**: Mavi renkte, geri sayımı başlatır
- **Durdur Butonu**: Sarı renkte, geri sayımı duraklatır
- **Sıfırla Butonu**: Kırmızı renkte, kronometreyi sıfırlar
- **Zaman Ekleme Butonları**: Yeşil renkte, hızlı zaman ekleme için

## 📁 Proje Yapısı

```
stopwatch/
│
├── main.py              # Ana uygulama dosyası
├── setup.py             # Exe build konfigürasyonu
├── README.md            # Proje dokümantasyonu
├── kronometre.ico       # Uygulama ikonu (opsiyonel)
└── build/               # Derlenmiş exe dosyaları
```

## 🛠️ Teknik Detaylar

- **Framework**: PyQt5
- **GUI Bileşenleri**: QWidget, QPushButton, QLineEdit, QTimer
- **Zamanlayıcı**: QTimer ile 1 saniye aralıklarla güncelleme
- **Build Tool**: cx_Freeze

## 📝 Lisans

Bu proje açık kaynak kodludur ve herkes tarafından kullanılabilir.

## 👨‍💻 Geliştirici

Geliştirme ve önerileriniz için pull request gönderebilirsiniz.

## 🐛 Bilinen Sorunlar

Şu anda bilinen bir sorun bulunmamaktadır. Bir sorunla karşılaşırsanız lütfen issue açınız.

## 🔗 İletişim ve Linkler

Aşağıdaki kanallar üzerinden bana ulaşabilirsiniz:

- 🌐 **Web Sitesi**: [https://www.halittiryaki.com/](https://www.halittiryaki.com/)
- 🐦 **X (Twitter)**: [@halittiryakicom](https://x.com/halittiryakicom)
- 📸 **Instagram**: [@halittiryakicom](https://instagram.com/halittiryakicom)
- 💼 **LinkedIn**: [in/halittiryaki](https://linkedin.com/in/halittiryaki)

---

<div align="center">

**⭐ Projeyi beğendiyseniz yıldız vermeyi unutmayın!**

Made with ❤️ by [Halit Tiryaki](https://www.halittiryaki.com)

</div>

---

**Not**: Bu uygulama Windows, macOS ve Linux sistemlerinde çalışabilir, ancak .exe dosyası sadece Windows için üretilmiştir.
