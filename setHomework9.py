N= int(input("N kiriting: "))
ismlar={}
for i in range(N):
    ism=input(f"{i+1}-ism: ")
    if ism in ismlar:
        ismlar[ism]+=1
    else:
        ismlar[ism]=1
print(ismlar)

