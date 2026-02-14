# Dataset handling – Iris dataset (Python)

Projekt przedstawia autorską implementację klasy `Dataset` w języku Python,
umożliwiającą podstawową pracę na zbiorach danych w kontekście data mining
i przygotowania danych do dalszej analizy lub uczenia maszynowego.

Projekt nie wykorzystuje zewnętrznych bibliotek takich jak pandas czy numpy.
Wykorzystywany jest wyłącznie standardowy moduł `csv`.

Jako dane przykładowe użyto klasycznego zbioru **Iris** (`iris.data`).

---

## Zawartość repozytorium

- `dataset.py`  
  Implementacja klasy `Dataset` umożliwiającej:
  - wczytywanie danych z plików CSV,
  - obsługę plików z nagłówkiem lub bez nagłówka,
  - wyświetlanie etykiet i danych,
  - podział zbioru danych na części: train / test / validation,
  - zliczanie liczebności klas decyzyjnych,
  - filtrowanie rekordów według wybranej klasy,
  - zapis danych do pliku CSV.

- `iris.data`  
  Klasyczny zbiór Iris w formacie CSV bez nagłówków kolumn.

---

## Wymagania

- Python 3.8 lub nowszy  
- Brak bibliotek zewnętrznych (wykorzystywany jest wyłącznie standardowy moduł `csv`)

---

## Przykładowe użycie

```python
from dataset import Dataset

dt = Dataset()

dt.wczytaj_dataset("iris.data", czy_etykiety=False)
dt.wypisz_etykiety()
dt.wypisz_dane(0, 5)

dt.podziel_dataset(70, 20, 10)
dt.wypisz_liczbe_klas()

dt.wypisz_dla_klasy("Iris-setosa")
dt.zapisz_csv(dt.train, "train.csv")
```

---

## Uwagi techniczne

- Plik `iris.data` nie zawiera nagłówków kolumn, dlatego podczas wczytywania danych
  należy ustawić parametr `czy_etykiety=False`.
- Podział zbioru danych na części train/test/validation odbywa się sekwencyjnie,
  bez losowego tasowania danych.
- Projekt koncentruje się na logice przetwarzania danych, a nie na trenowaniu
  modeli uczenia maszynowego.

---

## Cel projektu

Celem projektu jest demonstracja:
- znajomości podstawowych struktur danych w Pythonie,
- pracy z plikami CSV,
- implementacji podstawowych operacji data preprocessing,
- świadomej rezygnacji z bibliotek wysokiego poziomu na rzecz własnych rozwiązań.

---

## Autor

Projekt wykonany w ramach studiów data science 
