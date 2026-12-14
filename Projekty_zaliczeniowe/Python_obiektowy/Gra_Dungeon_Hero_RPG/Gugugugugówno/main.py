import pygame
import models
import storage
import animator
import combat

SZEROKOSC = 1280
WYSOKOSC = 720
FPS = 60

KOLOR_TLO = (24, 26, 32)
KOLOR_KARTA = (38, 42, 52)
KOLOR_AKTYWNA = (50, 62, 78)
KOLOR_RAMKA = (90, 100, 120)
KOLOR_ZLOTY = (210, 175, 75)
KOLOR_PRZYCISK = (62, 110, 165)
KOLOR_TEKST = (235, 238, 245)

LOCHY_INFO = [
    {
        "id": "krypta_sultana",
        "nazwa": "Krypta sułtana",
        "wrogowie": "Pustynny trup, Szkielet nomad, Zaklinacz dżinów",
    },
    {
        "id": "krolewskie_lochy",
        "nazwa": "Królewskie lochy",
        "wrogowie": "Szkielet wojownik, Szkielet łucznik, Szkielet mag",
    },
    {
        "id": "nordycki_hram",
        "nazwa": "Nordycki hram",
        "wrogowie": "Draugr wikinga, Draugr myśliwy, Draugr szamanki",
    },
]

POZIOMY_INFO = [
    ("latwy", "Łatwy (3 woj, 2 ran, 1 mag)"),
    ("sredni", "Średni (5 woj, 3 ran, 2 mag)"),
    ("trudny", "Trudny (2 fale: łatwa + trudna)"),
]


def rysuj_przycisk(ekran, czcionka, rect, tekst, kolor=KOLOR_PRZYCISK, obramowanie=KOLOR_RAMKA):
    pygame.draw.rect(ekran, kolor, rect, border_radius=6)
    pygame.draw.rect(ekran, obramowanie, rect, width=2, border_radius=6)
    etykieta = czcionka.render(tekst, True, KOLOR_TEKST)
    ekran.blit(etykieta, etykieta.get_rect(center=rect.center))


def generuj_kandydatow():
    return [
        models.stworz_rycerza("Nowy Rycerz"),
        models.stworz_lotrzyka("Nowy Łotrzyk"),
        models.stworz_maga("Nowy Mag"),
    ]


def rysuj_karte_postaci(ekran, czcionka, czcionka_mala, postac, rect, aktywna, awatary):
    kolor_tla = KOLOR_AKTYWNA if aktywna else KOLOR_KARTA
    pygame.draw.rect(ekran, kolor_tla, rect, border_radius=8)
    pygame.draw.rect(ekran, KOLOR_ZLOTY if aktywna else KOLOR_RAMKA, rect, width=2, border_radius=8)

    sprite = awatary[postac.klasa].pobierz_klatke()
    sprite_rect = sprite.get_rect(center=(rect.centerx, rect.y + 80))
    ekran.blit(sprite, sprite_rect)

    tytul = czcionka.render(f"{postac.klasa}", True, KOLOR_TEKST)
    ekran.blit(tytul, (rect.x + 20, rect.y + 152))

    staty = [
        ("Siła", postac.sila),
        ("Zręczność", postac.zrecznosc),
        ("Spryt", postac.spryt),
        ("Wytrzymałość", postac.wytrzymalosc),
        ("Magia", postac.magia),
        ("Siła woli", postac.sila_woli),
    ]
    y = rect.y + 190
    for nazwa, wartosc in staty:
        mod = models.modyfikator(wartosc)
        wiersz = czcionka_mala.render(f"{nazwa}: {wartosc} ({mod:+d})", True, KOLOR_TEKST)
        ekran.blit(wiersz, (rect.x + 20, y))
        y += 26

    y += 10
    ekran.blit(
        czcionka_mala.render(f"Broń: {postac.bron.nazwa} ({postac.bron.obrazenia})", True, KOLOR_TEKST),
        (rect.x + 20, y),
    )
    y += 26
    ekran.blit(
        czcionka_mala.render(f"Zbroja: {postac.pancerz.nazwa} (+{postac.pancerz.obrona})", True, KOLOR_TEKST),
        (rect.x + 20, y),
    )
    y += 26
    ekran.blit(
        czcionka_mala.render(f"KP: {postac.klasa_pancerza()} | HP: {postac.max_hp}", True, KOLOR_TEKST),
        (rect.x + 20, y),
    )


def aktualizuj_wizualizacje_bitwy(bitwa, animacje_jednostek, pozycje_pikselowe, sciezki_ruchu, dt):
    while bitwa.kolejka_zdarzen:
        zdarzenie = bitwa.kolejka_zdarzen.pop(0)
        typ = zdarzenie[0]

        if typ == "move":
            _, jednostka, sciezka_heksow = zdarzenie
            if jednostka in animacje_jednostek:
                animacje_jednostek[jednostka].ustaw_stan("walk", czas_trwania=0.6)
            punkty_px = [bitwa.siatka.hex_na_piksele(q, r) for q, r in sciezka_heksow[1:]]
            sciezki_ruchu[jednostka] = punkty_px

        elif typ == "attack":
            _, atakujacy, cel = zdarzenie
            if atakujacy in animacje_jednostek:
                animacje_jednostek[atakujacy].ustaw_stan("attack", czas_trwania=0.45)
            if cel in animacje_jednostek:
                animacje_jednostek[cel].ustaw_stan("hit", czas_trwania=0.45)

    for jednostka, (q, r) in bitwa.pozycje.items():
        if jednostka not in animacje_jednostek:
            klucz = jednostka.klasa if jednostka is bitwa.bohater else jednostka.imie
            animacje_jednostek[jednostka] = animator.AnimowanaJednostka(klucz, rozmiar=(76, 92))
        if jednostka not in pozycje_pikselowe:
            cx, cy = bitwa.siatka.hex_na_piksele(q, r)
            pozycje_pikselowe[jednostka] = [float(cx), float(cy)]

    predkosc = 320.0
    for jednostka in list(bitwa.pozycje.keys()):
        anim = animacje_jednostek[jednostka]
        anim.aktualizuj(dt)

        if jednostka in sciezki_ruchu and sciezki_ruchu[jednostka]:
            cel_x, cel_y = sciezki_ruchu[jednostka][0]
            akt_x, akt_y = pozycje_pikselowe[jednostka]
            dx = cel_x - akt_x
            dy = cel_y - akt_y
            dystans = (dx * dx + dy * dy) ** 0.5

            if dystans <= predkosc * dt:
                pozycje_pikselowe[jednostka] = [float(cel_x), float(cel_y)]
                sciezki_ruchu[jednostka].pop(0)
                if not sciezki_ruchu[jednostka]:
                    anim.ustaw_stan("idle")
            else:
                pozycje_pikselowe[jednostka][0] += (dx / dystans) * predkosc * dt
                pozycje_pikselowe[jednostka][1] += (dy / dystans) * predkosc * dt


def main():
    pygame.init()
    ekran = pygame.display.set_mode((SZEROKOSC, WYSOKOSC))
    pygame.display.set_caption("Dungeon RPG")
    zegar = pygame.time.Clock()

    czcionka = pygame.font.SysFont("arial", 26, bold=True)
    czcionka_mala = pygame.font.SysFont("arial", 18)
    czcionka_mini = pygame.font.SysFont("arial", 14, bold=True)

    awatary = {
        "Rycerz": animator.SpriteLubPlaceholder("assets/avatars/rycerz.gif", "RYCERZ\n(brak sprite)", (120, 120)),
        "Łotrzyk": animator.SpriteLubPlaceholder("assets/avatars/lotrzyk.gif", "ŁOTRZYK\n(brak sprite)", (120, 120)),
        "Mag": animator.SpriteLubPlaceholder("assets/avatars/mag.gif", "MAG\n(brak sprite)", (120, 120)),
    }

    tla_lochow = {
        "krypta_sultana": animator.wczytaj_tlo(
            "assets/backgrounds/krypta_sultana.png", (SZEROKOSC, WYSOKOSC), (42, 34, 24)
        ),
        "krolewskie_lochy": animator.wczytaj_tlo(
            "assets/backgrounds/krolewskie_lochy.png", (SZEROKOSC, WYSOKOSC), (26, 28, 36)
        ),
        "nordycki_hram": animator.wczytaj_tlo(
            "assets/backgrounds/nordycki_hram.png", (SZEROKOSC, WYSOKOSC), (24, 34, 38)
        ),
    }

    animacje_jednostek = {}
    pozycje_pikselowe = {}
    sciezki_ruchu = {}

    stan = "MAIN_MENU"
    aktywna_postac = None
    bitwa = None
    nagroda_odebrana = False

    kandydaci = generuj_kandydatow()
    wybrany_indeks = 0
    zapisane_postacie = []
    wybrany_zapis_idx = 0
    wybrany_loch_idx = 0
    wybrany_poziom_idx = 0

    btn_nowa = pygame.Rect(SZEROKOSC // 2 - 140, 260, 280, 56)
    btn_wczytaj = pygame.Rect(SZEROKOSC // 2 - 140, 340, 280, 56)

    btn_losuj = pygame.Rect(SZEROKOSC // 2 - 270, 620, 170, 48)
    btn_zatwierdz = pygame.Rect(SZEROKOSC // 2 - 80, 620, 200, 48)
    btn_powrot = pygame.Rect(SZEROKOSC // 2 + 140, 620, 140, 48)

    btn_zaladuj_wybrana = pygame.Rect(SZEROKOSC // 2 - 210, 620, 220, 48)
    btn_powrot_load = pygame.Rect(SZEROKOSC // 2 + 30, 620, 160, 48)

    karty_lochow_rect = [
        pygame.Rect(80, 130, 340, 290),
        pygame.Rect(470, 130, 340, 290),
        pygame.Rect(860, 130, 340, 290),
    ]
    przyciski_poziomow_rect = [
        pygame.Rect(80, 470, 340, 56),
        pygame.Rect(470, 470, 340, 56),
        pygame.Rect(860, 470, 340, 56),
    ]
    btn_wejdz_loch = pygame.Rect(SZEROKOSC // 2 - 220, 600, 240, 52)
    btn_powrot_loch = pygame.Rect(SZEROKOSC // 2 + 40, 600, 160, 52)

    btn_koniec_tury = pygame.Rect(980, 540, 240, 50)
    btn_wyjdz_z_lochu = pygame.Rect(980, 605, 240, 50)

    karty_rect = [
        pygame.Rect(80, 90, 340, 490),
        pygame.Rect(470, 90, 340, 490),
        pygame.Rect(860, 90, 340, 490),
    ]

    dziala = True
    while dziala:
        dt = zegar.tick(FPS) / 1000.0
        mysz_pos = pygame.mouse.get_pos()

        for zdarzenie in pygame.event.get():
            if zdarzenie.type == pygame.QUIT:
                dziala = False

            if zdarzenie.type == pygame.MOUSEBUTTONDOWN and zdarzenie.button == 1:
                pos = zdarzenie.pos

                if stan == "MAIN_MENU":
                    if btn_nowa.collidepoint(pos):
                        kandydaci = generuj_kandydatow()
                        wybrany_indeks = 0
                        stan = "CHAR_SELECT"
                    elif btn_wczytaj.collidepoint(pos):
                        zapisane_postacie = storage.wczytaj_zapisy()
                        wybrany_zapis_idx = 0
                        stan = "LOAD_GAME"

                elif stan == "CHAR_SELECT":
                    for i, k_rect in enumerate(karty_rect):
                        if k_rect.collidepoint(pos):
                            wybrany_indeks = i

                    if btn_losuj.collidepoint(pos):
                        kandydaci = generuj_kandydatow()
                    elif btn_zatwierdz.collidepoint(pos):
                        wybrana = kandydaci[wybrany_indeks]
                        istniejace = storage.wczytaj_zapisy()
                        wybrana.imie = f"{wybrana.klasa}_{len(istniejace) + 1}"
                        storage.zapisz_postac(wybrana)
                        aktywna_postac = wybrana
                        stan = "DUNGEON_SELECT"
                    elif btn_powrot.collidepoint(pos):
                        stan = "MAIN_MENU"

                elif stan == "LOAD_GAME":
                    for i in range(min(len(zapisane_postacie), 6)):
                        kafelek = pygame.Rect(240, 120 + i * 75, 800, 62)
                        if kafelek.collidepoint(pos):
                            wybrany_zapis_idx = i

                    if zapisane_postacie and btn_zaladuj_wybrana.collidepoint(pos):
                        aktywna_postac = zapisane_postacie[wybrany_zapis_idx]
                        stan = "DUNGEON_SELECT"
                    elif btn_powrot_load.collidepoint(pos):
                        stan = "MAIN_MENU"

                elif stan == "DUNGEON_SELECT":
                    for i, l_rect in enumerate(karty_lochow_rect):
                        if l_rect.collidepoint(pos):
                            wybrany_loch_idx = i

                    for i, p_rect in enumerate(przyciski_poziomow_rect):
                        if p_rect.collidepoint(pos):
                            wybrany_poziom_idx = i

                    if btn_wejdz_loch.collidepoint(pos) and aktywna_postac:
                        aktywna_postac.hp = aktywna_postac.max_hp
                        loch_id = LOCHY_INFO[wybrany_loch_idx]["id"]
                        poziom_id = POZIOMY_INFO[wybrany_poziom_idx][0]
                        bitwa = combat.BitwaHeks(aktywna_postac, loch_id, poziom_id)
                        animacje_jednostek.clear()
                        pozycje_pikselowe.clear()
                        sciezki_ruchu.clear()
                        nagroda_odebrana = False
                        stan = "COMBAT"
                    elif btn_powrot_loch.collidepoint(pos):
                        stan = "MAIN_MENU"

                elif stan == "COMBAT" and bitwa:
                    if not bitwa.koniec_bitwy and btn_koniec_tury.collidepoint(pos):
                        bitwa.zakoncz_ture_gracza()
                    elif btn_wyjdz_z_lochu.collidepoint(pos):
                        stan = "DUNGEON_SELECT"
                    else:
                        klikniety_hex = bitwa.siatka.piksele_na_hex(*pos)
                        bitwa.kliknij_pole(klikniety_hex)

        for awatar in awatary.values():
            awatar.aktualizuj(dt)

        if stan == "COMBAT" and bitwa and bitwa.koniec_bitwy and bitwa.wygrana and not nagroda_odebrana:
            if bitwa.nagroda_przedmiot:
                aktywna_postac.bron = bitwa.nagroda_przedmiot
            aktywna_postac.hp = aktywna_postac.max_hp
            storage.zapisz_postac(aktywna_postac)
            nagroda_odebrana = True

        ekran.fill(KOLOR_TLO)

        if stan == "MAIN_MENU":
            naglowek = czcionka.render("EKRAN STARTOWY", True, KOLOR_TEKST)
            ekran.blit(naglowek, naglowek.get_rect(center=(SZEROKOSC // 2, 170)))
            rysuj_przycisk(ekran, czcionka, btn_nowa, "Nowa gra")
            rysuj_przycisk(ekran, czcionka, btn_wczytaj, "Wczytaj grę")

        elif stan == "CHAR_SELECT":
            naglowek = czcionka.render("WYBÓR KLASY POSTACI", True, KOLOR_TEKST)
            ekran.blit(naglowek, naglowek.get_rect(center=(SZEROKOSC // 2, 42)))

            for i, postac in enumerate(kandydaci):
                rysuj_karte_postaci(
                    ekran, czcionka, czcionka_mala, postac, karty_rect[i], i == wybrany_indeks, awatary
                )

            rysuj_przycisk(ekran, czcionka_mala, btn_losuj, "Losuj cechy")
            rysuj_przycisk(ekran, czcionka_mala, btn_zatwierdz, "Zapisz i wybierz")
            rysuj_przycisk(ekran, czcionka_mala, btn_powrot, "Wstecz")

        elif stan == "LOAD_GAME":
            naglowek = czcionka.render("WCZYTAJ ZAPISANĄ POSTAĆ", True, KOLOR_TEKST)
            ekran.blit(naglowek, naglowek.get_rect(center=(SZEROKOSC // 2, 55)))

            if not zapisane_postacie:
                brak = czcionka_mala.render("Brak zapisanych postaci w saves.json", True, KOLOR_TEKST)
                ekran.blit(brak, brak.get_rect(center=(SZEROKOSC // 2, 300)))
            else:
                for i, postac in enumerate(zapisane_postacie[:6]):
                    kafelek = pygame.Rect(240, 120 + i * 75, 800, 62)
                    aktywny = i == wybrany_zapis_idx
                    pygame.draw.rect(ekran, KOLOR_AKTYWNA if aktywny else KOLOR_KARTA, kafelek, border_radius=6)
                    pygame.draw.rect(
                        ekran, KOLOR_ZLOTY if aktywny else KOLOR_RAMKA, kafelek, width=2, border_radius=6
                    )
                    opis = (
                        f"{postac.imie} | Klasa: {postac.klasa} | "
                        f"HP: {postac.hp}/{postac.max_hp} | KP: {postac.klasa_pancerza()} | "
                        f"Broń: {postac.bron.nazwa}"
                    )
                    tekst_surf = czcionka_mala.render(opis, True, KOLOR_TEKST)
                    ekran.blit(tekst_surf, (kafelek.x + 20, kafelek.y + 20))

                rysuj_przycisk(ekran, czcionka_mala, btn_zaladuj_wybrana, "Wybierz postać")

            rysuj_przycisk(ekran, czcionka_mala, btn_powrot_load, "Wstecz")

        elif stan == "DUNGEON_SELECT":
            naglowek = czcionka.render("WYBÓR LOCHU I POZIOMU TRUDNOŚCI", True, KOLOR_TEKST)
            ekran.blit(naglowek, naglowek.get_rect(center=(SZEROKOSC // 2, 42)))

            if aktywna_postac:
                info_gracza = czcionka_mala.render(
                    f"Aktywna postać: {aktywna_postac.imie} ({aktywna_postac.klasa}) | "
                    f"HP: {aktywna_postac.hp}/{aktywna_postac.max_hp} | KP: {aktywna_postac.klasa_pancerza()} | "
                    f"Broń: {aktywna_postac.bron.nazwa}",
                    True,
                    KOLOR_ZLOTY,
                )
                ekran.blit(info_gracza, info_gracza.get_rect(center=(SZEROKOSC // 2, 85)))

            wybrany_poziom_klucz = POZIOMY_INFO[wybrany_poziom_idx][0]

            for i, loch in enumerate(LOCHY_INFO):
                rect = karty_lochow_rect[i]
                aktywny = i == wybrany_loch_idx
                pygame.draw.rect(ekran, KOLOR_AKTYWNA if aktywny else KOLOR_KARTA, rect, border_radius=8)
                pygame.draw.rect(ekran, KOLOR_ZLOTY if aktywny else KOLOR_RAMKA, rect, width=2, border_radius=8)

                tytul_l = czcionka.render(loch["nazwa"], True, KOLOR_TEKST)
                ekran.blit(tytul_l, (rect.x + 18, rect.y + 18))

                wrogowie_txt = czcionka_mala.render("Przeciwnicy:", True, KOLOR_ZLOTY)
                ekran.blit(wrogowie_txt, (rect.x + 18, rect.y + 62))
                lista_w = loch["wrogowie"].split(", ")
                for idx_w, nazwa_w in enumerate(lista_w):
                    ekran.blit(
                        czcionka_mala.render(f"- {nazwa_w}", True, KOLOR_TEKST),
                        (rect.x + 24, rect.y + 88 + idx_w * 24),
                    )

                pd_nagroda = combat.PD_LOCHOW[loch["id"]][wybrany_poziom_klucz]
                ekran.blit(
                    czcionka_mala.render(f"Nagroda PD: {pd_nagroda} PD", True, KOLOR_ZLOTY),
                    (rect.x + 18, rect.y + 175),
                )

                pula = [b.nazwa for b in combat.NAGRODY_LOCHOW[loch["id"]]]
                ekran.blit(czcionka_mala.render("Losowany łup:", True, KOLOR_TEKST), (rect.x + 18, rect.y + 205))
                ekran.blit(
                    czcionka_mala.render(", ".join(pula), True, KOLOR_TEKST),
                    (rect.x + 18, rect.y + 230),
                )

            for i, (_, etykieta_poz) in enumerate(POZIOMY_INFO):
                rect = przyciski_poziomow_rect[i]
                aktywny = i == wybrany_poziom_idx
                rysuj_przycisk(
                    ekran,
                    czcionka_mala,
                    rect,
                    etykieta_poz,
                    kolor=KOLOR_AKTYWNA if aktywny else KOLOR_KARTA,
                    obramowanie=KOLOR_ZLOTY if aktywny else KOLOR_RAMKA,
                )

            rysuj_przycisk(ekran, czcionka_mala, btn_wejdz_loch, "Wejdź do lochu")
            rysuj_przycisk(ekran, czcionka_mala, btn_powrot_loch, "Menu główne")

        elif stan == "COMBAT" and bitwa:
            aktualizuj_wizualizacje_bitwy(bitwa, animacje_jednostek, pozycje_pikselowe, sciezki_ruchu, dt)

            bitwa.aktualizuj_auto_ture(dt, opoznienie=0.55)
            aktualizuj_wizualizacje_bitwy(bitwa, animacje_jednostek, pozycje_pikselowe, sciezki_ruchu, dt)

            ekran.blit(tla_lochow[bitwa.loch], (0, 0))

            hud_gora = pygame.Surface((SZEROKOSC, 92), pygame.SRCALPHA)
            hud_gora.fill((15, 17, 22, 185))
            ekran.blit(hud_gora, (0, 0))

            naglowek = czcionka.render(
                f"BITWA — Fala {bitwa.indeks_fali + 1}/{len(bitwa.fale)} | "
                f"Bohater HP: {bitwa.bohater.hp}/{bitwa.bohater.max_hp} | KP: {bitwa.bohater.klasa_pancerza()}",
                True,
                KOLOR_TEKST,
            )
            ekran.blit(naglowek, (40, 18))

            status_akcji = (
                f"Ruch: {'WYKORZYSTANY' if bitwa.ruch_wykonany else 'DOSTĘPNY (kliknij niebieski heks)'}   |   "
                f"Atak: {'WYKORZYSTANY' if bitwa.atak_wykonany else 'DOSTĘPNY (kliknij wroga w zasięgu)'}"
            )
            ekran.blit(czcionka_mala.render(status_akcji, True, KOLOR_ZLOTY), (40, 56))

            podswietlony = bitwa.siatka.piksele_na_hex(*mysz_pos)
            dostepne_ruchy = set(bitwa.dostepne_ruchy_gracza().keys())
            cele_w_zasiegu = bitwa.cele_w_zasiegu_gracza()

            bitwa.siatka.rysuj(
                ekran,
                dostepne_pola=dostepne_ruchy,
                podswietlony_hex=podswietlony,
            )

            for pole_celu in cele_w_zasiegu:
                cx, cy = bitwa.siatka.hex_na_piksele(*pole_celu)
                wierzcholki = bitwa.siatka.wierzcholki_heksa(cx, cy, skala=0.92)
                pygame.draw.polygon(ekran, (230, 65, 65), wierzcholki, width=3)

            jednostki_posortowane = sorted(
                bitwa.pozycje.keys(),
                key=lambda j: pozycje_pikselowe.get(j, (0, 0))[1],
            )

            for jednostka in jednostki_posortowane:
                px, py = pozycje_pikselowe[jednostka]
                cx, cy = int(round(px)), int(round(py))

                cien_surf = pygame.Surface((56, 22), pygame.SRCALPHA)
                pygame.draw.ellipse(cien_surf, (0, 0, 0, 130), (0, 0, 56, 22))
                ekran.blit(cien_surf, cien_surf.get_rect(center=(cx, cy + 4)))

                anim_obj = animacje_jednostek[jednostka]
                klatka = anim_obj.pobierz_klatke(odbicie_poziome=(jednostka is not bitwa.bohater))
                rect_sprite = klatka.get_rect(midbottom=(cx, cy + 6))
                ekran.blit(klatka, rect_sprite)

                hp_txt = czcionka_mini.render(f"{jednostka.hp}/{jednostka.max_hp}", True, (255, 255, 255))
                ekran.blit(hp_txt, hp_txt.get_rect(center=(cx, rect_sprite.top - 10)))

            panel_logow = pygame.Surface((910, 165), pygame.SRCALPHA)
            panel_logow.fill((20, 23, 30, 200))
            ekran.blit(panel_logow, (40, 525))
            pygame.draw.rect(ekran, KOLOR_RAMKA, (40, 525, 910, 165), width=2, border_radius=8)

            for idx_l, linia in enumerate(bitwa.logi):
                ekran.blit(
                    czcionka_mala.render(linia, True, KOLOR_TEKST),
                    (54, 535 + idx_l * 22),
                )

            if not bitwa.koniec_bitwy:
                rysuj_przycisk(ekran, czcionka_mala, btn_koniec_tury, "Koniec tury", kolor=(165, 95, 52))
            rysuj_przycisk(ekran, czcionka_mala, btn_wyjdz_z_lochu, "Powrót do lochów")

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()