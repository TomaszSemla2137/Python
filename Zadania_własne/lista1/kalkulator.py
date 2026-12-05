def kalkulator(a, b, aryt):                         #deklaracja funkcji kalkulator przyjmującej 3 argumenty: a, b, aryt
    if aryt == '+':                                 #warunek sprawdzający równość argumentu aryt z operatorami jakie przewidział program
        return a + b                                #zwrócenie rezultatu dla przewidzianych odpowiedzi tutaj + sumuje nam podane zmienne a i b
    elif aryt == '-':                               
        return a - b                                
    elif aryt == '*':                               
        return a * b                                
    elif aryt == '/':                               
        if b == 0:                                  #sprawdza czy druga liczba jest równa 0
            return "Nie można dzielić przez zero!"  #jeśli jest równa zero zwraca komunikat o niemożliwości dzielenia przez 0
        return a / b
    else:
        return "nieprawidłowy operator arytmetyczny"#jeśli będzie różne od 0 to wykona się dalej i dokona dzielenia
print("Podaj pierwszą liczbę:")                     #wypisuje komunikat tekstowy
a=int(input())                                      #przypisuje do a podaną przez użytkownika liczbę
b=int(input("Podaj drugą liczbę:"))                 #prosi użytkownika o podanie drugiej liczby, jest to format printa zagdnieżdzonego w inputa
print("Podaj działanie (+, -, *, /):")              #wypisuje użytkownikowyy komunikat o spodziewanych przez program odpwoiedziach
print(kalkulator(a, b, input()))                    #wypisuje funkcje z przekazanymi argumentami a i b oraz czeka na przekazanie przez użytkownika operatora
