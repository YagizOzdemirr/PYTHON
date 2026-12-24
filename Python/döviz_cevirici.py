print("Döviz Çevirici")
print("1-) TL - Dolar")
print("2-) TL - Euro")
print("3-) TL - Sterlin")
print("4-) TL - Ruble")
x=0
x=float
secim=int(input("Seçiminiz Nedir?"))
tl=int(input("Kaç Türkliranız var"))
if secim == 1:
    x=tl/43.20
    print(tl,"Türklirası",x,"Dolardır")
elif secim == 2:
     x=tl/48.30
     print(tl,"Türklirası",x,"Eurodur")

elif secim == 3:
     x=tl/49.75
     print(tl,"Türklirası",x,"Sterlindir")
elif secim == 4:

     x=tl/0,48
     print(tl,"Türklirası",x,"Rubledir")

else: print("Lütfen seçili sayılardan birini giriniz")