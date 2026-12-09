import numpy as np
import pandas as pd



def dataframe_olustur(randevular):
    if len(randevular) == 0:
        return pd.DataFrame()

    veriler = []
    for randevu in randevular:
        veriler.append(randevu.to_dict())

    df = pd.DataFrame(veriler)
    df["kar"] = df["ucret"] - df["maliyet"]
    return df



def genel_finans_ozeti(randevular):
    print("\n" + "=" * 55)
    print("1. GENEL FİNANS ÖZETİ (NumPy)")
    print("=" * 55)

    df = dataframe_olustur(randevular)
    if df.empty:
        print("Analiz için kayıtlı randevu bulunamadı.")
        return

    tamamlananlar = df[df["durum"] == "tamamlandi"]
    aktifler = df[df["durum"] == "aktif"]
    iptaller = df[df["durum"] == "iptal"]

    if tamamlananlar.empty:
        print("Henüz tamamlanmış randevu olmadığı için gerçekleşen gelir hesaplanamadı.")
    else:
        ucretler = np.array(tamamlananlar["ucret"], dtype=float)
        maliyetler = np.array(tamamlananlar["maliyet"], dtype=float)
        karlar = np.array(tamamlananlar["kar"], dtype=float)

        toplam_gelir = np.sum(ucretler)
        toplam_maliyet = np.sum(maliyetler)
        net_kar = np.sum(karlar)
        kar_marji = (net_kar / toplam_gelir) * 100 if toplam_gelir > 0 else 0.0

        print(f"Tamamlanan Randevu Sayısı : {len(ucretler)}")
        print(f"Gerçekleşen Toplam Gelir  : {toplam_gelir:.2f} TL")
        print(f"Toplam Maliyet            : {toplam_maliyet:.2f} TL")
        print(f"Net Kâr                   : {net_kar:.2f} TL")
        print(f"Kâr Marjı                 : %{kar_marji:.2f}")
        print(f"Ortalama Randevu Ücreti   : {np.mean(ucretler):.2f} TL")
        print(f"En Düşük / En Yüksek Ücret: {np.min(ucretler):.2f} TL / {np.max(ucretler):.2f} TL")
        print(f"Ücret Standart Sapması    : {np.std(ucretler):.2f} TL")

    beklenen_gelir = float(np.sum(np.array(aktifler["ucret"], dtype=float))) if not aktifler.empty else 0.0
    print("-" * 55)
    print(f"Aktif Randevu Sayısı      : {len(aktifler)} (Beklenen Gelir: {beklenen_gelir:.2f} TL)")
    print(f"İptal Edilen Randevu      : {len(iptaller)}")



def hizmet_bazli_analiz(randevular):
    print("\n" + "=" * 55)
    print("2. HİZMET BAZLI PERFORMANS ANALİZİ (Pandas)")
    print("=" * 55)

    df = dataframe_olustur(randevular)
    tamamlananlar = df[df["durum"] == "tamamlandi"] if not df.empty else pd.DataFrame()

    if tamamlananlar.empty:
        print("Hizmet bazlı analiz için tamamlanmış randevu bulunamadı.")
        return

    ozet = tamamlananlar.groupby("hizmet").agg(
        Adet=("randevu_id", "count"),
        Toplam_Gelir=("ucret", "sum"),
        Toplam_Maliyet=("maliyet", "sum"),
        Toplam_Kar=("kar", "sum"),
        Ort_Ucret=("ucret", "mean"),
    ).sort_values("Toplam_Kar", ascending=False)

    ozet["Ort_Ucret"] = ozet["Ort_Ucret"].round(2)
    print(ozet.to_string())

    en_karli_hizmet = ozet.index[0]
    en_yuksek_kar = ozet["Toplam_Kar"].iloc[0]
    print(f"\nEn çok kâr getiren hizmet: {en_karli_hizmet} ({en_yuksek_kar:.2f} TL)")



def tip_karsilastirmasi(randevular):
    print("\n" + "=" * 55)
    print("3. STANDART vs VIP KARŞILAŞTIRMASI (Pandas)")
    print("=" * 55)

    df = dataframe_olustur(randevular)
    tamamlananlar = df[df["durum"] == "tamamlandi"] if not df.empty else pd.DataFrame()

    if tamamlananlar.empty:
        print("Karşılaştırma için tamamlanmış randevu bulunamadı.")
        return

    ozet = tamamlananlar.groupby("tip").agg(
        Adet=("randevu_id", "count"),
        Toplam_Gelir=("ucret", "sum"),
        Ort_Ucret=("ucret", "mean"),
        Toplam_Kar=("kar", "sum"),
    )

    ozet["Ort_Ucret"] = ozet["Ort_Ucret"].round(2)
    print(ozet.to_string())



def yogunluk_analizi(randevular):
    print("\n" + "=" * 55)
    print("4. DURUM VE YOĞUNLUK ANALİZİ (Pandas)")
    print("=" * 55)

    df = dataframe_olustur(randevular)
    if df.empty:
        print("Yoğunluk analizi için kayıtlı randevu bulunamadı.")
        return

    print("Genel Durum Dağılımı:")
    for durum, adet in df["durum"].value_counts().items():
        print(f"  - {durum}: {adet} randevu")

    gecerli = df[df["durum"] != "iptal"]
    if gecerli.empty:
        print("\nİptal edilmemiş randevu bulunamadı.")
        return

    print("\nEn Yoğun 3 Tarih (Aktif + Tamamlandı):")
    for tarih, adet in gecerli["tarih"].value_counts().head(3).items():
        print(f"  - {tarih}: {adet} randevu")

    print("\nEn Yoğun 3 Saat (Aktif + Tamamlandı):")
    for saat, adet in gecerli["saat"].value_counts().head(3).items():
        print(f"  - {saat}: {adet} randevu")



def tum_raporlari_goster(randevular):
    genel_finans_ozeti(randevular)
    hizmet_bazli_analiz(randevular)
    tip_karsilastirmasi(randevular)
    yogunluk_analizi(randevular)