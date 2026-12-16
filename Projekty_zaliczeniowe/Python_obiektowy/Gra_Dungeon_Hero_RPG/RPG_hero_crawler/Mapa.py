class Mapa:
    def __init__(self, szerokosc, wysokosc):
        self.szer = szerokosc
        self.wys = wysokosc
        self.bohater = None
        self.przeciwnicy = []
        self.mapa = [[None for _ in range(szerokosc)] for _ in range(wysokosc)]

class Cell:
    def __init__(self, x, y, zone="Normal", Przeszkoda=False, Jednostka=False):
        self.x = x
        self.y = y
        self.zone = zone
        self.Przeszkoda = Przeszkoda
        self.Jednostka = Jednostka


#wypełnia pustą tablicę obiektami "komórka" które potem będziemy mogli sobie edytować silnik losowości, np. przeszkodami
    def create_obstacles(self, size, x, y):
        szerokosc_obszaru = size
        wysokosc_obszaru = size
        for a in range(x, x + szerokosc_obszaru):
            for b in range(y, y + wysokosc_obszaru):
                self.mapa[a][b] = Cell(a, b)
#określa obszar i losowo tworzy w nim bohatera
    def spawn_hero(self):
        szerokosc_obszaru = self.szer
        wysokosc_obszaru = 5
        x_min, y_min, x_max, y_max = oblicz_obszar_spawnu(self.szer, self.wys, szerokosc_obszaru, wysokosc_obszaru)
        a = random.randint(x_min, x_max)
        b = random.randint(y_min, y_max)
        self.bohater = Bohater(a, b)

    def update_map(self):

    def spawn_enemy(self):
        szerokosc_obszaru = self.szer
        wysokosc_obszaru = 5
        x_min, y_min, x_max, y_max = oblicz_obszar_spawnu(self.szer, self.wys, szerokosc_obszaru, wysokosc_obszaru)
        max_prob = 100
        for _ in range(max_prob):
            a = random.randint(x_min, x_max)
            b = random.randint(y_min, y_max)
            # Sprawdzamy, czy pole jest wolne (brak przeszkody i brak jednostki)
            if self.czy_mozna_wejsc(a, b):
                self.przeciwnicy.append(Przeciwnik(a, b))
                self.update_map()
                return True

        return False