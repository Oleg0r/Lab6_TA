def suma(spisok):
    if len(spisok) == 0:
        return 0
    else:
        pershiy_element = spisok[0]
        zalishok_spiska = spisok[1:]
        suma_zalishku = suma(zalishok_spiska)
        rezultat = pershiy_element + suma_zalishku
        return rezultat



miy_spisok = [1, 2, 3, 4, 5]
print("spisok:", miy_spisok)
print("suma element:", suma(miy_spisok))

# Ще один приклад
spisok2 = [10, 20, 30]
print("\nspisok:", spisok2)
print("suma element:", suma(spisok2))

# Порожній список
porozhniy = []
print("\nporozhniy spisok:", porozhniy)
print("suma element:", suma(porozhniy))