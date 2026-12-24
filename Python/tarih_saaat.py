import datetime
print("Bilgisayardan Tarih-Saat Çekme Programı")
print("")
print("1- Gün")
print("2- Ay")
print("3- Yıl")
print("4- Dakika")
print("5- Saniye")
print("6- Hafta")
print("7- Tarihin Tamamı")
print("8- Saatin Tamamı")

gir=int(input("Lütfen Öğrenmek İstediğiniz Formatı Seçiniz"))

if gir == 1:
    x = datetime.datetime.now()
    print(x.strftime("%A")) 
elif gir == 2:
    x = datetime.datetime.now()
    print(x.strftime("%B")) 
elif gir == 3:
    x = datetime.datetime.now()
    print(x.strftime("%Y")) 
elif gir == 4:
    x = datetime.datetime.now()
    print(x.strftime("%M")) 
elif gir == 5:
    x = datetime.datetime.now()
    print(x.strftime("%S")) 
elif gir == 6:
    x = datetime.datetime.now()
    print(x.strftime("%w")) 
elif gir == 7:
    x = datetime.datetime.now()
    print(x.strftime("%x")) 
elif gir == 8:
    x = datetime.datetime.now()
    print(x.strftime("%X")) 
