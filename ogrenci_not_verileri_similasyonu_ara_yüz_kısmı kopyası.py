import ogrenci_not_verileri_similasyonu_kod_kısmı as kod
while True:
    print("\n\n      ÖĞRENCİ VERİLERİ SİSTEMİ      \n\n")
    print("  1-Not ortalaması bilgileri\n  2-Not bilgileri\n  3-Çıkış")
    secilen_islenm0=input("\n  =\n\n")
    if secilen_islenm0=="1":
        print("  1-Sınıfın genel not ortalaması\n  2-Ortalaması 70 üstü olan öğrenciler\n  3-Sorulan dersin ortalaması\n")
        secilen_islem1=input("  =\n\n")
        if secilen_islem1=="1":
            ortalama=kod.sınıfın_genel_ortalaması()
            print(f"  ={ortalama}")
        elif secilen_islem1=="2":
            ortalması_70_üstü_olanlar=kod.ortalaması_70_üstü_olan_ogrenciler()
            print(f"  ={ortalması_70_üstü_olanlar}")
        elif secilen_islem1=="3":
            sorulan_dersin_ortlaması=kod.sorulan_dersin_ortlaması()
            print(f"  ={sorulan_dersin_ortlaması}")
        else:
            print("  Yanlış değer girdiniz,lütfen tekrar deneyiniz...")
            ##################################################################
            ##################################################################
            ##################################################################
    elif secilen_islenm0=="2":
        print("  1-En yüksek not bilgileri\n  2-En düşük not bilgileri  \n  3-Not farkı\n")
        secilen_islem3=input("  =\n\n")
        if secilen_islem3=="1":
            print("  1-Tüm dersler arasında\n  2-Sorulan ders özelinde\n")
            secilen_islem4=input("  =\n")
            if secilen_islem4=="1":
                print("  1-Notun değeri\n  2-Kimin aldığı\n  3-Hangi dersten aldığı")
                secilen_islem5=input("  =")
                if secilen_islem5=="1":
                    notu=kod.alınan_en_yüksek_not_ve_kimin_aldığı_ve_hagi_dersten_aldığı()
                    print(f"  ={notu[0]}")
                elif secilen_islem5=="2":
                    notu=kod.alınan_en_yüksek_not_ve_kimin_aldığı_ve_hagi_dersten_aldığı()
                    print(f"  ={notu[1]}")
                elif secilen_islem5=="3":
                    notu=kod.alınan_en_yüksek_not_ve_kimin_aldığı_ve_hagi_dersten_aldığı()
                    print(f"  ={notu[2]}")
                else:
                    print("  Yanlış değer girdiniz,lütfen tekrar deneyiniz...")
            elif secilen_islem4=="2":
                print("  1-Notun değeri\n  2-Kimin aldığı")
                secilen_islem6=input("  =")
                if secilen_islem6=="1":
                    notuu=kod.sorulan_dersteki_alınan_en_yüksek_not_ve_kimin_aldıgı()
                    print(f"  ={notuu[1]}")
                elif secilen_islem6=="2":
                    notuu=kod.sorulan_dersteki_alınan_en_yüksek_not_ve_kimin_aldıgı()
                    print(f"  ={notuu[0]}")
                else:
                    print("  Yanlış değer girdiniz,lütfen tekrar deneyiniz...")
            else:
                print("  Yanlış değer girdiniz,lütfen tekrar deneyiniz...")
                ##################################################################
            ##################################################################
            ##################################################################
        elif secilen_islem3=="2":
            print("  1-Tüm dersler arasında\n  2-Sorulan ders özelinde\n")
            secilen_islem4=input("  =\n")
            if secilen_islem4=="1":
                print("  1-Notun değeri\n  2-Kimin aldığı\n  3-Hangi dersten aldığı")
                secilen_islem7=input("  =")
                if secilen_islem7=="1":
                    notu_değeri=kod.alınan_en_düşük_not_ve_kimin_aldığı_ve_hagi_dersten_aldığı()
                    print(f"  ={notu_değeri[1]}")
                elif secilen_islem7=="2":
                    notu_değeri=kod.alınan_en_düşük_not_ve_kimin_aldığı_ve_hagi_dersten_aldığı()
                    print(f"  ={notu_değeri[2]}")
                elif secilen_islem7=="3":
                    notu_değeri=kod.alınan_en_düşük_not_ve_kimin_aldığı_ve_hagi_dersten_aldığı()
                    print(f"  ={notu_değeri[0]}")
                else:
                    print("  Yanlış değer girdiniz,lütfen tekrar deneyiniz...")
            elif secilen_islem4=="2":
                print("  1-Notun değeri\n  2-Kimin aldığı")
                secilen_islem8=input("  =\n")
                if secilen_islem8=="1":
                    notu_değeri=kod.sorulan_derste_en_düşük_not_ve_kimin_aldığı_ve_hagi_dersten_aldığı()
                    print(f"  ={notu_değeri[2]}")
                elif secilen_islem8=="2":
                    notu_değeri=kod.sorulan_derste_en_düşük_not_ve_kimin_aldığı_ve_hagi_dersten_aldığı()
                    print(f"  ={notu_değeri[0]}")
                else:
                    print("  Yanlış değer girdiniz,lütfen tekrar deneyiniz...")
            else:
                print("  Yanlış değer girdiniz,lütfen tekrar deneyiniz...")
                ##################################################################
            ##################################################################
            ##################################################################
        elif secilen_islem3=="3":
            print("  1-Tüm dersler arasında\n  2-Sorulan ders özelinde\n")
            secilen_islem4=input("  =\n")
            if secilen_islem4=="1":
                fark=kod.tüm_dersler_arasındaki__en_yüksek_ve_en_küçük_notun_farkı()
                print(f"  ={fark}")
            elif secilen_islem4=="2":
                fark=kod.istenilen_dersler_arasındaki_en_yüksek_ve_en_küçük_notun_farkı()
                print(f"  ={fark}")
            else:
                print("  Yanlış değer girdiniz,lütfen tekrar deneyiniz...")
                ##################################################################
            ##################################################################
            ##################################################################
        else:
            print("  Yanlış değer girdiniz,lütfen tekrar deneyiniz...")
    elif secilen_islenm0=="3":
        print("  Çıkış yapılıyor...")
        break
    else:
        print("  Yanlış değer girdiniz,lütfen tekrar deneyiniz...")


