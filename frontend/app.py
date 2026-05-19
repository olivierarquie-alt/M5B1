import os

import requests
import streamlit as st
from loguru import logger

API_URL = os.getenv("API_URL", "http://backend:8000/calcul")

st.set_page_config(page_title="FastIA Frontend", page_icon="🤖")

st.title("FastIA - Calcul du carré")
st.write("Entrez un entier pour obtenir son carré via l’API FastAPI.")

nombre = st.number_input("Entier", step=1, value=0)

if st.button("Calculer"):
    try:
        logger.info(f"Envoi du nombre {nombre} à l'API")

        response = requests.post(
            API_URL,
            json={"nombre": int(nombre)},
            timeout=5,
        )

        if response.status_code == 200:
            data = response.json()
            st.success(f"Résultat : {data['resultat']}")
            logger.info(f"Résultat reçu : {data['resultat']}")
        else:
            st.error("Erreur lors de l'appel API")
            logger.error(response.text)

    except Exception as error:
        st.error("Impossible de contacter l’API")
        logger.exception(error)
