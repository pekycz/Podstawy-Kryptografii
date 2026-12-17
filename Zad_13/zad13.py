from math import lcm
from math import gcd
from random import randint

p = 5
q = 7

def generacja_kluczy(p,q):
    n = p*q
    lam = lcm(p-1, q-1)
    g = n+1
    L = lambda x: (x-1)//n
    n2 = n * n
    wartosc = L(pow(g, lam, n2))
    mu = pow(wartosc, -1, n)

    return (n, g), (lam, mu)

def szyfrowanie(klucz_publiczny, wiadomosc):
    n, g = klucz_publiczny
    r = randint(1, n - 1)
    while gcd(r, n) != 1:
        r = randint(1, n - 1)
    return (pow(g, wiadomosc, n * n) * pow(r, n, n * n)) % (n * n)


def deszyfrowanie(klucz_prywatny, n, szyfrogram):
    lam, mu = klucz_prywatny
    wartosc = pow(szyfrogram, lam, n * n)
    return (((wartosc - 1) // n) * mu) % n


klucz_publiczny, klucz_prywatny = generacja_kluczy(p, q)
n, _ = klucz_publiczny
wiadomosc = 12
szyfrogram = szyfrowanie(klucz_publiczny, wiadomosc)
print("Szyfrogram:", szyfrogram)
print("Odszyfrowana wiadomość:", deszyfrowanie(klucz_prywatny, n, szyfrogram))

#2

m1 = 15
m2 = 25
c1 = szyfrowanie(klucz_publiczny, m1)
c2 = szyfrowanie(klucz_publiczny, m2)

c3 = (c1 * c2) % (n * n)
suma = deszyfrowanie(klucz_prywatny, n, c3)
print("Suma odszyfrowana:", suma, "\nOczekiwana:", (m1 + m2) % n)

k = 4
c4 = pow(c1, k, n * n)
iloczyn = deszyfrowanie(klucz_prywatny, n, c4)
print("Iloczyn przez skalar odszyfrowany:", iloczyn, "\nOczekiwany:", (m1 * k) % n)


#3
def glosowanie(p,q):
    n=p*q
    klucz_publiczny, klucz_prywatny = generacja_kluczy(p,q)
    suma_szyfrogramow = 1
    for i in range(5):
        glos = int(input("Podaj głos (0 lub 1) na kandydata A: "))
        szyfrogram = szyfrowanie(klucz_publiczny, glos)
        print(f"Szyfrogram dla wyborcy {i + 1}: {szyfrogram}")
        suma_szyfrogramow = (suma_szyfrogramow * szyfrogram) % (n * n)
    
    print(f"Łączny szyfrogram głosów: {suma_szyfrogramow}")
    wynik = deszyfrowanie(klucz_prywatny, n, suma_szyfrogramow)
    print(f"Wynik głosowania (liczba głosów na kandydata A): {wynik}")
    return wynik

print(glosowanie(5,7))
    
