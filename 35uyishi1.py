def sanash(matn):
    unli_harflar = "aeiou"
    
    unli = 0
    undosh = 0

    for harf in matn.lower():
        if harf.isalpha():
            if harf in unli_harflar:
                unli += 1
            else:
                undosh += 1

    return {
        "unli": unli,
        "undosh": undosh
    }


matn = input("Matn kiriting: ")
natija = sanash(matn)

print(natija)
