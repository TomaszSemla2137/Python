import json
from pathlib import Path
import models

SCIEZKA_ZAPISOW = Path(__file__).resolve().parent / "saves.json"


def _indeks_przedmiotow():
    # Budujemy mapowanie nazwa -> obiekt na podstawie atrybutów z models.py
    bronie = {}
    pancerze = {}
    for nazwa, obj in vars(models).items():
        if isinstance(obj, models.Bron):
            bronie[obj.nazwa] = obj
        elif isinstance(obj, models.Pancerz):
            pancerze[obj.nazwa] = obj
    return bronie, pancerze


def wczytaj_zapisy():
    if not SCIEZKA_ZAPISOW.exists():
        return []
    tekst = SCIEZKA_ZAPISOW.read_text(encoding="utf-8").strip()
    if not tekst:
        return []
    dane = json.loads(tekst)
    if not isinstance(dane, list):
        return []

    bronie, pancerze = _indeks_przedmiotow()
    postacie = []
    for wpis in dane:
        stat = wpis["stat"]
        bron = bronie.get(wpis["bron"])
        zbroja = pancerze.get(wpis["pancerz"])
        if bron and zbroja:
            p = models.Postac(wpis["imie"], wpis["klasa"], stat, bron, zbroja)
            if "hp" in wpis:
                p.hp = wpis["hp"]
            postacie.append(p)
    return postacie


def zapisz_postac(postac):
    istniejace = []
    if SCIEZKA_ZAPISOW.exists():
        tekst = SCIEZKA_ZAPISOW.read_text(encoding="utf-8").strip()
        if tekst:
            dane = json.loads(tekst)
            if isinstance(dane, list):
                istniejace = dane

    rekord = {
        "imie": postac.imie,
        "klasa": postac.klasa,
        "stat": {
            "sila": postac.sila,
            "zrecznosc": postac.zrecznosc,
            "spryt": postac.spryt,
            "wytrzymalosc": postac.wytrzymalosc,
            "magia": postac.magia,
            "sila_woli": postac.sila_woli,
        },
        "bron": postac.bron.nazwa,
        "pancerz": postac.pancerz.nazwa,
        "hp": postac.hp,
    }

    # Aktualizujemy zapis po imieniu lub dopisujemy nowy wpis
    for i, wpis in enumerate(istniejace):
        if wpis.get("imie") == postac.imie:
            istniejace[i] = rekord
            break
    else:
        istniejace.append(rekord)

    SCIEZKA_ZAPISOW.write_text(
        json.dumps(istniejace, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )