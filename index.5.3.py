wyrazenie = input("Podaj wyrazenie:" )
mowie_wyraznie = []
moc_of_znak = {"+": 1, "-":1 , "*": 2, "/":2, "(":3, ")":3}
wyjscie = []
stos = []
mowie_wyraznie_tym = []
krok = 0

#usunięcie spacji + błędy
for i in wyrazenie:
    if i == " ":
        continue
    else:
        mowie_wyraznie.append(i)

#1. tworzę dobrze pustą listę        2. zamiana na wypełnioną ładną listę 3. czyszczę puste elementy
for i in range(len(mowie_wyraznie)):
    mowie_wyraznie_tym.append("")


for numer_i, i in enumerate(mowie_wyraznie):
    if i in "0123456789":
        mowie_wyraznie_tym[krok] += i
        
    elif mowie_wyraznie[numer_i] in moc_of_znak:
        krok+=1
        mowie_wyraznie_tym.insert(krok, i)
        krok+=1

while mowie_wyraznie_tym[-1] == "":
    mowie_wyraznie_tym.pop(-1)

mowie_wyraznie = mowie_wyraznie_tym
mowie_wyraznie_tym = []
        
        
#zamiana na zapis ONP
for numer_i, i in enumerate(mowie_wyraznie):
    if "0"in i or "1"in i or "2"in i or "3"in i or "4"in i or "5"in i or "6" in i or "7" in i or "8" in i or "9" in i:
        wyjscie.append(i)
    elif i in moc_of_znak:
        if stos:
            if moc_of_znak[stos[-1]] >= moc_of_znak[mowie_wyraznie[numer_i]]:
                if len(stos) != 0:
                    while moc_of_znak[stos[-1]] >= moc_of_znak[mowie_wyraznie[numer_i]]:
                        wyjscie.append(stos[-1])
                        stos.pop(-1)
                        if len(stos) == 0:
                            break
                stos.append(i)
                
                
            elif moc_of_znak[stos[-1]] < moc_of_znak[mowie_wyraznie[numer_i]]:
                stos.append(i)
        elif not stos:
            stos.append(i)

wyjscie.append(stos[0])
stos.pop(0)
#print(wyjscie)
#print(stos)

while len(stos) != 0:
    wyjscie.append(stos[-1])
    stos.pop(-1)
#print(wyjscie)
#print(stos)

#operowanie itd
#ta lista powinna sie nazywa "tos tymsczasowy"
stos_premium_ver_2_dobra_nazwa_zmiennej_png_mp4 = 0

for numer_i, i in enumerate(wyjscie):
    if i == None:
                continue
    if len(wyjscie) > 0:
        if "0"in i or "1"in i or "2"in i or "3"in i or "4"in i or "5"in i or "6" in i or "7" in i or "8" in i or "9" in i:
            stos.append(float(i))
            wyjscie[numer_i] = None
        elif i in "+-*/":
            liczba1 = stos[-2]
            liczba2 = stos[-1]
            stos.pop(-1)
            stos.pop(-1)
            if i == "+":
                wyjscie[numer_i] = None
                stos_premium_ver_2_dobra_nazwa_zmiennej_png_mp4 = liczba1 + liczba2
                stos.append(stos_premium_ver_2_dobra_nazwa_zmiennej_png_mp4)
            if i == "-":
                wyjscie[numer_i] = None
                stos_premium_ver_2_dobra_nazwa_zmiennej_png_mp4 = liczba1 - liczba2
                stos.append(stos_premium_ver_2_dobra_nazwa_zmiennej_png_mp4)
            if i == "*":
                wyjscie[numer_i] = None
                stos_premium_ver_2_dobra_nazwa_zmiennej_png_mp4 = liczba1 * liczba2
                stos.append(stos_premium_ver_2_dobra_nazwa_zmiennej_png_mp4)
            if i == "/":
                wyjscie[numer_i] = None
                if liczba2 == 0:
                    print("BŁĄD nie dziel przez 0")
                    break
                stos_premium_ver_2_dobra_nazwa_zmiennej_png_mp4 = liczba1 / liczba2
                stos.append(stos_premium_ver_2_dobra_nazwa_zmiennej_png_mp4)

            stos_premium_ver_2_dobra_nazwa_zmiennej_png_mp4 = 0

print(wyjscie)
print(stos)

        
        



