import streamlit as st
import pandas as pd
import os
import matplotlib.pyplot as plt

# Nom du fichier Excel
FICHIER_EXCEL = "ventes.xlsx"

# Création du fichier s'il n'existe pas
if not os.path.exists(FICHIER_EXCEL):
    df_init = pd.DataFrame(columns=["DATE", "PRIX"])
    df_init.to_excel(FICHIER_EXCEL, index=False)

# Chargement des données
def charger_donnees():
    return pd.read_excel(FICHIER_EXCEL)

# Sauvegarde des données
def sauvegarder_donnees(df):
    df.to_excel(FICHIER_EXCEL, index=False)

# Interface Streamlit
st.set_page_config(page_title="Gestion des ventes", layout="centered")
st.title("📊 Application de gestion des ventes")

# Menu déroulant principal
choix = st.selectbox(
    "Choisissez une action :",
    ["➕ Ajouter des ventes", "📈 Analyse des ventes"]
)

# =========================
# AJOUT DES VENTES
# =========================
if choix == "➕ Ajouter des ventes":
    st.subheader("Ajouter une vente")

    date = st.date_input("Date de la vente")
    prix = st.number_input("Prix (en dirhams)", min_value=0.0, step=1.0)

    if st.button("Enregistrer la vente"):
        df = charger_donnees()
        nouvelle_ligne = pd.DataFrame({
            "DATE": [date],
            "PRIX": [prix]
        })
        df = pd.concat([df, nouvelle_ligne], ignore_index=True)
        sauvegarder_donnees(df)
        st.success("✅ Vente enregistrée avec succès")

    st.write("📋 Données actuelles :")
    st.dataframe(charger_donnees())

# =========================
# ANALYSE DES VENTES
# =========================
elif choix == "📈 Analyse des ventes":
    st.subheader("Analyse des ventes")

    df = charger_donnees()

    if df.empty:
        st.warning("⚠️ Aucune donnée disponible")
    else:
        # Total des ventes
        total = df["PRIX"].sum()
        st.metric("💰 Total des ventes (MAD)", f"{total:.2f}")

        # # Graphique 1 : évolution des ventes
        # st.subheader("📅 Évolution des ventes")
        # df_grouped = df.groupby("DATE")["PRIX"].sum()

        # fig, ax = plt.subplots()
        # df_grouped.plot(kind="line", marker="o", ax=ax)
        # ax.set_xlabel("Date")
        # ax.set_ylabel("Prix (MAD)")
        # ax.set_title("Ventes par date")
        # st.pyplot(fig)

        # # Graphique 2 : Répartition des ventes
        # st.subheader("📊 Répartition des ventes")
        # fig2, ax2 = plt.subplots()
        # ax2.bar(df_grouped.index.astype(str), df_grouped.values)
        # ax2.set_xlabel("Date")
        # ax2.set_ylabel("Prix (MAD)")
        # ax2.set_title("Montant des ventes par date")
        # st.pyplot(fig2)

    # Bouton de réinitialisation
    st.divider()
    if st.button("🗑️ Réinitialiser le fichier Excel"):
        df_vide = pd.DataFrame(columns=["DATE", "PRIX"])
        sauvegarder_donnees(df_vide)
        st.success("♻️ Fichier Excel réinitialisé avec succès")
