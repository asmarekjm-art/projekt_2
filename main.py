from huba import HUBA

FILE_PATH = "data/pacjenci.ods"

huba = HUBA(FILE_PATH)

print("=== HUBA REPORT ===\n")

print("Liczba pacjentów:")
print(huba.patient_count())

print("\nKolumny:")
print(huba.show_columns())

print("\nPierwsze 5 rekordów:")
print(huba.preview_data())