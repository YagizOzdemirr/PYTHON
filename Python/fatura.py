
print("Fatura Hesaplama Progarmı")
print("")
print("1- Elektrik Faturası")
print("2- Doğalgaz Faturası")
print("3- Su Faturası")

gaz=2.25
su=0.75
elektrik=1.20

seçim=int(input("Seçiminiz Nedir?"))

if seçim == 1:
    print("Elektrik Faturanızı Hesaplamak için ilk ve son endexlerini giriniz...")
    son_endex=int(input("son endex değerini giriniz:"))
    ilk_endex=int(input("İlk endex değerini giriniz:"))
    x=(son_endex-ilk_endex)*elektrik
    y=(x*10)/100
    z=x+y
    print("Elektrik Faturanız:",z,"Liradır")

elif seçim == 2:
    print("Doğalgaz Faturanızı Hesaplamak için ilk ve son endexlerini giriniz...")
    son_endex=int(input("son endex değerini giriniz:"))
    ilk_endex=int(input("İlk endex değerini giriniz:"))
    x=(son_endex-ilk_endex)*gaz
    y=(x*10)/100
    z=x+y
    print("Doğalgaz Faturanız:",z,"Liradır")

elif seçim == 3:
    print("Su Faturanızı Hesaplamak için ilk ve son endexlerini giriniz...")
    son_endex=int(input("son endex değerini giriniz:"))
    ilk_endex=int(input("İlk endex değerini giriniz:"))
    x=(son_endex-ilk_endex)*su
    y=(x*10)/100
    z=x+y
    print("Doğalgaz Faturanız:",z,"Liradır")

else: print("Lütfen seçili sayılardan birini giriniz")