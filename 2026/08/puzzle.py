#!/usr/bin/env python3

data = open("input.txt").read().splitlines()
for line in data:
    d = line.split(" ")
    print(d)
    if d[0] == "Seed:":
        seed = d[1]
    elif d[0] == "Password" and d[1] == "start:":
        start = int(d[2])
    elif d[0] == "Password" and d[1] == "length:":
        length = int(d[2])

print(seed, start, length)

def gen_password(seed, start, length):
    # Krok k: bierzemy wycinek długości k od indeksu k-1, odwracamy i dopisujemy na koniec
    current = seed
    k = 1
    while len(current) < start + length:
        chunk = current[k - 1:2 * k - 1]
        current += chunk[::-1]
        k += 1
    # start liczymy od 1, więc indeks w Pythonie to start - 1
    return current[start - 1:start - 1 + length]

print(gen_password(seed, start, length))