n= int(input("N ni kiriting"))
sozlar=[]
for i in range(n):
    soz=input(f"{i+1}-element: ")
    sozlar.append(soz)
count=0
for i in set(sozlar):
    sozlar.count(i)>1
    count+=1
print(count)