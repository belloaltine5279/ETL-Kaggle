import os
import pandas as pd
directory = r"C:\Users\Bello\Desktop\kaggle"
files = [
    "AGE_GROW_TABLE.csv",
    "FISH_TABLE.csv",
    "LAB_COUNTS.csv",
    "STOMACH_TABLE.csv"
]
dataframes = {}
print("=" * 60)
print("LECTURE DES FICHIERS CSV")
print("=" * 60)
for file in files:

    file_path = os.path.join(directory, file)
    print(f"\n Fichier : {file}")
    print(f" Chemin  : {file_path}")

    if os.path.exists(file_path):
        try:

            df = pd.read_csv(file_path)
            dataframes[file] = df

            print(f" Fichier lu avec succès !")
            print(f"   • Dimensions : {df.shape[0]} lignes × {df.shape[1]} colonnes")
            print(f"   • Colonnes   : {list(df.columns)}")
            print(f"\n   Aperçu (5 premières lignes) :")
            print(df.head().to_string())
            print("-" * 60)
        except Exception as e:
            print(f" Erreur lors de la lecture : {e}")
    else:
        print(f" Fichier introuvable : {file_path}")
print("\n" + "=" * 60)
print("RÉSUMÉ")
print("=" * 60)
for name, df in dataframes.items():
    print(f" {name} : {df.shape[0]} lignes, {df.shape[1]} colonnes")
