from models import HIZMETLER, VIP_UCRET_FARKI
from storage import randevulari_yukle
from operations import (
    randevu_ekle,
    randevulari_listele,
    musteri_ara,
    tarihe_gore_filtrele,
    randevu_durum_guncelle,
    randevu_ertele,
)
from analytics import (
    genel_finans_ozeti,
    hizmet_bazli_analiz,
    tip_karsilastirmasi,
    yogunluk_analizi,
    tum_raporlari_goster,
)



def listeyi_yazdir(liste, baslik):
    print(f"\n--- {baslik} ({len(liste)} kayıt) ---")
    if len(liste) == 0:
        print("Gösterilecek randevu bulunamadı.")
        return
    for randevu in liste:
        print(randevu)



def id_al(mesaj):
    girdi = input(mesaj).strip()
    try:
        return int(girdi)
    except ValueError:
        print("Hata: Lütfen geçerli bir randevu numarası (sayı) girin.")
        return None



def randevu_ekle_ekrani(randevular):
    print("\n--- YENİ RANDEVU EKLE ---")
    musteri_adi = input("Müşteri adı soyadı: ")
    tarih = input("Tarih (GG.AA.YYYY, örn. 20.12.2026): ").strip()
    saat = input("Saat (09:00 - 18:00 arası tam saat, örn. 14:00): ").strip()

    hizmet_listesi = list(HIZMETLER.keys())
    print("\nHizmetler:")
    for i, ad in enumerate(hizmet_listesi, start=1):
        ucret = HIZMETLER[ad]["ucret"]
        print(f"  {i}. {ad} ({ucret} TL)")

    try:
        hizmet_secim = int(input("Hizmet numarası seçin: ").strip())
        if hizmet_secim < 1 or hizmet_secim > len(hizmet_listesi):
            print("Hata: Geçersiz hizmet numarası.")
            return
        hizmet = hizmet_listesi[hizmet_secim - 1]
    except ValueError:
        print("Hata: Lütfen bir sayı girin.")
        return

    print(f"\nRandevu Tipi:\n  1. Standart\n  2. VIP (+{VIP_UCRET_FARKI} TL)")
    tip_secim = input("Seçiminiz (1 veya 2): ").strip()
    if tip_secim == "2":
        tip = "VIP"
    elif tip_secim == "1":
        tip = "Standart"
    else:
        print("Hata: Geçersiz randevu tipi seçimi.")
        return

    basarili, mesaj = randevu_ekle(randevular, musteri_adi, tarih, saat, hizmet, tip)
    print(f"\n{mesaj}")



def listeleme_ekrani(randevular):
    print("\n--- RANDEVULARI LİSTELE ---")
    print("1. Tüm Randevular")
    print("2. Sadece Aktif Randevular")
    print("3. Sadece Tamamlanan Randevular")
    print("4. Sadece İptal Edilen Randevular")
    secim = input("Seçiminiz: ").strip()

    secenekler = {
        "1": (None, "TÜM RANDEVULAR"),
        "2": ("aktif", "AKTİF RANDEVULAR"),
        "3": ("tamamlandi", "TAMAMLANAN RANDEVULAR"),
        "4": ("iptal", "İPTAL EDİLEN RANDEVULAR"),
    }

    if secim not in secenekler:
        print("Hata: Geçersiz seçim.")
        return

    durum, baslik = secenekler[secim]
    liste = randevulari_listele(randevular, durum=durum)
    listeyi_yazdir(liste, baslik)



def durum_guncelleme_ekrani(randevular):
    aktifler = randevulari_listele(randevular, durum="aktif")
    listeyi_yazdir(aktifler, "AKTİF RANDEVULAR")
    if len(aktifler) == 0:
        return

    randevu_id = id_al("\nGüncellenecek randevu numarası (ID): ")
    if randevu_id is None:
        return

    print("Yeni Durum:\n  1. Tamamlandı\n  2. İptal")
    secim = input("Seçiminiz (1 veya 2): ").strip()
    if secim == "1":
        yeni_durum = "tamamlandi"
    elif secim == "2":
        yeni_durum = "iptal"
    else:
        print("Hata: Geçersiz durum seçimi.")
        return

    basarili, mesaj = randevu_durum_guncelle(randevular, randevu_id, yeni_durum)
    print(f"\n{mesaj}")



def erteleme_ekrani(randevular):
    aktifler = randevulari_listele(randevular, durum="aktif")
    listeyi_yazdir(aktifler, "ERTELENEBİLİR AKTİF RANDEVULAR")
    if len(aktifler) == 0:
        return

    randevu_id = id_al("\nErtelenecek randevu numarası (ID): ")
    if randevu_id is None:
        return

    yeni_tarih = input("Yeni tarih (GG.AA.YYYY): ").strip()
    yeni_saat = input("Yeni saat (09:00 - 18:00 tam saat): ").strip()

    basarili, mesaj = randevu_ertele(randevular, randevu_id, yeni_tarih, yeni_saat)
    print(f"\n{mesaj}")



def raporlar_ekrani(randevular):
    print("\n--- FİNANS VE YOĞUNLUK RAPORLARI ---")
    print("1. Tüm Raporları Göster")
    print("2. Genel Finans Özeti (NumPy)")
    print("3. Hizmet Bazlı Performans Analizi (Pandas)")
    print("4. Standart vs VIP Karşılaştırması (Pandas)")
    print("5. Durum ve Yoğunluk Analizi (Pandas)")
    secim = input("Seçiminiz: ").strip()

    if secim == "1":
        tum_raporlari_goster(randevular)
    elif secim == "2":
        genel_finans_ozeti(randevular)
    elif secim == "3":
        hizmet_bazli_analiz(randevular)
    elif secim == "4":
        tip_karsilastirmasi(randevular)
    elif secim == "5":
        yogunluk_analizi(randevular)
    else:
        print("Hata: Geçersiz rapor seçimi.")



def main():
    randevular = randevulari_yukle()
    print(f"\nSistem hazır. {len(randevular)} randevu kaydı yüklendi.")

    while True:
        print("\n" + "=" * 50)
        print("SAĞLIKLI YAŞAM KOMPLEKSİ RANDEVU VE GELİR SİSTEMİ")
        print("=" * 50)
        print("1. Yeni Randevu Ekle")
        print("2. Randevuları Listele")
        print("3. Müşteri Adına Göre Ara")
        print("4. Tarihe Göre Filtrele")
        print("5. Randevu Tamamla / İptal Et")
        print("6. Randevu Ertele")
        print("7. Finans ve Yoğunluk Raporları (NumPy / Pandas)")
        print("0. Çıkış")

        secim = input("\nİşlem seçiniz: ").strip()

        if secim == "1":
            randevu_ekle_ekrani(randevular)
        elif secim == "2":
            listeleme_ekrani(randevular)
        elif secim == "3":
            aranan = input("Aranacak müşteri adı: ")
            sonuc = musteri_ara(randevular, aranan)
            listeyi_yazdir(sonuc, f"ARAMA SONUCU: '{aranan}'")
        elif secim == "4":
            tarih = input("Filtrelenecek tarih (GG.AA.YYYY): ").strip()
            sonuc = tarihe_gore_filtrele(randevular, tarih)
            listeyi_yazdir(sonuc, f"TARİH FİLTRESİ: {tarih}")
        elif secim == "5":
            durum_guncelleme_ekrani(randevular)
        elif secim == "6":
            erteleme_ekrani(randevular)
        elif secim == "7":
            raporlar_ekrani(randevular)
        elif secim == "0":
            print("Programdan çıkılıyor. İyi günler.")
            break
        else:
            print("Geçersiz seçim. Lütfen 0 ile 7 arasında bir sayı girin.")


if __name__ == "__main__":
    main()