import json

from models import randevu_olustur_sozlukten

DOSYA_ADI = "randevular.json"



def randevulari_yukle(dosya_adi=DOSYA_ADI):
    try:
        with open(dosya_adi, "r", encoding="utf-8") as dosya:
            veriler = json.load(dosya)
    except FileNotFoundError:
        print(f"Uyarı: '{dosya_adi}' dosyası bulunamadı. Boş randevu listesiyle devam ediliyor.")
        return []
    except json.JSONDecodeError:
        print(f"Uyarı: '{dosya_adi}' dosyası bozuk. Boş randevu listesiyle devam ediliyor.")
        return []

    randevular = []
    for veri in veriler:
        randevular.append(randevu_olustur_sozlukten(veri))
    return randevular



def randevulari_kaydet(randevular, dosya_adi=DOSYA_ADI):
    veriler = []
    for randevu in randevular:
        veriler.append(randevu.to_dict())

    try:
        with open(dosya_adi, "w", encoding="utf-8") as dosya:
            json.dump(veriler, dosya, ensure_ascii=False, indent=2)
    except OSError as hata:
        print(f"Uyarı: '{dosya_adi}' dosyasına yazılamadı, değişiklikler kaydedilmedi. ({hata})")