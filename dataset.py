import csv

class Dataset:
    def __init__(self):
        self.dane = []
        self.etykiety = []
        self.train = []
        self.test = []
        self.val = []

    # 1) wczytanie datasetu
    def wczytaj_dataset(self, sciezka, czy_etykiety=False):
        self.dane = []
        self.etykiety = []

        with open(sciezka, "r", encoding="utf-8", newline="") as plik:
            reader = csv.reader(plik)

            pierwszy = True
            for wiersz in reader:
                # pomijamy puste wiersze
                if not wiersz or all(x.strip() == "" for x in wiersz):
                    continue

                if pierwszy and czy_etykiety:
                    self.etykiety = wiersz
                    pierwszy = False
                    continue

                pierwszy = False
                self.dane.append(wiersz)

    # 2) wypisanie etykiet
    def wypisz_etykiety(self):
        if self.etykiety:
            print(self.etykiety)
        else:
            print("Brak etykiet w datasecie")

    # 3) wypisanie danych
    def wypisz_dane(self, start=None, end=None):
        if start is None and end is None:
            for w in self.dane:
                print(w)
        else:
            for w in self.dane[start:end]:
                print(w)

    # 4) podział na train / test / val
    def podziel_dataset(self, train_pct, test_pct, val_pct):
        if train_pct + test_pct + val_pct != 100:
            print("Błąd: procenty muszą dawać 100")
            return

        n = len(self.dane)
        n_train = int(n * train_pct / 100)
        n_test = int(n * test_pct / 100)

        self.train = self.dane[:n_train]
        self.test = self.dane[n_train:n_train + n_test]
        self.val = self.dane[n_train + n_test:]

    # 5) liczebność klas decyzyjnych
    def wypisz_liczbe_klas(self):
        licznik = {}

        for w in self.dane:
            klasa = w[-1]
            if klasa in licznik:
                licznik[klasa] += 1
            else:
                licznik[klasa] = 1

        for k in licznik:
            print((k, licznik[k]))

    # 6) dane dla podanej klasy
    def wypisz_dla_klasy(self, wartosc):
        znaleziono = False
        for w in self.dane:
            if w[-1] == wartosc:
                print(w)
                znaleziono = True

        if not znaleziono:
            print("Brak danych dla tej klasy")

    # 7) zapis do pliku csv
    def zapisz_csv(self, dane, nazwa_pliku):
        with open(nazwa_pliku, "w", encoding="utf-8", newline="") as plik:
            writer = csv.writer(plik)
            for w in dane:
                writer.writerow(w)
