import os
import pygame
from PIL import Image


class SpriteLubPlaceholder:
    def __init__(self, sciezka_pliku, etykieta_zastepcza, rozmiar=(120, 120), fps_animacji=8):
        self.etykieta = etykieta_zastepcza
        self.rozmiar = rozmiar
        self.klatki = []
        self.indeks_klatki = 0
        self.czas_klatki = 1.0 / max(1, fps_animacji)
        self.licznik_czasu = 0.0

        if sciezka_pliku and os.path.exists(sciezka_pliku):
            self._wczytaj_klatki(sciezka_pliku)
        else:
            self.klatki = [self._stworz_placeholder()]

    def _stworz_placeholder(self):
        powierzchnia = pygame.Surface(self.rozmiar)
        powierzchnia.fill((0, 0, 0))
        pygame.draw.rect(powierzchnia, (255, 255, 255), powierzchnia.get_rect(), width=1)

        czcionka = pygame.font.SysFont("arial", 15, bold=True)
        linie = self.etykieta.split("\n")
        wysokosc_calkowita = len(linie) * czcionka.get_linesize()
        start_y = (self.rozmiar[1] - wysokosc_calkowita) // 2

        for i, linia in enumerate(linie):
            tekst = czcionka.render(linia, True, (255, 255, 255))
            rect = tekst.get_rect(centerx=self.rozmiar[0] // 2, top=start_y + i * czcionka.get_linesize())
            powierzchnia.blit(tekst, rect)

        return powierzchnia

    def _wczytaj_klatki(self, sciezka):
        obraz = Image.open(sciezka)
        liczba_klatek = getattr(obraz, "n_frames", 1)

        for i in range(liczba_klatek):
            obraz.seek(i)
            klatka_rgba = obraz.convert("RGBA").resize(self.rozmiar)
            dane = klatka_rgba.tobytes()
            surf = pygame.image.fromstring(dane, self.rozmiar, "RGBA").convert_alpha()
            self.klatki.append(surf)

    def resetuj(self):
        self.indeks_klatki = 0
        self.licznik_czasu = 0.0

    def aktualizuj(self, dt):
        if len(self.klatki) <= 1:
            return
        self.licznik_czasu += dt
        if self.licznik_czasu >= self.czas_klatki:
            self.licznik_czasu -= self.czas_klatki
            self.indeks_klatki = (self.indeks_klatki + 1) % len(self.klatki)

    def pobierz_klatke(self, odbicie_poziome=False):
        klatka = self.klatki[self.indeks_klatki]
        if odbicie_poziome:
            return pygame.transform.flip(klatka, True, False)
        return klatka


class AnimowanaJednostka:
    def __init__(self, bazowa_nazwa, katalog="assets/sprites", rozmiar=(76, 92)):
        self.bazowa_nazwa = bazowa_nazwa
        self.rozmiar = rozmiar
        etykieta_bazowa = bazowa_nazwa.replace(" ", "\n")

        self.stany = {
            "idle": SpriteLubPlaceholder(
                os.path.join(katalog, f"{bazowa_nazwa}_idle.gif"),
                f"{etykieta_bazowa}\nIDLE",
                rozmiar=rozmiar,
                fps_animacji=6,
            ),
            "walk": SpriteLubPlaceholder(
                os.path.join(katalog, f"{bazowa_nazwa}_walk.gif"),
                f"{etykieta_bazowa}\nWALK",
                rozmiar=rozmiar,
                fps_animacji=10,
            ),
            "attack": SpriteLubPlaceholder(
                os.path.join(katalog, f"{bazowa_nazwa}_attack.gif"),
                f"{etykieta_bazowa}\nATK",
                rozmiar=rozmiar,
                fps_animacji=10,
            ),
            "hit": SpriteLubPlaceholder(
                os.path.join(katalog, f"{bazowa_nazwa}_hit.gif"),
                f"{etykieta_bazowa}\nHIT",
                rozmiar=rozmiar,
                fps_animacji=10,
            ),
        }

        self.aktualny_stan = "idle"
        self.czas_pozostaly = 0.0

    def ustaw_stan(self, stan, czas_trwania=0.35):
        if stan not in self.stany:
            stan = "idle"
        self.aktualny_stan = stan
        self.stany[stan].resetuj()
        self.czas_pozostaly = 0.0 if stan == "idle" else czas_trwania

    def aktualizuj(self, dt):
        if self.aktualny_stan != "idle":
            self.czas_pozostaly -= dt
            if self.czas_pozostaly <= 0.0:
                self.aktualny_stan = "idle"
                self.stany["idle"].resetuj()

        self.stany[self.aktualny_stan].aktualizuj(dt)

    def pobierz_klatke(self, odbicie_poziome=False):
        return self.stany[self.aktualny_stan].pobierz_klatke(odbicie_poziome=odbicie_poziome)


def wczytaj_tlo(sciezka, rozmiar=(1280, 720), kolor_zastepczy=(24, 26, 32)):
    if sciezka and os.path.exists(sciezka):
        obraz = pygame.image.load(sciezka).convert()
        return pygame.transform.smoothscale(obraz, rozmiar)
    surf = pygame.Surface(rozmiar)
    surf.fill(kolor_zastepczy)
    return surf