x=0
y=0
print("Yakıt Hesaplama Programı")
print("1-benzin")
print("2-elektrik")
print("3-dizel")
print("4-lpg")

gir = int(input("hangisi"))
yol = int(input("kaç km yol"))

if gir==1:
    x=(8,2/100)*yol
    y=x*44,50
    print("göre arac",yol,"kmde",y,"tl yakar")

elif gir==2:
    x=(25/100)*yol
    y=x*1,80
    print("göre arac",yol,"kmde",y,"tl yakar")
elif gir==3:
    x=(6,8/100)*yol
    y=x*45,70
    print("göre arac",yol,"kmde",y,"tl yakar")
elif gir==4:
    x=(7,2/100)*yol
    y=x*28,75
    print("göre arac",yol,"kmde",y,"tl yakar")