s1=int(input("bir sayı giriniz"))
s2=int(input("bir sayı daha giriniz"))
s3=int(input("sonuncu sayıyı giriniz"))

if s1<s2 and s1<s3:
    ek=s1
    print("en küçük sayı",s1)
elif s2<s1 and s2<s3:
    ek=s2
    print("en küçük sayı",s2)
elif s3<s1 and s3<s2:
    ek=s3
    print("en küçük sayı",s3)
    
    
    
if s1>s2 and s1<s3:
    print("ortanca sayı",s1)
    o=s1
elif s2>s1 and s2<s3:
    o=s2
    print("ortanca sayı",s2)
elif s3>s1 and s3<s2:
    o=s3
    print("ortanca sayı",s3)
    
    
if s1>s2 and s1>s3:
    eb=s1
    print("en büyük sayı",s1)
elif s2>s1 and s2>s3:
    eb=s2
    print("en büyük sayı",s2)
elif s3>s1 and s3>s2:
    eb=s3
    print("en büyük sayı",s3)


print(ek,"<",o,"<",eb)