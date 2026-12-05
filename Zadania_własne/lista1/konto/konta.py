class Konta:
    def __init__(self, imie, wiek, email):
        self.imie = imie
        self.wiek = wiek
        self.email = email

    def __str__(self):
        return f"Imię: {self.imie}, wiek: {self.wiek}, email: {self.email}"

    def usun_imie(self):
        self.imie = None

    def usun_wiek(self):
        self.wiek = None

    def usun_email(self):
        self.email = None

    def usun_konto(self):
        self.usun_imie()
        self.usun_wiek()
        self.usun_email()

    def zmien_imie(self, nowe_imie):
        self.imie = nowe_imie

    def zmien_wiek(self, nowy_wiek):
        self.wiek = nowy_wiek

    def zmien_email(self, nowy_email):
        self.email = nowy_email

    def wyswietl(self):
        print(f"Imię: {self.imie}, wiek: {self.wiek}, email: {self.email}")