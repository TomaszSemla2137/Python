import math
from collections import deque
import pygame


class SiatkaHeks:
    def __init__(self, kolumny=10, wiersze=6, promien=44, offset_x=240, offset_y=290, skala_y=0.58):
        self.kolumny = kolumny
        self.wiersze = wiersze
        self.promien = promien
        self.offset_x = offset_x
        self.offset_y = offset_y
        self.skala_y = skala_y

        self.pola = set()
        for r in range(self.wiersze):
            przesuniecie_q = -(r // 2)
            for q in range(przesuniecie_q, przesuniecie_q + self.kolumny):
                self.pola.add((q, r))

    def hex_na_piksele(self, q, r):
        x = self.offset_x + self.promien * math.sqrt(3) * (q + r / 2.0)
        y = self.offset_y + (self.promien * 1.5 * r) * self.skala_y
        return int(round(x)), int(round(y))

    def wierzcholki_heksa(self, cx, cy, skala=0.96):
        punkty = []
        r_wew = self.promien * skala
        for i in range(6):
            kat = math.radians(60 * i - 30)
            px = cx + r_wew * math.cos(kat)
            py = cy + (r_wew * math.sin(kat)) * self.skala_y
            punkty.append((int(round(px)), int(round(py))))
        return punkty

    def piksele_na_hex(self, px, py):
        x = (px - self.offset_x) / self.promien
        y = ((py - self.offset_y) / self.skala_y) / self.promien

        q_f = (math.sqrt(3) / 3.0 * x) - (1.0 / 3.0 * y)
        r_f = (2.0 / 3.0 * y)
        s_f = -q_f - r_f

        q = round(q_f)
        r = round(r_f)
        s = round(s_f)

        dq = abs(q - q_f)
        dr = abs(r - r_f)
        ds = abs(s - s_f)

        if dq > dr and dq > ds:
            q = -r - s
        elif dr > ds:
            r = -q - s

        coord = (int(q), int(r))
        return coord if coord in self.pola else None

    def sasiedzi(self, q, r):
        kierunki = [(1, 0), (1, -1), (0, -1), (-1, 0), (-1, 1), (0, 1)]
        return [(q + dq, r + dr) for dq, dr in kierunki if (q + dq, r + dr) in self.pola]

    def odleglosc(self, a, b):
        q1, r1 = a
        q2, r2 = b
        return (abs(q1 - q2) + abs(q1 + r1 - q2 - r2) + abs(r1 - r2)) // 2

    def dostepne_pola_i_sciezki(self, start, max_kroki, zajete_pola):
        if start not in self.pola:
            return {}

        kolejka = deque([start])
        sciezki = {start: [start]}
        dystans = {start: 0}

        while kolejka:
            obecny = kolejka.popleft()
            krok_teraz = dystans[obecny]
            if krok_teraz >= max_kroki:
                continue

            for sasiad in self.sasiedzi(*obecny):
                if sasiad in zajete_pola and sasiad != start:
                    continue
                if sasiad not in dystans:
                    dystans[sasiad] = krok_teraz + 1
                    sciezki[sasiad] = sciezki[obecny] + [sasiad]
                    kolejka.append(sasiad)

        sciezki.pop(start, None)
        return sciezki

    def rysuj(self, ekran, dostepne_pola=None, podswietlony_hex=None):
        dostepne = dostepne_pola or set()
        warstwa_siatki = pygame.Surface(ekran.get_size(), pygame.SRCALPHA)

        for q, r in self.pola:
            cx, cy = self.hex_na_piksele(q, r)
            wierzcholki = self.wierzcholki_heksa(cx, cy)

            if (q, r) == podswietlony_hex:
                wypelnienie = (210, 185, 75, 110)
                obrys = (245, 220, 110, 220)
            elif (q, r) in dostepne:
                wypelnienie = (65, 140, 210, 95)
                obrys = (120, 190, 255, 190)
            else:
                wypelnienie = (20, 24, 30, 55)
                obrys = (200, 205, 215, 95)

            pygame.draw.polygon(warstwa_siatki, wypelnienie, wierzcholki)
            pygame.draw.polygon(warstwa_siatki, obrys, wierzcholki, width=2)

        ekran.blit(warstwa_siatki, (0, 0))