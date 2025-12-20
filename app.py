import streamlit as st
import pandas as pd
import os
import matplotlib.pyplot as plt

FICHIER_EXCEL = "ventes.xlsx"

# -----------------------------
# Initialisation du fichier
# -----------------------------
if not os.path.exists(FICHIER_EXCEL):
    pd.DataFrame(columns=["DATE", "PRIX"]).to_excel(FICHIER_EXCEL, index=False)

def charger_donnees():
    return pd.read_excel(FICHIER_EXCEL)

def sauvegarder_donnees(df):
    df.to_excel(FICHIER_EXCEL, index=False)

# -----------------------------
# Interface
# -----------------------------
st.set_page_config(page_title="Gestion des ventes", layout="centered")
st.title("📊 Gestion des ventes")

menu = st.selectbox(
    "Choisissez une action :",
    [
        "➕ Ajouter une vente",
        "📂 Importer depuis un CSV",
        "✏️ Modifier / Supprimer une ligne",
        "📊 Analyse des ventes"
    ]
)

# =============================
# 1️⃣ AJOUT MANUEL
# =============================
if menu == "➕ Ajouter une vente":
    st.subheader("Ajouter une vente")

    date = st.date_input("Date")
    prix = st.number_input("Prix (MAD)", min_value=0.0, step=1.0)

    if st.button("Enregistrer"):
        df = charger_donnees()
        df.loc[len(df)] = [date, prix]
        sauvegarder_donnees(df)
        st.success("✅ Vente enregistrée")

    # st.dataframe(charger_donnees())
    df_affichage = charger_donnees().copy()
    df_affichage.index += 1
    st.dataframe(df_affichage)


# =============================
# 2️⃣ IMPORT CSV
# =============================
elif menu == "📂 Importer depuis un CSV":
    st.subheader("Importer des ventes depuis un CSV")

    fichier_csv = st.file_uploader("Choisir un fichier CSV", type="csv")

    if fichier_csv:
        try:
            df_csv = pd.read_csv(fichier_csv)

            if not {"DATE", "PRIX"}.issubset(df_csv.columns):
                st.error("❌ Le CSV doit contenir au moins DATE et PRIX")
            else:
                # Supprimer la colonne de numérotation si elle existe
                df_csv = df_csv[["DATE", "PRIX"]]

                df_excel = charger_donnees()
                df_final = pd.concat([df_excel, df_csv], ignore_index=True)

                sauvegarder_donnees(df_final)
                st.success("✅ Import réussi")
                st.dataframe(df_final)

        except Exception as e:
            st.error(f"Erreur lors de l'import : {e}")

# =============================
# 3️⃣ MODIFICATION / SUPPRESSION
# =============================
elif menu == "✏️ Modifier / Supprimer une ligne":
    st.subheader("Modifier ou supprimer une vente")

    df = charger_donnees()

    if df.empty:
        st.warning("Aucune donnée disponible")
    else:
        df_affichage = df.copy()
        df_affichage.index += 1
        st.dataframe(df_affichage)

        ligne = st.number_input(
            "Numéro de ligne",
            min_value=1,
            max_value=len(df),
            step=1
        )

        index = ligne - 1

        nouvelle_date = st.date_input(
            "Nouvelle date",
            pd.to_datetime(df.at[index, "DATE"])
        )

        nouveau_prix = st.number_input(
            "Nouveau prix (MAD)",
            min_value=0.0,
            value=float(df.at[index, "PRIX"])
        )

        col1, col2 = st.columns(2)

        with col1:
            if st.button("💾 Modifier"):
                df.at[index, "DATE"] = nouvelle_date
                df.at[index, "PRIX"] = nouveau_prix
                sauvegarder_donnees(df)
                st.success("✅ Ligne modifiée")

        with col2:
            if st.button("🗑️ Supprimer"):
                df = df.drop(index).reset_index(drop=True)
                sauvegarder_donnees(df)
                st.success("🗑️ Ligne supprimée")

# =============================
# 4️⃣ ANALYSE DES VENTES
# =============================
elif menu == "📊 Analyse des ventes":
    st.subheader("Analyse des ventes")

    df = charger_donnees()

    if df.empty:
        st.warning("Aucune donnée à analyser")
    else:
        total = df["PRIX"].sum()
        st.metric("💰 Total des ventes (MAD)", f"{total:.2f}")

         

    st.divider()

    if st.button("🗑️ Réinitialiser le fichier Excel"):
        sauvegarder_donnees(pd.DataFrame(columns=["DATE", "PRIX"]))
        st.success("♻️ Fichier réinitialisé")
