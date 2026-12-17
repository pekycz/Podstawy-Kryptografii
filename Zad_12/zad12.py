from random import randint
import hashlib

#1

q = 97
n = 5
m = 10

def generuj_prywatny_klucz(n, q):
    s = []
    for i in range(n):
        s.append(randint(0, q - 1))
    return s

def bledy_wektor(m):
    e = []
    for i in range(m):
        e.append(randint(-1, 1))
    return e

def generuj_publiczny_klucz(n, q, m):
    A = []
    for _ in range(m):
        wiersz = []
        for _ in range(n):
            wiersz.append(randint(0, q - 1))
        A.append(wiersz)
    s = generuj_prywatny_klucz(n, q)
    e = bledy_wektor(m)
    b = [
        (sum(A[i][j] * s[j] for j in range(n)) + e[i]) % q
        for i in range(m)
    ]
    return A, b, s, e


A, b, s, e = generuj_publiczny_klucz(n, q, m)
print("Macierz A:")
print(str(A).replace("], ", "],\n"))
print("Wektor błędów e:", e)
print("Wektor b:", b)
print("Klucz prywatny s:", s)

#2

def szyfruj(A, b, bit):
    x = [randint(0, 1) for _ in range(m)]
    u = [
        sum(A[i][j] * x[i] for i in range(m)) % q
        for j in range(n)
    ]
    v = (sum(b[i] * x[i] for i in range(m)) + bit * (q // 2)) % q
    return u, v


def deszyfruj(szyfrogram, s):
    u, v = szyfrogram
    wartosc = (v - sum(s[i] * u[i] for i in range(n))) % q
    odleglosc_od_zera = min(wartosc, q - wartosc)
    odleglosc_od_polowy = min(
        (wartosc - q // 2) % q,
        (q // 2 - wartosc) % q,
    )
    return int(odleglosc_od_polowy < odleglosc_od_zera)


wiadomosc = 0
szyfrogram = szyfruj(A, b, wiadomosc)
print("Szyfrogram:", szyfrogram)
print("Odszyfrowany bit:", deszyfruj(szyfrogram, s))

#3

def klucze_podpisu(A):
    ssig = [randint(-1, 1) for _ in range(n)]
    t = [sum(A[i][j] * ssig[j] for j in range(n)) % q for i in range(m)]
    return ssig, t


def wyzwanie(v, wiadomosc):
    dane = bytes(v) + wiadomosc.encode("utf-8")
    return hashlib.sha256(dane).digest()[0] & 1


def podpisz(A, ssig, wiadomosc):
    y = [randint(-1, 1) for _ in range(n)]
    v = [sum(A[i][j] * y[j] for j in range(n)) % q for i in range(m)]
    c = wyzwanie(v, wiadomosc)
    z = [y[j] + c * ssig[j] for j in range(n)]
    return z, c


def weryfikuj(A, t, wiadomosc, podpis):
    z, c = podpis
    if c not in (0, 1) or len(z) != n or any(not -2 <= x <= 2 for x in z):
        return False
    v = [
        (sum(A[i][j] * z[j] for j in range(n)) - c * t[i]) % q
        for i in range(m)
    ]
    return c == wyzwanie(v, wiadomosc)


ssig, t = klucze_podpisu(A)
wiadomosc = "Wiadomość do podpisania"
podpis = podpisz(A, ssig, wiadomosc)
print("Podpis:", podpis)
print("Podpis prawidłowy:", weryfikuj(A, t, wiadomosc, podpis))
