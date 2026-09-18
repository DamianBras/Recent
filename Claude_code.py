"""Prosty skrypt do wczytania danych z pliku data/Analytical_DataSet.csv."""

import pandas as pd

# Ścieżka do pliku z danymi
plik_csv = "data/Analytical_DataSet.csv"

# Uwaga: plik jest bardzo duży (ok. 2 GB), więc wczytujemy tylko pierwsze 1000 wierszy,
# żeby zobaczyć jak wygląda zawartość, bez czekania na wczytanie całego pliku.
dane = pd.read_csv(plik_csv, nrows=1000)

# Wyświetlenie podstawowych informacji o danych
print("Liczba wczytanych wierszy:", len(dane))
print("Liczba kolumn:", len(dane.columns))
print("Nazwy kolumn:")
print(list(dane.columns))

# Podgląd pierwszych 5 wierszy
print("\nPodgląd danych:")
print(dane.head())
