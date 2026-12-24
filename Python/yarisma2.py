print("-------------Yarışmamıza Hoşgeldiniz-------------")
print("Her soruyu doğru bilmek için 3 hakkınız var")
print("Lütfen cevaplarınızı -BÜYÜK HARFLE- yazınız")
print("")
print("--Yarışmamız Başlıyorr--")
print("")
hak=2
i=0
sorular =["Soru 1: 2024'de süperlig'de şampiyon olan takımımız hangisidir",
         "Soru 2: Türkiye'de ilk yazılı anayasaya ne ad verilir?",
         "Soru 3:Türkiye'nin ilk kadın milletvekili kimdir?",
         "Soru 4:Türkiye'nin en yüksek dağı hangisidir?",
         "Soru 5:Seydi ali reis mtal kaç yılında kurulmuştur",
         "Soru 6:Plüton, hangi yılda gezegen statüsünden çıkarılmıştır?",
         "Soru 7:Osmanlı Devleti'nde Lale Devri hangi padişah zamanında yaşanmıştır?",
         "Soru 8:Dünyanın en uzun nehri hangisidir?",
         "Soru 9:Türkiye'nin ilk kadın başbakanı kimdir?",
         "Soru 10:Türkiye'nin en büyük adası hangisidir?"]
        
        
cevaplar=["GALATASARAY",
         "KANUNİ ESASİ",
         "SAFİYE ALİ",
         "AĞRI DAĞI",
         "1950",
         "2006",
         "3.AHMET",
         "NİL NEHRİ",
         "TANSU ÇİLLER",
         "GÖKÇE ADA"]


print(sorular[0])
cvp=(input("Cevabınızı Giriniz:"))
if cvp == cevaplar[0]:
    print()
    print("Cevabınız Doğru")
    print()
else: 
    for i in range(3):
        i=hak-1

