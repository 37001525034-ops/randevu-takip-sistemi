# Sağlıklı Yaşam Kompleksi Randevu ve Gelir Takip Sistemi

Python ile geliştirilmiş, nesne yönelimli programlama (OOP), JSON veri depolama, NumPy ve Pandas analiz modüllerini içeren terminal tabanlı randevu ve gelir takip uygulamasıdır.

## Özellikler

- **OOP ve Kalıtım (`models.py`):** `Randevu` ana sınıfından türeyen `StandartRandevu` ve `VipRandevu` (+250 TL ücret / +75 TL maliyet farkı) alt sınıfları.
- **Kalıcı Veri Saklama (`storage.py` & `randevular.json`):** UTF-8 destekli JSON okuma/yazma, hata yakalama ve 22 örnek kayıt.
- **Randevu İşlemleri (`operations.py`):** Yeni randevu ekleme, aktif randevu saat çakışma kontrolü, tarih/saat doğrulama, Türkçe karakter uyumlu arama, tarih filtreleme, durum güncelleme ve erteleme.
- **Veri Analizi (`analytics.py`):**
  - **NumPy:** Gerçekleşen gelir, toplam maliyet, net kâr, kâr marjı, ortalama/min/max ücret ve standart sapma.
  - **Pandas:** Hizmet bazlı kârlılık sıralaması, Standart vs VIP karşılaştırması, durum dağılımı ve en yoğun tarih/saatler.

## Proje Yapısı

```text
randevu-takip-sistemi/
├── main.py            # Terminal kullanıcı arayüzü ve ana menü
├── models.py          # Randevu, StandartRandevu, VipRandevu sınıfları ve hizmet tarifeleri
├── storage.py         # JSON okuma ve yazma fonksiyonları
├── operations.py      # İş kuralları, çakışma kontrolü ve filtreleme
├── analytics.py       # NumPy ve Pandas raporlama fonksiyonları
├── randevular.json    # Örnek randevu veri seti (22 kayıt)
└── requirements.txt   # Gerekli kütüphaneler (numpy, pandas)