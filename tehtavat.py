import math

sade = float(input("Anna ympyrän säde: "))
pinta_ala = math.pi * sade ** 2
print(f"Ympyrän pinta-ala on {pinta_ala:.2f}")

kanta = float(input("Anna suorakulmion kanta: "))
korkeus = float(input("Anna suorakulmion korkeus: "))
piiri = 2 * (kanta+korkeus)
pinta_ala = kanta * korkeus
print(piiri)
print(pinta_ala)


