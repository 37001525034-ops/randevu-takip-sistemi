HIZMETLER = {
    "Masaj": {"ucret": 1200, "maliyet": 450},
    "Pilates": {"ucret": 900, "maliyet": 300},
    "Diyetisyen": {"ucret": 750, "maliyet": 250},
    "Sauna & Spa": {"ucret": 1000, "maliyet": 400},
    "Fizyoterapi": {"ucret": 1400, "maliyet": 600},
}


VIP_UCRET_FARKI = 250
VIP_MALIYET_FARKI = 75



class Randevu:
    def __init__(self, randevu_id, musteri_adi, tarih, saat, hizmet, ucret, maliyet, durum="aktif"):
        self.randevu_id = randevu_id    
        self.musteri_adi = musteri_adi  
        self.tarih = tarih              
        self.saat = saat                
        self.hizmet = hizmet            
        self.ucret = ucret              
        self.maliyet = maliyet          
        self.durum = durum              
        self.tip = "Genel"              

    
    def kar_hesapla(self):
        return self.ucret - self.maliyet

    
    def to_dict(self):
        return {
            "randevu_id": self.randevu_id,
            "musteri_adi": self.musteri_adi,
            "tarih": self.tarih,
            "saat": self.saat,
            "hizmet": self.hizmet,
            "ucret": self.ucret,
            "maliyet": self.maliyet,
            "durum": self.durum,
            "tip": self.tip,
        }

    
    def __str__(self):
        return (f"#{self.randevu_id} | {self.musteri_adi} | {self.tarih} {self.saat} | "
                f"{self.hizmet} ({self.tip}) | {self.ucret} TL | {self.durum}")



class StandartRandevu(Randevu):
    def __init__(self, randevu_id, musteri_adi, tarih, saat, hizmet, ucret, maliyet, durum="aktif"):
        super().__init__(randevu_id, musteri_adi, tarih, saat, hizmet, ucret, maliyet, durum)
        self.tip = "Standart"  



class VipRandevu(Randevu):
    def __init__(self, randevu_id, musteri_adi, tarih, saat, hizmet, ucret, maliyet, durum="aktif"):
        super().__init__(randevu_id, musteri_adi, tarih, saat, hizmet, ucret, maliyet, durum)
        self.tip = "VIP"
        self.ucret = self.ucret + VIP_UCRET_FARKI        
        self.maliyet = self.maliyet + VIP_MALIYET_FARKI  

    
    def to_dict(self):
        veri = super().to_dict()  
        veri["tip"] = "VIP"       
        return veri               



def randevu_olustur_sozlukten(veri):
    tip = veri.get("tip", "Standart")  

    if tip == "VIP":
        
        ucret = veri["ucret"] - VIP_UCRET_FARKI
        maliyet = veri["maliyet"] - VIP_MALIYET_FARKI
        return VipRandevu(
            veri["randevu_id"], veri["musteri_adi"], veri["tarih"],
            veri["saat"], veri["hizmet"], ucret, maliyet, veri["durum"],
        )

    return StandartRandevu(
        veri["randevu_id"], veri["musteri_adi"], veri["tarih"],
        veri["saat"], veri["hizmet"], veri["ucret"], veri["maliyet"], veri["durum"],
    )