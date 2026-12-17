# 1
import hashlib
import time
from argon2 import PasswordHasher, Type
from argon2.exceptions import VerifyMismatchError

plik = open("Zad_11/hasla.txt", "r")
hasla = plik.read().splitlines()
plik.close()
start = time.perf_counter()
for line in hasla:
    skrot = hashlib.sha256(line.encode()).hexdigest()
    print(f"Hasło: {line}, SHA-256: {skrot}")
    if skrot == "da5fe244e6daf03774a015387178b18ffda12b29a7b9905125eae90645ba0945":
        znalezione = line
end = time.perf_counter()
sredni_czas = (end - start) / len(hasla)
print(f"\nŚredni czas obliczania skrótu SHA-256: {sredni_czas:.6f} sekund")
print(f"\nZnalezione hasło: {znalezione}")


# 2
pieprz = bytes.fromhex("f111385247e72a97de0111b2137af4a2")
haslo = "wybranehaslo".encode(("utf-8"))

def sol_pieprz(pieprz, haslo):
    sol = bytes.fromhex("f398385247e72a97de0118b4217af4b2")
    nowa_sol = sol+pieprz
    nowe_haslo = haslo+nowa_sol
    skrot = hashlib.sha256(nowe_haslo).hexdigest() 
    return(f"skrot: {skrot}, \nsól: {sol}")

wynik = sol_pieprz(pieprz, haslo)
print(wynik)

#3
hasher = PasswordHasher(
    time_cost=3,
    memory_cost=65536,
    parallelism=4,
    hash_len=32,
    salt_len=16,
    type=Type.ID,
)
start3 = time.perf_counter()
czasy = []
for line in hasla:
    start2 = time.perf_counter()
    skrot = hasher.hash(line)
    end2 = time.perf_counter()
    czasy.append(end2-start2)
    try:
        hasher.verify("$argon2id$v=19$m=65536,t=3,p=4$rM4GXFzxXiaB8+twHKDDPQ$b29EBaJi15l/AOSHgnlEgO7uZYi+4RYQ4135nf42xDc", line)
        odpowiadajace = line
    except VerifyMismatchError:
        continue
end3 = time.perf_counter()
sredni_czas3 = (end3-start3)/len(hasla)
sredni_czas2 = sum(czasy)/len(czasy)

print(f"Średni czas: {sredni_czas2}, \nŚredni czas .verify: {sredni_czas3-sredni_czas2}")
print(f"\nZnalezione odpowiadajace haslo:{odpowiadajace}")