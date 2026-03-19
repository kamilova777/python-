# ismlar=[]
# n=1
# while True:
#     savol=f"{n}-do'stingizni ismini kiriting: "
#     ism=input(savol)
#     ismlar.append(ism)
#     javob=input("Yana ism kiritasizmi? (ha / yo'q)")
#     if javob=="ha":
#         n+=1
#         continue
#     else:
#         break

# print("Sizning do'stlaringiz ro'yxati:")
# for ism in ismlar:
#     print(ism)


# dostlar={}
# ishora = True
# while ishora:
#     ism=input("Do'stingizni ismini kiriting: ")
#     yosh=input(f"{ism}ning yoshi nechada?")
#     dostlar[ism]=int(yosh)
#     javob=input("Yana qoshishni xoxlaysizmi?(ha/yo'q)")
#     if javob=="yo'q":
#         ishora=False


# for ism,yosh in dostlar.items():
#     print(f"{ism.title()}ning yoshi {yosh}da")


# cars=["Matiz","BWM","Gentra","Nexia","Gelik","Tayota"]
# while "Nexia" in cars:
#     cars.remove("Nexia")
# print(cars)

# talabalar=["mahliyo","javohir","diyora","amirxon","ziyoda","maftuna"]
# baholangan_talabalar={}
# while talabalar:
#     talaba = talabalar.pop()
#     baho=input(f"{talaba.title()}ning bahosini kiriting: ")
#     print(f"{talaba.title()} baholandi!")
#     baholangan_talabalar[talaba]=baho


# for talaba,baho in baholangan_talabalar.items():
#     print(f"{talaba.title()}ning bahosi: {baho}")


# Amaliyot
# 1-masala
mahsulotlar=[]
n=1
while True:
    savol=f"{n}-mahsulot kiriting:  "
    mahsulot=input(savol)
    mahsulotlar.append(mahsulot)
    javob=input("Yana mahsulot kiritasizmi? (ha / yo'q)")
    if javob=="ha":
        n+=1
        continue
    elif javob == "yo'q":
        break

print("Sizning mahsulotlaringiz ro'yxati:")
for mahsulot in mahsulotlar:
    print(mahsulot)

# 2-masala
mahsulotlar_nomi=[]
while True:
   mahsulot=input("Mahsulot nomini kiriting: ")
   mahsulotlar_nomi.append(mahsulot)
   javob=input("Yana mahsulot kiritasizmi? (ha / yo'q)")
   if javob=="yo'q":
       break

mahsulotlar={}
for mahsulot in mahsulotlar_nomi:
    narh=input(f"{mahsulot}ning narhini kiriting: ")
    mahsulotlar[mahsulot]=int(narh)

for mahsulot,narh in mahsulotlar.items():
    print(f"{mahsulot}ning narhi {narh} so'm")


# 3-masala
mahsulot_nomi=input("Qaysi mahsulotning narhini bilmoqchisiz? ")
if mahsulot_nomi in mahsulotlar:
    print(f"{mahsulot_nomi}ning narhi {mahsulotlar[mahsulot_nomi]} so'm")