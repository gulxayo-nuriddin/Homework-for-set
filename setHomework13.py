baholar = {"Ali": 85, "Vali": 92, "Zara": 90, "Kamol": 90}
maks=list(baholar.keys())[0]
for i in baholar.keys():
    if baholar[maks]<baholar[i]:
        maks=i
print(maks)