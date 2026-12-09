from datetime import datetime

from models import HIZMETLER, StandartRandevu, VipRandevu
from storage import randevulari_kaydet

TARIH_BICIMI = "%d.%m.%Y"
GECERLI_SAATLER = [
    "09:00", "10:00", "11:00", "12:00", "13:00",
    "14:00", "15:00", "16:00", "17:00", "18:00",
]



def tarih_gecerli_mi(tarih):
    try:
        cozulen_tarih = datetime.strptime(tarih, TARIH_BICIMI)
    except ValueError:
        return False
    return cozulen_tarih.strftime(TARIH_BICIMI) == tarih



def saat_gecerli_mi(saat):
    return saat in GECERLI_SAATLER



def saat_cakismasi_var_mi(randevular, tarih, saat, haric_id=None):
    for randevu in randevular:
        if randevu.randevu_id == haric_id:
            continue
        if randevu.durum == "aktif" and randevu.tarih == tarih and randevu.saat == saat:
            return True
    return False



def yeni_id_uret(randevular):
    if len(randevular) == 0:
        return 1
    en_buyuk_id = 0
    for randevu in randevular:
        if randevu.randevu_id > en_buyuk_id:
            en_buyuk_id = randevu.randevu_id
    return en_buyuk_id + 1



def randevu_bul(randevular, randevu_id):
    for randevu in randevular:
        if randevu.randevu_id == randevu_id:
            return randevu
    return None



def kucuk_harfe_cevir(metin):
    metin = metin.replace("İ", "i").replace("I", "ı")
    return metin.lower()



def randevu_ekle(randevular, musteri_adi, tarih, saat, hizmet, tip="Standart"):
    musteri_adi = musteri_adi.strip()
    if musteri_adi == "":
        return (False, "Müşteri adı boş olamaz.")

    if hizmet not in HIZMETLER:
        hizmetler = ", ".join(HIZMETLER)
        return (False, f"Geçersiz hizmet: '{hizmet}'. Geçerli hizmetler: {hizmetler}.")

    if not tarih_gecerli_mi(tarih):
        return (False, "Geçersiz tarih. GG.AA.YYYY biçiminde girin (örn. 15.12.2026).")

    if not saat_gecerli_mi(saat):
        return (False, "Geçersiz saat. 09:00 ile 18:00 arasında tam saat girin (örn. 14:00).")

    if saat_cakismasi_var_mi(randevular, tarih, saat):
        return (False, f"{tarih} {saat} için zaten aktif bir randevu var.")

    randevu_id = yeni_id_uret(randevular)
    ucret = HIZMETLER[hizmet]["ucret"]
    maliyet = HIZMETLER[hizmet]["maliyet"]

    if tip == "VIP":
        randevu = VipRandevu(randevu_id, musteri_adi, tarih, saat, hizmet, ucret, maliyet)
    else:
        randevu = StandartRandevu(randevu_id, musteri_adi, tarih, saat, hizmet, ucret, maliyet)

    randevular.append(randevu)
    randevulari_kaydet(randevular)
    return (True, f"Randevu eklendi: {randevu}")



def randevulari_listele(randevular, durum=None):
    if durum is None:
        return list(randevular)
    sonuc = []
    for randevu in randevular:
        if randevu.durum == durum:
            sonuc.append(randevu)
    return sonuc



def musteri_ara(randevular, aranan):
    aranan = kucuk_harfe_cevir(aranan.strip())
    sonuc = []
    for randevu in randevular:
        if aranan in kucuk_harfe_cevir(randevu.musteri_adi):
            sonuc.append(randevu)
    return sonuc



def tarihe_gore_filtrele(randevular, tarih):
    sonuc = []
    for randevu in randevular:
        if randevu.tarih == tarih:
            sonuc.append(randevu)
    return sonuc



def randevu_durum_guncelle(randevular, randevu_id, yeni_durum):
    if yeni_durum not in ("tamamlandi", "iptal"):
        return (False, "Geçersiz durum. Yeni durum 'tamamlandi' veya 'iptal' olmalıdır.")

    randevu = randevu_bul(randevular, randevu_id)
    if randevu is None:
        return (False, f"{randevu_id} numaralı randevu bulunamadı.")

    if randevu.durum != "aktif":
        mesaj = (f"{randevu_id} numaralı randevunun durumu zaten '{randevu.durum}'. "
                 "Sadece aktif randevular güncellenebilir.")
        return (False, mesaj)

    randevu.durum = yeni_durum
    randevulari_kaydet(randevular)
    return (True, f"{randevu_id} numaralı randevunun durumu '{yeni_durum}' olarak güncellendi.")



def randevu_ertele(randevular, randevu_id, yeni_tarih, yeni_saat):
    randevu = randevu_bul(randevular, randevu_id)
    if randevu is None:
        return (False, f"{randevu_id} numaralı randevu bulunamadı.")

    if randevu.durum != "aktif":
        mesaj = (f"{randevu_id} numaralı randevunun durumu '{randevu.durum}'. "
                 "Sadece aktif randevular ertelenebilir.")
        return (False, mesaj)

    if not tarih_gecerli_mi(yeni_tarih):
        return (False, "Geçersiz tarih. GG.AA.YYYY biçiminde girin (örn. 15.12.2026).")

    if not saat_gecerli_mi(yeni_saat):
        return (False, "Geçersiz saat. 09:00 ile 18:00 arasında tam saat girin (örn. 14:00).")

    if saat_cakismasi_var_mi(randevular, yeni_tarih, yeni_saat, haric_id=randevu_id):
        return (False, f"{yeni_tarih} {yeni_saat} için başka bir aktif randevu var.")

    randevu.tarih = yeni_tarih
    randevu.saat = yeni_saat
    randevulari_kaydet(randevular)
    return (True, f"{randevu_id} numaralı randevu {yeni_tarih} {yeni_saat} tarihine ertelendi.")