import pandas as pd

# načti starý a nový soubor
old_file = "sesit.xlsx"
new_file = "vzor.xlsx"

old_df = pd.read_excel(old_file)
new_df = pd.read_excel(new_file)

# mapování sloupců: 'stary_sloupec': 'novy_sloupec'
mapping = {
    "Jméno": "Full Name",
    "Adresa": "Street",
    "Telefon": "Phone",
    # ... doplň podle potřeby
}

# vytvoř novou tabulku pro data
output_df = pd.DataFrame()

for old_col, new_col in mapping.items():
    if old_col in old_df.columns:
        output_df[new_col] = old_df[old_col]
    else:
        output_df[new_col] = ""  # prázdný, pokud ve staré tabulce není

# zachovej ostatní sloupce nové šablony, které nejsou ve staré
for col in new_df.columns:
    if col not in output_df.columns:
        output_df[col] = new_df[col]

# ulož do nového souboru
output_df.to_excel("prevedena_sablona.xlsx", index=False)
print("Data převedena do nové šablony!")
