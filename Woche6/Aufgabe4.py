## A
def potenz(a, b):
    if b == 0: #Basisfall
        return 1
    return a * potenz(a, b - 1) #Rekursion


print(potenz(2, 10))
print(potenz(2, 500))

# print(potenz(2, 1000)) # RecursionError


## B
aufrufe = 0


def potenz_schnell(a, b):
    global aufrufe
    aufrufe += 1
    if b == 0: #Basisfall
        return 1
    if b % 2 == 0: # gerade
        halb = potenz_schnell(a, b // 2)  #Rekursion
        return halb * halb
    return a * potenz_schnell(a, b - 1)  # ungerade  Rekursion


print(potenz_schnell(2, 1000) == 2 ** 1000)
print("Aufrufe für b = 1000:", aufrufe)


## C
def quersumme(zahl):
    if zahl < 10: #Basisfall
        return zahl
    return zahl % 10 + quersumme(zahl // 10) #Rekursion


print(quersumme(12345))
