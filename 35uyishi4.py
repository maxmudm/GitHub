import json

with open("students.json") as f:
    talabalar = json.load(f)
f.close()

eng_yuqori = talabalar[0]
eng_past = talabalar[0]
jami_baho = 0

for talaba in talabalar:
    if talaba["grade"] > eng_yuqori["grade"]:
        eng_yuqori = talaba
    if talaba["grade"] < eng_past["grade"]:
        eng_past = talaba
    jami_baho = jami_baho + talaba["grade"]

ortacha = round(jami_baho / len(talabalar), 1)


print("Eng yuqori baho:", eng_yuqori["name"], eng_yuqori["grade"])
print("Eng past baho:", eng_past["name"], eng_past["grade"])
print("O'rtacha baho:", ortacha)