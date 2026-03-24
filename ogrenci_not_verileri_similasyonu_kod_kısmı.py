import random
ogrenciler={
    "ogrenci1":{
    "matematik":random.randint(0,100),
    "fizik":random.randint(0,100),
    "kimya":random.randint(0,100),
    "biyoloji":random.randint(0,100),
    "türkçe":random.randint(0,100),
    },
"ogrenci2":{
    "matematik":random.randint(0,100),
    "fizik":random.randint(0,100),
    "kimya":random.randint(0,100),
    "biyoloji":random.randint(0,100),
    "türkçe":random.randint(0,100),
    },
"ogrenci3":{
    "matematik":random.randint(0,100),
    "fizik":random.randint(0,100),
    "kimya":random.randint(0,100),
    "biyoloji":random.randint(0,100),
    "türkçe":random.randint(0,100),
    },
"ogrenci4":{
    "matematik":random.randint(0,100),
    "fizik":random.randint(0,100),
    "kimya":random.randint(0,100),
    "biyoloji":random.randint(0,100),
    "türkçe":random.randint(0,100),
    },
"ogrenci5":{
    "matematik":random.randint(0,100),
    "fizik":random.randint(0,100),
    "kimya":random.randint(0,100),
    "biyoloji":random.randint(0,100),
    "türkçe":random.randint(0,100),
    },
"ogrenci6":{
    "matematik":random.randint(0,100),
    "fizik":random.randint(0,100),
    "kimya":random.randint(0,100),
    "biyoloji":random.randint(0,100),
    "türkçe":random.randint(0,100),
    },
"ogrenci7":{
    "matematik":random.randint(0,100),
    "fizik":random.randint(0,100),
    "kimya":random.randint(0,100),
    "biyoloji":random.randint(0,100),
    "türkçe":random.randint(0,100),
    },
"ogrenci8":{
    "matematik":random.randint(0,100),
    "fizik":random.randint(0,100),
    "kimya":random.randint(0,100),
    "biyoloji":random.randint(0,100),
    "türkçe":random.randint(0,100),
    },
"ogrenci9":{
    "matematik":random.randint(0,100),
    "fizik":random.randint(0,100),
    "kimya":random.randint(0,100),
    "biyoloji":random.randint(0,100),
    "türkçe":random.randint(0,100),
    },
"ogrenci10":{
    "matematik":random.randint(0,100),
    "fizik":random.randint(0,100),
    "kimya":random.randint(0,100),
    "biyoloji":random.randint(0,100),
    "türkçe":random.randint(0,100),
    },
"ogrenci11":{
    "matematik":random.randint(0,100),
    "fizik":random.randint(0,100),
    "kimya":random.randint(0,100),
    "biyoloji":random.randint(0,100),
    "türkçe":random.randint(0,100),
    },
"ogrenci12":{
    "matematik":random.randint(0,100),
    "fizik":random.randint(0,100),
    "kimya":random.randint(0,100),
    "biyoloji":random.randint(0,100),
    "türkçe":random.randint(0,100),
    },
"ogrenci13":{
    "matematik":random.randint(0,100),
    "fizik":random.randint(0,100),
    "kimya":random.randint(0,100),
    "biyoloji":random.randint(0,100),
    "türkçe":random.randint(0,100),
    },
"ogrenci14":{
    "matematik":random.randint(0,100),
    "fizik":random.randint(0,100),
    "kimya":random.randint(0,100),
    "biyoloji":random.randint(0,100),
    "türkçe":random.randint(0,100),
    },
"ogrenci15":{
    "matematik":random.randint(0,100),
    "fizik":random.randint(0,100),
    "kimya":random.randint(0,100),
    "biyoloji":random.randint(0,100),
    "türkçe":random.randint(0,100),
    },
"ogrenci16":{
    "matematik":random.randint(0,100),
    "fizik":random.randint(0,100),
    "kimya":random.randint(0,100),
    "biyoloji":random.randint(0,100),
    "türkçe":random.randint(0,100),
    },
"ogrenci17":{
    "matematik":random.randint(0,100),
    "fizik":random.randint(0,100),
    "kimya":random.randint(0,100),
    "biyoloji":random.randint(0,100),
    "türkçe":random.randint(0,100),
    },
"ogrenci19":{
    "matematik":random.randint(0,100),
    "fizik":random.randint(0,100),
    "kimya":random.randint(0,100),
    "biyoloji":random.randint(0,100),
    "türkçe":random.randint(0,100),
    },
"ogrenci20":{
    "matematik":random.randint(0,100),
    "fizik":random.randint(0,100),
    "kimya":random.randint(0,100),
    "biyoloji":random.randint(0,100),
    "türkçe":random.randint(0,100),
    },
}
def sınıfın_genel_ortalaması():######
    toplam_not=0
    toplam_ders_sayısı=0
    for dersler in ogrenciler.values():
         for notlar in dersler.values():
             toplam_not+=notlar
             toplam_ders_sayısı+=1
    genel_ortalama=toplam_not/toplam_ders_sayısı
    return genel_ortalama
def ortalaması_70_üstü_olan_ogrenciler():#######
    ortalaması_70_ve_fazla_olan_ogrenciler=[]
    for isim, dersler in ogrenciler.items():
        toplam_not=0
        ders_sayısı=len(dersler)
        for notlar in dersler.values():
            toplam_not+=notlar
        not_ortlaması=toplam_not/ders_sayısı
        if not_ortlaması>=70:
            ortalaması_70_ve_fazla_olan_ogrenciler.append(isim)
    return ortalaması_70_ve_fazla_olan_ogrenciler
def alınan_en_yüksek_not_ve_kimin_aldığı_ve_hagi_dersten_aldığı():
    en_yüksek_not=-1
    en_yüksek_notu_alan_kişi=[]
    en_yüksek_not_alınan_dersin_adı=[]
    for isim, dersler in ogrenciler.items():
        for ders_adı, notlar in dersler.items():
            if notlar>en_yüksek_not:
                en_yüksek_not=notlar
    for isim, dersler in ogrenciler.items():
        for ders_adı, notlar in dersler.items():
            if en_yüksek_not==notlar:
                en_yüksek_notu_alan_kişi.append(isim)
                en_yüksek_not_alınan_dersin_adı.append(ders_adı)
    return en_yüksek_not, en_yüksek_notu_alan_kişi, en_yüksek_not_alınan_dersin_adı
def sorulan_dersteki_alınan_en_yüksek_not_ve_kimin_aldıgı():
    sorulan_ders=input("dersin adı=").lower()
    if sorulan_ders=="türkçe":
        en_yüksek_not=-1
        en_yüksek_notu_alan_kişi=[]
        for ogrenci,dersler in ogrenciler.items():
            for ders,notlar in dersler.items():
               if ders=="türkçe":
                   if notlar>en_yüksek_not:
                    en_yüksek_not=notlar
        for ogrenci,dersler in ogrenciler.items():
            for ders,notlar in dersler.items():
                if ders=="türkçe":
                    if notlar==en_yüksek_not:
                        en_yüksek_notu_alan_kişi.append(ogrenci)
        return en_yüksek_notu_alan_kişi, en_yüksek_not
    elif sorulan_ders=="biyoloji":
        en_yüksek_not=-1
        en_yüksek_notu_alan_kişi=[]
        for ogrenci,dersler in ogrenciler.items():
            for ders,notlar in dersler.items():
               if ders=="biyoloji":
                   if notlar>en_yüksek_not:
                    en_yüksek_not=notlar
        for ogrenci,dersler in ogrenciler.items():
            for ders,notlar in dersler.items():
                if ders=="biyoloji":
                    if notlar==en_yüksek_not:
                        en_yüksek_notu_alan_kişi.append(ogrenci)
        return en_yüksek_notu_alan_kişi, en_yüksek_not
    elif sorulan_ders=="kimya":
        en_yüksek_not=-1
        en_yüksek_notu_alan_kişi=[]
        for ogrenci,dersler in ogrenciler.items():
            for ders,notlar in dersler.items():
               if ders=="kimya":
                   if notlar>en_yüksek_not:
                    en_yüksek_not=notlar
        for ogrenci,dersler in ogrenciler.items():
            for ders,notlar in dersler.items():
                if ders=="kimya":
                    if notlar==en_yüksek_not:
                        en_yüksek_notu_alan_kişi.append(ogrenci)
        return en_yüksek_notu_alan_kişi, en_yüksek_not
    elif sorulan_ders=="fizik":
        en_yüksek_not=-1
        en_yüksek_notu_alan_kişi=[]
        for ogrenci,dersler in ogrenciler.items():
            for ders,notlar in dersler.items():
               if ders=="fizik":
                   if notlar>en_yüksek_not:
                    en_yüksek_not=notlar
        for ogrenci,dersler in ogrenciler.items():
            for ders,notlar in dersler.items():
                if ders=="fizik":
                    if notlar==en_yüksek_not:
                        en_yüksek_notu_alan_kişi.append(ogrenci)
        return en_yüksek_notu_alan_kişi, en_yüksek_not
    elif sorulan_ders=="matematik" or sorulan_ders=="mat":
        en_yüksek_not=-1
        en_yüksek_notu_alan_kişi=[]
        for ogrenci,dersler in ogrenciler.items():
            for ders,notlar in dersler.items():
               if ders=="matematik":
                   if notlar>en_yüksek_not:
                    en_yüksek_not=notlar
        for ogrenci,dersler in ogrenciler.items():
            for ders,notlar in dersler.items():
                if ders=="matematik":
                    if notlar==en_yüksek_not:
                        en_yüksek_notu_alan_kişi.append(ogrenci)
        return en_yüksek_notu_alan_kişi, en_yüksek_not
    else:
        print("\n\n  Böyle bir ders bulunamadı.\n\n    lütfen tekrar deneyiniz...")
    return
def sorulan_dersin_ortlaması():#######
    sorulan_ders=input("dersin adı=")
    toplam_not=0
    ogrenci_sayısı=len(ogrenciler)
    if sorulan_ders not in ogrenciler["ogrenci1"].keys():
        print("\n\n  Böyle bir ders bulunamadı.\n\n    lütfen tekrar deneyiniz...")
        return
    for dersler in ogrenciler.values():
        toplam_not+=dersler[sorulan_ders]
    sorulan_dersin_ortlaması=toplam_not/ogrenci_sayısı
    return sorulan_dersin_ortlaması
def istenilen_dersler_arasındaki_en_yüksek_ve_en_küçük_notun_farkı():
    max_sonuc=sorulan_dersteki_alınan_en_yüksek_not_ve_kimin_aldıgı()
    en_yüksek=max_sonuc[1]
    min_sonuc=sorulan_derste_en_düşük_not_ve_kimin_aldığı_ve_hagi_dersten_aldığı()
    en_düşük=min_sonuc[2]
    fark=en_yüksek-en_düşük
    print(f"\n\n  ={fark}")
    return fark
def tüm_dersler_arasındaki__en_yüksek_ve_en_küçük_notun_farkı():
    max_sonuc=alınan_en_yüksek_not_ve_kimin_aldığı_ve_hagi_dersten_aldığı()
    en_yüksek=max_sonuc[0]
    min_sonuc=alınan_en_düşük_not_ve_kimin_aldığı_ve_hagi_dersten_aldığı()
    en_düşük=min_sonuc[1]
    fark=en_yüksek-en_düşük
    print(f"\n\n  ={fark}")
    return fark
def alınan_en_düşük_not_ve_kimin_aldığı_ve_hagi_dersten_aldığı():
    en_düşük_not=101
    en_düşük_notu_alan_kişi=[]
    en_düşük_notun_alındığı_ders=[]
    for dersler in ogrenciler.values():
        for notlar in dersler.values():
            if notlar<en_düşük_not:
                en_düşük_not=notlar
    for isim, dersler in ogrenciler.items():
        for ders, notlar in dersler.items():
            if notlar==en_düşük_not:
                en_düşük_notu_alan_kişi.append(isim)
                en_düşük_notun_alındığı_ders.append(ders)
    return en_düşük_notun_alındığı_ders, en_düşük_not, en_düşük_notu_alan_kişi
def sorulan_derste_en_düşük_not_ve_kimin_aldığı_ve_hagi_dersten_aldığı():
    en_düşük_not=101
    en_düşük_notu_alan_kişi=[]
    en_düşük_notun_alındığı_ders=[]
    sorulan_ders=input("  dersin adı=").lower()
    for dersler in ogrenciler.values():
        for ders, notlar in dersler.items():
            if ders==sorulan_ders:
                if notlar<en_düşük_not:
                    en_düşük_not=notlar
    for ogrenci, dersler in ogrenciler.items():
        for ders, notlar in dersler.items():
            if ders==sorulan_ders and en_düşük_not==notlar:    
                en_düşük_notu_alan_kişi.append(ogrenci)
                en_düşük_notun_alındığı_ders.append(ders)
    return en_düşük_notu_alan_kişi, en_düşük_notun_alındığı_ders, en_düşük_not
    



