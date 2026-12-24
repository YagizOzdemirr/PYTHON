donanim=["Yazıcı","Klavye","işlemci","sabit disk"]
yazilim=["word","excel"]

donanim.append("Bellek")        #donımın sonuna bellek öğesini ekler

donanim.extend(yazilim)         #donanım ve yazılım ytistesini birleştirir

donanim.insert(2,"tarayıcı")    #donanım listesinin 2.index numarasına tarayıcı öğesini ekler

donanim.remove("Klavye")        #donanım listesinden klavyte öğesini siler

donanim.pop(3)                  #donanım listesinin 3. index numaralı elemanını siler

donanim.clear()                 #donanım listesinin içindekileri siler

donanim.index("sabit disk")     #donanım listesindeki sabitdisk elemanının index numarasını bulur

say=donanim.count("Klavye")     #donanım listesinde klavye elemanındak kaç adet olduğunu bulur

donanim.sort()                  #donanım listesindeki elemanları sıralar



























