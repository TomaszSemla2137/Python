class Pogodynka:
    def __init__(self, temp, deszcz, wiatr):
        self.temp=temp
        self.deszcz=deszcz
        self.wiatr=wiatr
    def __str__(self):
        return f"Pogoda dla dnia: {self.temp}°C, deszcz: {self.deszcz} na m^2, wiatr: {self.wiatr} km/h"