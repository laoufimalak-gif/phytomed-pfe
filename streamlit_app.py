
import streamlit as st

st.set_page_config(
    page_title="PhytoMed",
    page_icon="🌿",
    layout="wide"
)

st.title("🌿 PhytoMed")
st.subheader(
    "Plateforme d'analyse des interactions "
    "entre plantes médicinales et médicaments"
)

st.write(
    "Bienvenue sur notre plateforme scientifique."
)

st.info(
    "Explorez les classes thérapeutiques, "
    "les médicaments et les plantes médicinales."
)

st.sidebar.title("Menu principal")

page = st.sidebar.radio(
    "Choisir une rubrique",
    [
        "Accueil",
        "Classes thérapeutiques",
        "Médicaments",
        "Plantes médicinales",
        "Interactions"
    ]
)

st.header(page)

if page == "Accueil":
    st.write("Présentation générale de PhytoMed.")

elif page == "Classes thérapeutiques":
    st.write("Catalogue des classes thérapeutiques.")

elif page == "Médicaments":
    st.write("Catalogue des médicaments.")

elif page == "Plantes médicinales":
    st.write("Catalogue des plantes médicinales.")

elif page == "Interactions":
    st.write("Analyse des interactions.")
