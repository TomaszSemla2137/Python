from pogodynka import Pogodynka
Poniedzialek=Pogodynka(15,20,10)
wtorek=Pogodynka(18,22,12)
sroda=Pogodynka(16,21,11)
czwartek=Pogodynka(14,19,9)
piatek=Pogodynka(17,23,13)
sobota=Pogodynka(20,25,15)
niedziela=Pogodynka(13,18,8)
srednia_temp=(Poniedzialek.temp+wtorek.temp+sroda.temp+czwartek.temp+piatek.temp+sobota.temp+niedziela.temp)/7
srednia_deszcz=(Poniedzialek.deszcz+wtorek.deszcz+sroda.deszcz+czwartek.deszcz+piatek.deszcz+sobota.deszcz+niedziela.deszcz)/7
srednia_wiatr=(Poniedzialek.wiatr+wtorek.wiatr+sroda.wiatr+czwartek.wiatr+piatek.wiatr+sobota.wiatr+niedziela.wiatr)/7
print(f"Średnia temperatura w tym tygodniu wynosi: {srednia_temp:.2f}°C, średnia ilość deszczu: {srednia_deszcz:.2f} na m^2, średnia prędkość wiatru: {srednia_wiatr:.2f} km/h")