

kanta = float(input("Anna suorakulmion kanta: "))
korkeus = float(input("Anna suorakulmion korkeus: "))

print(f"Suorakulmion piiri on: {kanta*korkeus}")


a = int(input("Anna eka luku: "))
b = int(input("Anna toka luku: "))
c = int (input("Anna kolmas luku: "))



leiviskat = float(input("Anna leiviskat: "))
naulat = float(input("Anna naulat: "))
luodit = float(input("Anna luodit: "))

luoti_grammoina = 13.3
naula_grammoina = 32 * luoti_grammoina
leiviskat_grammoina = 20 * naula_grammoina

massa_grammoina = (leiviskat * leiviskat_grammoina + naulat * naula_grammoina + luodit * luoti_grammoina)

kilot = int(massa_grammoina // 1000)
grammat = massa_grammoina % 1000

print(f"{kilot} kilogrammaa ja {grammat} grammaa")
