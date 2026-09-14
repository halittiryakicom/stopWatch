# Stopwatch — Yol Haritası

> Son güncelleme: 31 Mart 2026  
> **Amaç:** Geri sayım yapan basit masaüstü kronometre uygulaması.

---

## 📌 Proje Özeti

| Özellik | Detay |
|---------|-------|
| Stack | Python 3.x, PyQt5, QTimer |
| Derleme | cx_Freeze → Windows `.exe` |
| Çalıştırma | `python main.py` |
| Platform | Windows (birincil); Linux/macOS PyQt5 kurulu ise çalışır |
| Bağımlılıklar | `PyQt5`, `cx_Freeze` (yalnızca derleme için) |

---

## 🎯 Özellik Genel Bakış

- **Geri sayım**: Süre belirlenip Başlat'a basılınca sayaç geriye doğru iner.
- **Hızlı süre ekleme**: +1, +5, +10 dakika butonları.
- **Başlat / Durdur / Sıfırla** kontrolleri.
- **Duraklatma ve devam**: Durdur → Başlat akışı.
- **Süre dolunca bip + uyarı**: `QApplication.beep()` + `QMessageBox`.
- **Negatif süre engeli**: `0:00`'ın altına geçiş önlenir, otomatik durdurulur.

---

## ✅ Tamamlananlar

### Temel İşlevler
- [x] **QTimer tabanlı geri sayım** — 1 saniyelik aralıklarla `QTimer.timeout` sinyali
- [x] **+1 / +5 / +10 dakika butonları** — Çalışır veya duraklatılmış durumda süre ekler
- [x] **Başlat** — Yeni sayım başlatır; duraklatılmış sayımı devam ettirir
- [x] **Durdur** — Sayımı duraklatır (`is_paused = True`)
- [x] **Sıfırla** — Timer durdurulur, `remaining_time = 0`, ekran `00:00` gösterir
- [x] **Merkezi zaman gösterim yardımcısı** — `_set_display_from_seconds()` ile `MM:SS` formatlı tutarlı gösterim

### Güvenlik & Uyarılar
- [x] **Süre dolunca ses** — `QApplication.beep()` ile sistem bip sesi; `remaining_time == 0` koşulunda tetiklenir
- [x] **Süre dolunca ekran uyarısı** — `QMessageBox.information("⏰ Süre doldu!")` diyalogu
- [x] **Sıfır sürede başlatma engeli** — `remaining_time <= 0` iken Başlat'a basılırsa uyarı verilir, sayaç başlamaz
- [x] **Negatif geçiş engeli** — `remaining_time < 0` durumunda timer otomatik durur, `QMessageBox.warning` gösterilir
- [x] **`ValueError` koruması** — `MM:SS` ayrıştırma hatasında graceful sıfırlama

### Arayüz
- [x] **44px QLineEdit gösterge** — Ortaya hizalı, beyaz kart tasarımı
- [x] **Buton renk kodlaması** — Yeşil (+dk), Mavi (Başlat), Sarı (Durdur), Kırmızı (Sıfırla)
- [x] **Hover efektleri** — Tüm butonlarda renk geçişi
- [x] **Sabit pencere boyutu** — `setFixedSize(400, 380)`
- [x] **İlerleme çubuğu** — `QProgressBar`; başlangıç süresine oranla kalan yüzdesi; kırmızıya dönen son 10%
- [x] **Klavye kısayolları** — `keyPressEvent`: Space = Başlat/Durdur, R = Sıfırla, `+` = +1, `-` = -1 dakika
- [x] **Sistem tepsisi simgesi** — `QSystemTrayIcon` + pencere `closeEvent` override; küçültülünce arka planda çalışmaya devam

### Derleme
- [x] **cx_Freeze ile .exe** — `setup.py` ile `build/exe.win-amd64-3.x/` altına Windows çalıştırılabiliri üretilir

---

## 🔧 Yapılacaklar

### Orta Öncelik

| Görev | Açıklama |
|-------|----------|
| **Pomodoro modu** | 25 dk çalış / 5 dk mola döngüsü; otomatik geçiş; aşama göstergesi label'ı |

### Düşük Öncelik

| Görev | Açıklama |
|-------|----------|
| **Tam ekran modu** | `showFullScreen()` / `showNormal()` toggle; büyük point-size font |
| **Çoklu sayaç** | "Yeni Sayaç" butonu ile bağımsız `Kronometre` penceresi açılması |
| **Tema desteği** — Koyu / açık PyQt5 `QPalette`; son 30 saniyede kırmızı renk uyarısı |
| **Web uygulamasına taşıma** | ProgramHub `/apps/tools/stopwatch` altında HTML/JS versiyonu zaten mevcut |

---

## 🗂️ Klasör Yapısı

```
stopwatch/
├── main.py          # Tek dosya uygulama; Kronometre sınıfı
├── setup.py         # cx_Freeze derleme konfigürasyonu
├── kronometre.ico   # Pencere ikonu (varsa)
├── README.md
└── build/
    ├── exe.win-amd64-3.10/   # Python 3.10 derlemesi
    └── exe.win-amd64-3.13/   # Python 3.13 derlemesi
```

---

## 🔗 Web Sürümü

ProgramHub içinde web sürümü mevcuttur:  
**`/apps/tools/stopwatch`** — Vanilla JS, tam aynı UI mantığı; ses uyarısı, negatif koruma.

---

## ⚙️ Bağımlılıklar

```
PyQt5>=5.15
cx_Freeze>=6.15   # Yalnızca derleme için
```

---

## ⚠️ Teknik Notlar

- `QApplication.beep()` Windows'ta mevcut sistem sesi ile çalar; ses kartı yoksa sessiz olabilir.
- `QMessageBox` modal bloklayıcıdır — gösterildiği süre boyunca `QTimer` askıya alınmaz; dialog kapatılınca akış devam eder.
- Duraklatma durumunda (`is_paused = True`) `add_time()` çağrısı `remaining_time`'ı doğrudan günceller ve ekranı yeniler.
- cx_Freeze çıktı klasörü `frozen_application_license.txt` ve `lib/` alt klasörlerini içerir; tüm klasör birlikte dağıtılmalıdır.
- **İlerleme çubuğu**: `initial_time` saılı sayaç başlatıldığında kaydedilir; kalan sürenin yüzedesine göre dinamik renk değişir.
- **Sistem tepsisi**: `closeEvent` override edilmiş — pencere kappanırken uygulamın arka planda çalışmaya devam etmesi sağlanır; Çıkış menüsü kullanarak kapatılabilir.
- **Klavye kısayolları**:
  - `Space` — Başlatma/Durdurma toggle'ı
  - `R` — Sıfırla
  - `+` veya `=` — +1 dakika
  - `-` — -1 dakika (negatif koruma etkin)
