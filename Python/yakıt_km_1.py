
print("Yakıt Hesaplama Progarmı")
print("")
print("1- Benzin")
print("2- Elektirik")
print("3- Dizel")
print("4- Lpg")

seçim=int(input("Seçiminiz Nedir?"))

yol=int(input("Kaç km yol gideceksiniz?"))

benzin=44.50
elektrik=1.80
dizel=45.70
lpg=28.75

if seçim == 1:
    km=(8.2/100)*benzin
    x=km*yol
    print("Ortalama yakıt değerine göre aracınız",yol,"Km'de",x,"Lira yakıt harcar")
elif seçim == 2:
    km=(25/100)*elektrik
    x=km*yol
    print("Ortalama yakıt değerine göre aracınız",yol,"Km'de",x,"Lira elektrik harcar")
elif seçim == 3:
    km=(6.8/100)*dizel
    x=km*yol
    print("Ortalama yakıt değerine göre aracınız",yol,"Km'de",x,"Lira yakıt harcar")
elif seçim == 4:
    km=(7.2/100)*lpg
    x=km*yol
    print("Ortalama yakıt değerine göre aracınız",yol,"Km'de",x,"Lira yakıt harcar")

else: print("Lütfen seçili sayılardan birini giriniz")
























