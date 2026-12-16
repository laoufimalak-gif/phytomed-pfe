import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="PhytoMed",
    page_icon="🌿",
    layout="wide",
)
st.markdown(
    """
    <style>
    [data-testid="stAppViewContainer"] {
        background-color: #f4f8f5;
    }
    [data-testid="stSidebar"] {
        background-color: #e6f0ea;
    }
    </style>
    """,
    unsafe_allow_html=True,
)
# =====================================================================
# 1. CLASSES THÉRAPEUTIQUES
# =====================================================================
df_classes = pd.DataFrame([
    {
        "ID": "CL001",
        "Classe thérapeutique": "Antidiabétiques",
        "Indication principale": "Diabète",
        "Objectif thérapeutique": "Régulation de la glycémie",
    },
    {
        "ID": "CL002",
        "Classe thérapeutique": "Antihypertenseurs",
        "Indication principale": "Hypertension artérielle",
        "Objectif thérapeutique": "Réduction et contrôle de la pression artérielle",
    },
    {
        "ID": "CL003",
        "Classe thérapeutique": "Anticoagulants",
        "Indication principale": "Prévention des thromboses",
        "Objectif thérapeutique": "Prévention de la formation ou de l'extension des caillots",
    },
    {
        "ID": "CL004",
        "Classe thérapeutique": "Antibiotiques",
        "Indication principale": "Infections bactériennes",
        "Objectif thérapeutique": "Éradication ou inhibition des bactéries pathogènes",
    },
    # Pour ajouter une classe thérapeutique, décommente et complète le bloc ci-dessous :
    # {
    #     "ID": "CL005",
    #     "Classe thérapeutique": "Nom de la classe",
    #     "Indication principale": "Indication principale",
    #     "Objectif thérapeutique": "Objectif thérapeutique",
    # },
])

# =====================================================================
# 2. MÉDICAMENTS
# =====================================================================
df_medicaments = pd.DataFrame([
    {
        "ID": "MED001",
        "Nom commercial / DCI": "Metformine",
        "Classe thérapeutique": "Antidiabétiques",
        "Indications": "Diabète de type 2",
        "Mécanisme d'action": "Diminue la production hépatique de glucose",
        "Effets indésirables": "À compléter selon source officielle",
        "Contre-indications": "À compléter selon source officielle",
    },
    {
        "ID": "MED002",
        "Nom commercial / DCI": "Amlodipine",
        "Classe thérapeutique": "Antihypertenseurs",
        "Indications": "Hypertension artérielle, angor",
        "Mécanisme d'action": "Bloque les canaux calciques",
        "Effets indésirables": "À compléter selon source officielle",
        "Contre-indications": "À compléter selon source officielle",
    },
    {
        "ID": "MED003",
        "Nom commercial / DCI": "Warfarine",
        "Classe thérapeutique": "Anticoagulants",
        "Indications": "Prévention des événements thromboemboliques",
        "Mécanisme d'action": "Inhibe la synthèse des facteurs de coagulation dépendants de la vitamine K",
        "Effets indésirables": "À compléter selon source officielle",
        "Contre-indications": "À compléter selon source officielle",
    },
    # Pour ajouter un médicament, décommente et complète le bloc ci-dessous :
    # {
    #     "ID": "MED004",
    #     "Nom commercial / DCI": "Nom du médicament",
    #     "Classe thérapeutique": "Antidiabétiques",
    #     "Indications": "Indication vérifiée",
    #     "Mécanisme d'action": "Mécanisme vérifié",
    #     "Effets indésirables": "Effets indésirables selon source officielle",
    #     "Contre-indications": "Contre-indications selon source officielle",
    # },
])

# =====================================================================
# 3. PLANTES MÉDICINALES
# =====================================================================
df_plantes = pd.DataFrame([
    {
        "ID": "PL001",
        "Nom scientifique": "Trigonella foenum-graecum",
        "Noms communs": "Fenugrec",
        "Famille botanique": "Fabaceae",
        "Partie utilisée": "Graines",
        "Constituants / Principes actifs": "Saponines, fibres",
        "Mécanisme pharmacologique": "À compléter selon littérature",
        "Usages traditionnels et données cliniques": "À compléter selon sources",
        "Toxicité et limites": "À vérifier selon sources",
    },
    {
        "ID": "PL002",
        "Nom scientifique": "Allium sativum",
        "Noms communs": "Ail",
        "Famille botanique": "Amaryllidaceae",
        "Partie utilisée": "Bulbe",
        "Constituants / Principes actifs": "Composés organosulfurés",
        "Mécanisme pharmacologique": "À compléter selon littérature",
        "Usages traditionnels et données cliniques": "À compléter selon sources",
        "Toxicité et limites": "À vérifier selon sources",
    },
    {
        "ID": "PL003",
        "Nom scientifique": "Hypericum perforatum",
        "Noms communs": "Millepertuis",
        "Famille botanique": "Hypericaceae",
        "Partie utilisée": "Parties aériennes",
        "Constituants / Principes actifs": "Hyperforine, hypericine",
        "Mécanisme pharmacologique": "À compléter selon littérature",
        "Usages traditionnels et données cliniques": "À compléter selon sources",
        "Toxicité et limites": "À vérifier selon sources",
    },
    # Pour ajouter une plante, décommente et complète le bloc ci-dessous :
    # {
    #     "ID": "PL004",
    #     "Nom scientifique": "Genre espèce",
    #     "Noms communs": "Nom commun",
    #     "Famille botanique": "Famille botanique",
    #     "Partie utilisée": "Partie utilisée",
    #     "Constituants / Principes actifs": "Constituants vérifiés",
    #     "Mécanisme pharmacologique": "Mécanisme selon littérature",
    #     "Usages traditionnels et données cliniques": "Usages traditionnels / données cliniques",
    #     "Toxicité et limites": "Toxicité et limites selon sources",
    # },
])

# =====================================================================
# 4. INTERACTIONS (UNIQUEMENT DES INTERACTIONS DOCUMENTÉES PAR SOURCE)
# =====================================================================
df_interactions = pd.DataFrame([
    # Pour ajouter une interaction vérifiée, décommente et complète le bloc ci-dessous :
    # {
    #     "ID": "INT001",
    #     "Médicament": "Nom du médicament",
    #     "Plante": "Nom scientifique de la plante",
    #     "Mécanisme (pharmacocinétique / pharmacodynamique)": "Mécanisme documenté",
    #     "Effet observé": "Effet observé dans la source",
    #     "Gravité": "Gravité indiquée par la source",
    #     "Niveau de preuve": "Niveau de preuve",
    #     "Type d'étude": "Type d'étude",
    #     "Année": "Année",
    #     "Source / DOI / URL": "DOI, URL ou référence",
    #     "Limites": "Limites de l'étude",
    # },
])

if df_interactions.empty:
    df_interactions = pd.DataFrame(
        columns=[
            "ID",
            "Médicament",
            "Plante",
            "Mécanisme (pharmacocinétique / pharmacodynamique)",
            "Effet observé",
            "Gravité",
            "Niveau de preuve",
            "Type d'étude",
            "Année",
            "Source / DOI / URL",
            "Limites",
        ]
    )

# =====================================================================
# EN-TÊTE ET NAVIGATION
# =====================================================================
st.title("🌿 PhytoMed")
st.subheader("Plateforme d'analyse des interactions entre plantes médicinales et médicaments")

st.sidebar.title("Menu principal")
page = st.sidebar.radio(
    "Choisir une rubrique",
    [
        "Accueil",
        "Classes thérapeutiques",
        "Médicaments",
        "Plantes médicinales",
        "Interactions",
    ],
)

st.header(page)

# =====================================================================
# RUBRIQUE 1 : ACCUEIL
# =====================================================================
if page == "Accueil":
    st.write("Bienvenue sur notre plateforme scientifique dédiée à l'étude des interactions entre plantes médicinales et médicaments.")
    st.info(
        "Explorez les classes thérapeutiques, les médicaments, les plantes médicinales et les interactions documentées."
    )

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Classes thérapeutiques", len(df_classes))
    col2.metric("Médicaments", len(df_medicaments))
    col3.metric("Plantes médicinales", len(df_plantes))
    col4.metric("Interactions validées", len(df_interactions))

    st.markdown("### Objectifs et méthodologie de la plateforme")
    st.markdown(
        """
        - **Structurer les connaissances** : relier les classes thérapeutiques, les médicaments, les plantes médicinales et les interactions.
        - **Garantir la rigueur scientifique** : distinguer l'usage traditionnel d'une plante d'une interaction clinique démontrée.
        - **Tracer les preuves** : associer chaque interaction à son mécanisme, son niveau de preuve, le type d'étude et sa source (DOI / URL).
        """
    )

# =====================================================================
# RUBRIQUE 2 : CLASSES THÉRAPEUTIQUES
# =====================================================================
elif page == "Classes thérapeutiques":
    st.write("Catalogue des classes thérapeutiques et de leurs indications principales.")
    recherche_classe = st.text_input("Rechercher une classe thérapeutique ou une indication")

    vue_classes = df_classes.copy()
    if recherche_classe:
        masque = (
            vue_classes["Classe thérapeutique"].str.contains(recherche_classe, case=False, na=False)
            | vue_classes["Indication principale"].str.contains(recherche_classe, case=False, na=False)
            | vue_classes["Objectif thérapeutique"].str.contains(recherche_classe, case=False, na=False)
        )
        vue_classes = vue_classes[masque]

    st.dataframe(vue_classes, use_container_width=True, hide_index=True)

    st.markdown("### Médicaments associés par classe")
    classes_liste = sorted(df_medicaments["Classe thérapeutique"].unique().tolist())
    classe_selection = st.selectbox("Choisir une classe pour voir les médicaments associés", classes_liste)
    meds_associes = df_medicaments[df_medicaments["Classe thérapeutique"] == classe_selection]
    st.dataframe(meds_associes, use_container_width=True, hide_index=True)

# =====================================================================
# RUBRIQUE 3 : MÉDICAMENTS
# =====================================================================
elif page == "Médicaments":
    st.write("Catalogue des médicaments : classe thérapeutique, indications, mécanisme d'action, effets indésirables et contre-indications.")

    col_f1, col_f2 = st.columns(2)
    with col_f1:
        options_classes = ["Toutes"] + sorted(df_medicaments["Classe thérapeutique"].unique().tolist())
        filtre_classe_med = st.selectbox("Filtrer par classe thérapeutique", options_classes)
    with col_f2:
        recherche_med = st.text_input("Rechercher un médicament, une indication ou un mécanisme")

    vue_med = df_medicaments.copy()
    if filtre_classe_med != "Toutes":
        vue_med = vue_med[vue_med["Classe thérapeutique"] == filtre_classe_med]
    if recherche_med:
        masque_med = (
            vue_med["Nom commercial / DCI"].str.contains(recherche_med, case=False, na=False)
            | vue_med["Indications"].str.contains(recherche_med, case=False, na=False)
            | vue_med["Mécanisme d'action"].str.contains(recherche_med, case=False, na=False)
            | vue_med["Effets indésirables"].str.contains(recherche_med, case=False, na=False)
            | vue_med["Contre-indications"].str.contains(recherche_med, case=False, na=False)
        )
        vue_med = vue_med[masque_med]

    st.dataframe(vue_med, use_container_width=True, hide_index=True)

# =====================================================================
# RUBRIQUE 4 : PLANTES MÉDICINALES
# =====================================================================
elif page == "Plantes médicinales":
    st.write("Catalogue des plantes médicinales : nom scientifique, noms communs, famille, partie utilisée, constituants, usages et toxicité.")

    col_p1, col_p2 = st.columns(2)
    with col_p1:
        options_parties = ["Toutes"] + sorted(df_plantes["Partie utilisée"].unique().tolist())
        filtre_partie = st.selectbox("Filtrer par partie utilisée", options_parties)
    with col_p2:
        recherche_plante = st.text_input("Rechercher une plante, un constituant ou un usage")

    vue_plantes = df_plantes.copy()
    if filtre_partie != "Toutes":
        vue_plantes = vue_plantes[vue_plantes["Partie utilisée"] == filtre_partie]
    if recherche_plante:
        masque_plante = (
            vue_plantes["Nom scientifique"].str.contains(recherche_plante, case=False, na=False)
            | vue_plantes["Noms communs"].str.contains(recherche_plante, case=False, na=False)
            | vue_plantes["Famille botanique"].str.contains(recherche_plante, case=False, na=False)
            | vue_plantes["Constituants / Principes actifs"].str.contains(recherche_plante, case=False, na=False)
            | vue_plantes["Toxicité et limites"].str.contains(recherche_plante, case=False, na=False)
        )
        vue_plantes = vue_plantes[masque_plante]

    st.dataframe(vue_plantes, use_container_width=True, hide_index=True)

# =====================================================================
# RUBRIQUE 5 : INTERACTIONS
# =====================================================================
elif page == "Interactions":
    st.write("Analyse des interactions entre plantes médicinales et médicaments à partir de données scientifiques vérifiées.")
    st.warning(
        "Important : une plante traditionnellement utilisée pour une maladie n'est pas automatiquement compatible avec les médicaments de cette maladie. "
        "Chaque interaction affichée doit être appuyée par une source scientifique et préciser le niveau de preuve."
    )

    if df_interactions.empty:
        st.info(
            "Aucune interaction validée n'est encore enregistrée dans cette table. "
            "Décommentez et remplissez le bloc dans df_interactions uniquement pour des interactions appuyées par une source scientifique."
        )
    else:
        col_i1, col_i2, col_i3 = st.columns(3)
        with col_i1:
            med_options = ["Tous"] + sorted(df_interactions["Médicament"].dropna().unique().tolist())
            med_sel = st.selectbox("Filtrer par médicament", med_options)
        with col_i2:
            plante_options = ["Toutes"] + sorted(df_interactions["Plante"].dropna().unique().tolist())
            plante_sel = st.selectbox("Filtrer par plante", plante_options)
        with col_i3:
            preuve_options = ["Tous"] + sorted(df_interactions["Niveau de preuve"].dropna().unique().tolist())
            preuve_sel = st.selectbox("Filtrer par niveau de preuve", preuve_options)

        vue_inter = df_interactions.copy()
        if med_sel != "Tous":
            vue_inter = vue_inter[vue_inter["Médicament"] == med_sel]
        if plante_sel != "Tous":
            vue_inter = vue_inter[vue_inter["Plante"] == plante_sel]
        if preuve_sel != "Tous":
            vue_inter = vue_inter[vue_inter["Niveau de preuve"] == preuve_sel]

        st.dataframe(vue_inter, use_container_width=True, hide_index=True)
