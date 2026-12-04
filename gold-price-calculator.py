# Day 59: Gold Price Calculator - 2026-12-04
# Shonar dam vori, gram, tola ar ana hishebe ber korar choto tool.
# Bangladesh e shona vori hishebe kena-becha hoy, tai dokaner bill
# check korte ba budget milate ei calculator ta kaje lage.
# Kono baire library lage na - shudhu plain Python.

# 1 vori = 11.664 gram = 1 tola = 16 ana
GRAMS_PER_VORI = 11.664
ANA_PER_VORI = 16


def vori_to_gram(vori):
    """Vori ke gram e bodle dey."""
    return vori * GRAMS_PER_VORI


def gram_to_vori(gram):
    """Gram ke vori te bodle dey."""
    return gram / GRAMS_PER_VORI


def vori_to_ana(vori):
    """Vori ke ana te bodle dey."""
    return vori * ANA_PER_VORI


def ana_to_vori(ana):
    """Ana ke vori te bodle dey."""
    return ana / ANA_PER_VORI


def gold_price(weight_vori, price_per_vori, making_charge_percent=0, vat_percent=0):
    """Ojoner dam ber kore.

    weight_vori: shonar ojon (vori te)
    price_per_vori: proti vori shonar dam (taka te)
    making_charge_percent: goyna bananor mojuri (shotkora)
    vat_percent: VAT (shotkora)
    Returns: mot dam (taka te)
    """
    base_price = weight_vori * price_per_vori
    making_charge = base_price * making_charge_percent / 100
    vat = (base_price + making_charge) * vat_percent / 100
    return base_price + making_charge + vat


def price_breakdown(weight_vori, price_per_vori, making_charge_percent=0, vat_percent=0):
    """Dam er hisab ta venge dekhay: ashol dam, mojuri, VAT, mot."""
    base_price = weight_vori * price_per_vori
    making_charge = base_price * making_charge_percent / 100
    vat = (base_price + making_charge) * vat_percent / 100
    total = base_price + making_charge + vat
    return {
        "weight_vori": round(weight_vori, 3),
        "weight_gram": round(vori_to_gram(weight_vori), 2),
        "gold_price": round(base_price, 2),
        "making_charge": round(making_charge, 2),
        "vat": round(vat, 2),
        "total": round(total, 2),
    }


if __name__ == "__main__":
    # Example 1: 2 vori shona, proti vori 150,000 taka hole koto?
    print("1) 2 vori shona @ 150,000 taka/vori:")
    print(price_breakdown(2, 150000))

    # Example 2: 5 gram shona koto vori? Dam koto (proti vori 150,000 taka)?
    weight = gram_to_vori(5)
    print("\n2) 5 gram =", round(weight, 3), "vori")
    print(price_breakdown(weight, 150000))

    # Example 3: 1 vori 8 ana goyna, proti vori 150,000 taka,
    # mojuri 10% ar VAT 5% shoho mot koto porbe?
    weight = 1 + ana_to_vori(8)
    print("\n3) 1 vori 8 ana goyna, mojuri 10%, VAT 5%:")
    print(price_breakdown(weight, 150000, making_charge_percent=10, vat_percent=5))
