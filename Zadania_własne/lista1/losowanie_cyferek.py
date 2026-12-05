import random
print("Podaj dolną liczbę zakresu losowania:")
dolny=int(input())
print("Podaj górną liczbę zakresu losowania:")
gorny=int(input())
print("Podaj ilość losowanych liczb:")
ilosc=int(input())
tablica=[]
for i in range(ilosc):
    tablica.append(random.randint(dolny,gorny))
for i in range(ilosc):
    print(f"Losowa liczba {i+1}: {tablica[i]}")
