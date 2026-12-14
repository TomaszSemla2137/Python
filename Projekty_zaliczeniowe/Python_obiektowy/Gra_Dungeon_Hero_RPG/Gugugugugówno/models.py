import random


# Funkcja przeliczająca wartość atrybutu na modyfikator statystyki (styl D&D)
def modyfikator(wartosc):
    return (wartosc - 10) // 2


# Funkcja losująca wynik rzutu kośćmi w zapisie "XkY" (np. "1k6", "2k8")
def rzuc_kostkami(kostki):
    # Rozdzielamy napis po znaku 'k' na liczbę kości i liczbę ścianek
    czesci = kostki.lower().split("k")
    if len(czesci) != 2:
        raise ValueError(f"Nieprawidłowy format kości: {kostki}")

    l_kostek = int(czesci[0])
    l_scianek = int(czesci[1])

    if l_kostek < 1 or l_scianek < 1:
        raise ValueError("Liczba kości i ścianek musi być dodatnia")

    suma = 0
    for _ in range(l_kostek):
        suma += random.randint(1, l_scianek)
    return suma


# Słownik bazowy ze wszystkimi 6 statystykami na poziomie 10
statystyki_bazowe = {
    "sila": 10,
    "zrecznosc": 10,
    "spryt": 10,
    "wytrzymalosc": 10,
    "magia": 10,
    "sila_woli": 10,
}


# Tworzy nowy słownik statystyk i losuje wskazane cechy klasowe w zakresie 10-14
def utworz_statystyki_klasy(cechy_klasyowe):
    stat = statystyki_bazowe.copy()
    for cecha in cechy_klasyowe:
        if cecha in stat:
            stat[cecha] = random.randint(10, 14)
    return stat


# Szablon definicji broni
class Bron:
    def __init__(self, nazwa, obrazenia):
        self.nazwa = nazwa
        self.obrazenia = obrazenia


# Szablon definicji pancerza
class Pancerz:
    def __init__(self, nazwa, obrona):
        self.nazwa = nazwa
        self.obrona = obrona


# Szablon postaci gracza
class Postac:
    def __init__(self, imie, klasa, stat, bron_startowa, zbroja_startowa, hp_bazowe=20):
        self.imie = imie
        self.klasa = klasa
        self.sila = stat["sila"]
        self.zrecznosc = stat["zrecznosc"]
        self.spryt = stat["spryt"]
        self.wytrzymalosc = stat["wytrzymalosc"]
        self.magia = stat["magia"]
        self.sila_woli = stat["sila_woli"]
        self.bron = bron_startowa
        self.pancerz = zbroja_startowa

        # Wytrzymałość zwiększa maksymalne HP przez modyfikator
        self.max_hp = max(1, hp_bazowe + modyfikator(self.wytrzymalosc))
        self.hp = self.max_hp

    # Klasa pancerza: 10 + modyfikator ze zręczności + premia ze zbroi
    def klasa_pancerza(self):
        return 10 + modyfikator(self.zrecznosc) + self.pancerz.obrona

    # Test trafienia: 1k20 + modyfikator zręczności vs KP celu
    def atakuj(self, cel):
        if self.hp <= 0:
            return f"{self.imie} nie może zaatakować (0 HP)."

        rzut_k20 = random.randint(1, 20)
        mod_zr = modyfikator(self.zrecznosc)
        suma_trafienia = rzut_k20 + mod_zr
        kp_celu = cel.klasa_pancerza()

        # Próg krytyka obniża modyfikator ze sprytu (np. bazowo 20, przy +1 daje 19-20)
        prog_kryta = max(2, 20 - max(0, modyfikator(self.spryt)))
        czy_kryt = rzut_k20 >= prog_kryta

        if suma_trafienia < kp_celu and not czy_kryt:
            return f"{self.imie} pudłuje ({rzut_k20}{mod_zr:+d} = {suma_trafienia} vs KP {kp_celu})."

        obrazenia = rzuc_kostkami(self.bron.obrazenia) + modyfikator(self.sila)
        if czy_kryt:
            obrazenia *= 2

        obrazenia = max(1, obrazenia)
        cel.hp = max(0, cel.hp - obrazenia)
        typ_ciosu = "KRYTYK!" if czy_kryt else "Trafienie"
        return (
            f"{typ_ciosu} {self.imie} -> {cel.imie}: "
            f"rzut {suma_trafienia} vs KP {kp_celu}, zadaje {obrazenia} obr. "
            f"({cel.imie} ma {cel.hp}/{cel.max_hp} HP)."
        )


# Obiekty broni
miecz_dlugi = Bron("Miecz_długi", "1k6")
luk = Bron("Łuk", "1k6")
kostur = Bron("Kostur", "1k4")
bulat = Bron("Bułat", "1k8")
luk_pustynny = Bron("Łuk_pustynny", "1k8")
kostur_dzina = Bron("Kostur_dziny", "1k6")
miecz_rycerza = Bron("Miecz_rycerza", "1k10")
luk_turniejowy = Bron("Łuk_turniejowy", "1k10")
kostur_szlachcica = Bron("Kostur_szlachcica", "1k8")
topor_wikinga = Bron("Topór_wikinga", "2k8")
luk_klanu = Bron("Łuk_klanu_kruka", "2k8")
kostur_szamana = Bron("Kostur_szamana", "2k6")

# Obiekty pancerzy
kolczuga = Pancerz("Kolczuga", 2)
skorznia = Pancerz("Skórznia", 1)
szaty = Pancerz("Szaty", 0)
zbroja_pustyni = Pancerz("Zbroja_pustynna", 4)
szaty_wedrowca = Pancerz("Szaty_wędrowca", 3)
szaty_dzina = Pancerz("Szaty_dziny", 2)
zbroja_rycerza = Pancerz("Zbroja_rycerza", 5)
zbroja_turniejowa = Pancerz("Zbroja_turniejowa", 4)
zbroja_szlachcica = Pancerz("Zbroja_szlachcica", 3)
zbroja_wikinga = Pancerz("Zbroja_wikinga", 6)
pancerz_klanu = Pancerz("Pancerz_klanu_kruka", 5)
szaty_szamana = Pancerz("Szaty_szamana", 4)
def stworz_rycerza(imie):
    stat = utworz_statystyki_klasy(["sila", "wytrzymalosc"])
    return Postac(imie, "Rycerz", stat, miecz_dlugi, kolczuga, hp_bazowe=26)


def stworz_lotrzyka(imie):
    stat = utworz_statystyki_klasy(["zrecznosc", "spryt"])
    return Postac(imie, "Łotrzyk", stat, luk, skorznia, hp_bazowe=20)


def stworz_maga(imie):
    stat = utworz_statystyki_klasy(["magia", "sila_woli"])
    return Postac(imie, "Mag", stat, kostur, szaty, hp_bazowe=16)
class Przeciwnik(Postac):
    def __init__(self, imie, klasa, rola, stat, bron, pancerz, hp_bazowe=18):
        # Wywołujemy konstruktor klasy nadrzędnej Postac
        super().__init__(imie, klasa, stat, bron, pancerz, hp_bazowe=hp_bazowe)
        # Rola steruje zachowaniem na siatce heksów i doborem ataku ("woj", "ranger", "mag")
        self.rola = rola
def stworz_przeciwnika(loch, rola, mnoznik_trudnosci=1.0):
    # Mnożnik trudności (np. 1.0 dla łatwego, 1.2 dla średniego, 1.4 dla trudnego/2. fali)
    bonus_hp = int(round((mnoznik_trudnosci - 1.0) * 10))

    if loch == "krypta_sultana":
        if rola == "woj":
            stat = {"sila": 12, "zrecznosc": 9, "spryt": 8, "wytrzymalosc": 14, "magia": 8, "sila_woli": 10}
            return Przeciwnik("Pustynny trup", "Nieumarły", "woj", stat, bulat, zbroja_pustyni, hp_bazowe=18 + bonus_hp)
        if rola == "ranger":
            stat = {"sila": 10, "zrecznosc": 14, "spryt": 12, "wytrzymalosc": 10, "magia": 8, "sila_woli": 10}
            return Przeciwnik("Szkielet nomad", "Nieumarły", "ranger", stat, luk_pustynny, skorznia, hp_bazowe=14 + bonus_hp)
        if rola == "mag":
            stat = {"sila": 8, "zrecznosc": 10, "spryt": 11, "wytrzymalosc": 10, "magia": 14, "sila_woli": 13}
            return Przeciwnik("Zaklinacz dżinów", "Nieumarły", "mag", stat, kostur_dzina, szaty_dzina, hp_bazowe=13 + bonus_hp)

    if loch == "krolewskie_lochy":
        if rola == "woj":
            stat = {"sila": 14, "zrecznosc": 10, "spryt": 10, "wytrzymalosc": 14, "magia": 8, "sila_woli": 10}
            return Przeciwnik("Szkielet wojownik", "Nieumarły", "woj", stat, miecz_rycerza, zbroja_rycerza, hp_bazowe=22 + bonus_hp)
        if rola == "ranger":
            stat = {"sila": 10, "zrecznosc": 15, "spryt": 13, "wytrzymalosc": 11, "magia": 8, "sila_woli": 10}
            return Przeciwnik("Szkielet łucznik", "Nieumarły", "ranger", stat, luk_turniejowy, skorznia, hp_bazowe=16 + bonus_hp)
        if rola == "mag":
            stat = {"sila": 8, "zrecznosc": 11, "spryt": 12, "wytrzymalosc": 10, "magia": 15, "sila_woli": 14}
            return Przeciwnik("Szkielet mag", "Nieumarły", "mag", stat, kostur_szlachcica, szaty_wedrowca, hp_bazowe=15 + bonus_hp)

    if loch == "nordycki_hram":
        if rola == "woj":
            stat = {"sila": 15, "zrecznosc": 11, "spryt": 11, "wytrzymalosc": 15, "magia": 9, "sila_woli": 11}
            return Przeciwnik("Draugr wikinga", "Draugr", "woj", stat, topor_wikinga, zbroja_wikinga, hp_bazowe=26 + bonus_hp)
        if rola == "ranger":
            stat = {"sila": 11, "zrecznosc": 15, "spryt": 14, "wytrzymalosc": 12, "magia": 9, "sila_woli": 11}
            return Przeciwnik("Draugr myśliwy", "Draugr", "ranger", stat, luk_klanu, pancerz_klanu, hp_bazowe=19 + bonus_hp)
        if rola == "mag":
            stat = {"sila": 9, "zrecznosc": 11, "spryt": 13, "wytrzymalosc": 11, "magia": 16, "sila_woli": 15}
            return Przeciwnik("Draugr szamanki", "Draugr", "mag", stat, kostur_szamana, szaty_szamana, hp_bazowe=18 + bonus_hp)

    raise ValueError(f"Nieznany loch lub rola: {loch}, {rola}")
def zbuduj_fale(loch, poziom_trudnosci):
    def sklad_fali(woj, ranger, mag, mnoznik):
        fala = []
        fala.extend(stworz_przeciwnika(loch, "woj", mnoznik) for _ in range(woj))
        fala.extend(stworz_przeciwnika(loch, "ranger", mnoznik) for _ in range(ranger))
        fala.extend(stworz_przeciwnika(loch, "mag", mnoznik) for _ in range(mag))
        return fala

    if poziom_trudnosci == "latwy":
        return [sklad_fali(3, 2, 1, mnoznik=1.0)]

    if poziom_trudnosci == "sredni":
        return [sklad_fali(5, 3, 2, mnoznik=1.2)]

    if poziom_trudnosci == "trudny":
        # Fala 1: skład łatwy; Fala 2: skład rozszerzony i wzmocniony
        fala_1 = sklad_fali(3, 2, 1, mnoznik=1.0)
        fala_2 = sklad_fali(5, 3, 2, mnoznik=1.4)
        return [fala_1, fala_2]

    raise ValueError(f"Nieznany poziom trudności: {poziom_trudnosci}")