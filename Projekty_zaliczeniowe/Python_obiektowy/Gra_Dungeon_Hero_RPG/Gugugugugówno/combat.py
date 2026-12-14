import random
from models import (
    zbuduj_fale,
    bulat,
    luk_pustynny,
    kostur_dzina,
    miecz_rycerza,
    luk_turniejowy,
    kostur_szlachcica,
    topor_wikinga,
    luk_klanu,
    kostur_szamana,
)
from hex_grid import SiatkaHeks

# Stałe PD za ukończenie lochu: (latwy, sredni, trudny)
PD_LOCHOW = {
    "krypta_sultana": {"latwy": 100, "sredni": 180, "trudny": 320},
    "krolewskie_lochy": {"latwy": 150, "sredni": 260, "trudny": 450},
    "nordycki_hram": {"latwy": 220, "sredni": 380, "trudny": 650},
}

# Tematyczna pula nagród (broń) dla każdego lochu
NAGRODY_LOCHOW = {
    "krypta_sultana": [bulat, luk_pustynny, kostur_dzina],
    "krolewskie_lochy": [miecz_rycerza, luk_turniejowy, kostur_szlachcica],
    "nordycki_hram": [topor_wikinga, luk_klanu, kostur_szamana],
}


def losuj_nagrode(loch):
    pula = NAGRODY_LOCHOW.get(loch, [])
    return random.choice(pula) if pula else None


def symuluj_walke(bohater, loch, poziom_trudnosci):
    fale = zbuduj_fale(loch, poziom_trudnosci)
    logi = []

    for nr_fali, fala in enumerate(fale, start=1):
        logi.append(f"=== Fala {nr_fali} ({len(fala)} wrogów) ===")
        zywi_wrogowie = list(fala)

        while bohater.hp > 0 and zywi_wrogowie:
            cel = zywi_wrogowie[0]
            logi.append(bohater.atakuj(cel))
            zywi_wrogowie = [w for w in zywi_wrogowie if w.hp > 0]

            for wrog in zywi_wrogowie:
                if bohater.hp <= 0:
                    break
                logi.append(wrog.atakuj(bohater))

        if bohater.hp <= 0:
            logi.append(f"Porażka: {bohater.imie} poległ na fali {nr_fali}.")
            return {"wygrana": False, "pd": 0, "nagroda": None, "logi": logi}

    pd = PD_LOCHOW.get(loch, {}).get(poziom_trudnosci, 0)
    nagroda = losuj_nagrode(loch)
    logi.append(f"Wygrana! +{pd} PD, wylosowano: {nagroda.nazwa if nagroda else 'brak'}.")
    return {"wygrana": True, "pd": pd, "nagroda": nagroda, "logi": logi}


class BitwaHeks:
    def __init__(self, bohater, loch, poziom_trudnosci):
        self.bohater = bohater
        self.loch = loch
        self.poziom_trudnosci = poziom_trudnosci
        self.siatka = SiatkaHeks(kolumny=10, wiersze=6, promien=44, offset_x=240, offset_y=290, skala_y=0.58)

        self.fale = zbuduj_fale(loch, poziom_trudnosci)
        self.indeks_fali = 0
        self.pozycje = {}
        self.logi = []
        self.kolejka_zdarzen = []

        self.ruch_wykonany = False
        self.atak_wykonany = False
        self.koniec_bitwy = False
        self.wygrana = False
        self.nagroda_pd = 0
        self.nagroda_przedmiot = None
        self._licznik_auto_tury = 0.0

        self._rozstaw_fale()

    def _rozstaw_fale(self):
        self.pozycje.clear()
        start_gracza = (0, 2)
        self.pozycje[self.bohater] = start_gracza

        kandydaci_wrogow = []
        for r in range(self.siatka.wiersze):
            przesuniecie_q = -(r // 2)
            for offset_kol in (9, 8, 7):
                pole = (przesuniecie_q + offset_kol, r)
                if pole in self.siatka.pola and pole != start_gracza:
                    kandydaci_wrogow.append(pole)

        aktywna_fala = self.fale[self.indeks_fali]
        for idx, wrog in enumerate(aktywna_fala):
            if idx < len(kandydaci_wrogow):
                self.pozycje[wrog] = kandydaci_wrogow[idx]

        self.ruch_wykonany = False
        self.atak_wykonany = False
        self._licznik_auto_tury = 0.0
        self._dodaj_log(f"--- Fala {self.indeks_fali + 1}/{len(self.fale)} ({len(aktywna_fala)} wrogów) ---")

    def _dodaj_log(self, tekst):
        self.logi.append(tekst)
        if len(self.logi) > 7:
            self.logi.pop(0)

    def zywi_wrogowie(self):
        return [w for w in self.fale[self.indeks_fali] if w.hp > 0 and w in self.pozycje]

    def zajete_pola(self):
        return set(self.pozycje.values())

    def zasieg_ataku_jednostki(self, jednostka):
        if getattr(jednostka, "rola", None) in ("ranger", "mag"):
            return 4
        if getattr(jednostka, "klasa", None) in ("Łotrzyk", "Mag"):
            return 4
        return 1

    def dostepne_ruchy_gracza(self):
        if self.koniec_bitwy or self.ruch_wykonany or self.bohater not in self.pozycje:
            return {}
        start = self.pozycje[self.bohater]
        return self.siatka.dostepne_pola_i_sciezki(start, max_kroki=3, zajete_pola=self.zajete_pola())

    def cele_w_zasiegu_gracza(self):
        if self.koniec_bitwy or self.atak_wykonany or self.bohater not in self.pozycje:
            return {}
        poz_gracza = self.pozycje[self.bohater]
        zasieg = self.zasieg_ataku_jednostki(self.bohater)
        cele = {}
        for wrog in self.zywi_wrogowie():
            poz_wroga = self.pozycje[wrog]
            if self.siatka.odleglosc(poz_gracza, poz_wroga) <= zasieg:
                cele[poz_wroga] = wrog
        return cele

    def kliknij_pole(self, klikniety_hex):
        if self.koniec_bitwy or klikniety_hex is None:
            return

        cele = self.cele_w_zasiegu_gracza()
        if klikniety_hex in cele:
            cel = cele[klikniety_hex]
            komunikat = self.bohater.atakuj(cel)
            self.atak_wykonany = True
            self._dodaj_log(komunikat)
            self.kolejka_zdarzen.append(("attack", self.bohater, cel))

            if cel.hp <= 0:
                self.pozycje.pop(cel, None)
                self._dodaj_log(f"{cel.imie} zostaje pokonany!")

            self._sprawdz_stan_fali()
            return

        ruchy = self.dostepne_ruchy_gracza()
        if klikniety_hex in ruchy:
            sciezka = ruchy[klikniety_hex]
            self.pozycje[self.bohater] = klikniety_hex
            self.ruch_wykonany = True
            self._dodaj_log(f"{self.bohater.imie} przesuwa się na {klikniety_hex}.")
            self.kolejka_zdarzen.append(("move", self.bohater, sciezka))

    def zakoncz_ture_gracza(self):
        if self.koniec_bitwy:
            return

        poz_gracza = self.pozycje.get(self.bohater)
        if poz_gracza is None:
            return

        for wrog in list(self.zywi_wrogowie()):
            if self.bohater.hp <= 0:
                break

            poz_wroga = self.pozycje[wrog]
            zasieg = self.zasieg_ataku_jednostki(wrog)

            if self.siatka.odleglosc(poz_wroga, poz_gracza) > zasieg:
                sciezki = self.siatka.dostepne_pola_i_sciezki(
                    poz_wroga, max_kroki=3, zajete_pola=self.zajete_pola()
                )
                if sciezki:
                    najlepsze_pole = min(
                        sciezki.keys(),
                        key=lambda p: self.siatka.odleglosc(p, poz_gracza),
                    )
                    sciezka_wroga = sciezki[najlepsze_pole]
                    self.pozycje[wrog] = najlepsze_pole
                    poz_wroga = najlepsze_pole
                    self.kolejka_zdarzen.append(("move", wrog, sciezka_wroga))

            if self.siatka.odleglosc(poz_wroga, poz_gracza) <= zasieg:
                komunikat = wrog.atakuj(self.bohater)
                self._dodaj_log(komunikat)
                self.kolejka_zdarzen.append(("attack", wrog, self.bohater))

        if self.bohater.hp <= 0:
            self.koniec_bitwy = True
            self.wygrana = False
            self._dodaj_log(f"PORAŻKA! {self.bohater.imie} poległ.")
            return

        self.ruch_wykonany = False
        self.atak_wykonany = False
        self._licznik_auto_tury = 0.0
        self._dodaj_log("Twoja tura: wybierz ruch lub cel ataku.")

    def czy_gracz_skonczyl_akcje(self):
        if self.koniec_bitwy:
            return False
        ma_ruchy = bool(self.dostepne_ruchy_gracza())
        ma_cele = bool(self.cele_w_zasiegu_gracza())

        if self.ruch_wykonany and self.atak_wykonany:
            return True
        if not ma_ruchy and not ma_cele:
            return True
        return False

    def aktualizuj_auto_ture(self, dt, opoznienie=0.55):
        if self.koniec_bitwy:
            self._licznik_auto_tury = 0.0
            return

        if self.czy_gracz_skonczyl_akcje():
            self._licznik_auto_tury += dt
            if self._licznik_auto_tury >= opoznienie:
                self._licznik_auto_tury = 0.0
                self.zakoncz_ture_gracza()
        else:
            self._licznik_auto_tury = 0.0

    def _sprawdz_stan_fali(self):
        if self.zywi_wrogowie():
            return

        if self.indeks_fali + 1 < len(self.fale):
            self.indeks_fali += 1
            self._dodaj_log("Fala oczyszczona! Nadchodzi kolejna fala!")
            self._rozstaw_fale()
            return

        self.koniec_bitwy = True
        self.wygrana = True
        self.nagroda_pd = PD_LOCHOW.get(self.loch, {}).get(self.poziom_trudnosci, 0)
        self.nagroda_przedmiot = losuj_nagrode(self.loch)
        nazwa_lupu = self.nagroda_przedmiot.nazwa if self.nagroda_przedmiot else "brak"
        self._dodaj_log(f"ZWYCIĘSTWO! +{self.nagroda_pd} PD, łup: {nazwa_lupu}.")