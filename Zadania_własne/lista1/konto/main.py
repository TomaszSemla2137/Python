import konta

Marek = konta.Konta("Marek", 1000, "marek@mail.com")
Marek.wyswietl()
print(Marek)
Marek.zmien_email("Marek_Łowca_Szparek@mail.com")
Marek.wyswietl()#pokazuje różnicę metody __str__ od printa, tutaj mamy metodę printem "wypisz"
print(Marek)    #a tutaj metodę str która wypisuje cały obiekt a nie wybrane jego elementy, metoda wypisz mogłaby wypisywać nawet powiedzmy samego maila albo wiek 1000 letniego marka