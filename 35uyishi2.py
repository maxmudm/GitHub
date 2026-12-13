def find_top_seller(products, sales):
    eng_kop_tushum = 0
    eng_kop_mahsulot = ""

    for mahsulot in products:
        tushum = products[mahsulot] * sales[mahsulot]
        if tushum > eng_kop_tushum:
            eng_kop_tushum = tushum
            eng_kop_mahsulot = mahsulot

    return eng_kop_mahsulot


products = {"olma": 5000, "banan": 8000, "uzum": 7000}
sales = {"olma": 10, "banan": 6, "uzum": 8}

print(find_top_seller(products, sales))