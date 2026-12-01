import pandas as pd

biorempp = pd.read_csv("data/biorempp_db.csv", sep=";", encoding="utf-8-sig")
hadeg = pd.read_csv("data/hadeg_db.csv", sep=";", encoding="utf-8-sig")
kegg = pd.read_csv("data/kegg_degradation_db.csv", sep=";", encoding="utf-8-sig")
toxcsm = pd.read_csv("data/toxcsm_db.csv", sep=";", encoding="utf-8-sig")

print("\n========== BIOREMPP ==========")
print("Rows:", len(biorempp))
print("Columns:", list(biorempp.columns))
print(biorempp.head())

print("\n========== HADEG ==========")
print("Rows:", len(hadeg))
print("Columns:", list(hadeg.columns))
print(hadeg.head())

print("\n========== KEGG DEGRADATION ==========")
print("Rows:", len(kegg))
print("Columns:", list(kegg.columns))
print(kegg.head())

print("\n========== TOXCSM ==========")
print("Rows:", len(toxcsm))
print("Columns:", list(toxcsm.columns))
print(toxcsm.head())