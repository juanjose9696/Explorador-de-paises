import streamlit as st
import requests

st.set_page_config(
    page_title="Explorador de Países",
    page_icon="🌍"
)

st.title("🌍 Explorador de Países")

API_URL = "https://restcountries.com/v3.1/all?fields=name,capital,population,languages,currencies,flags"

@st.cache_data
def obtener_paises():
    try:
        respuesta = requests.get(API_URL, timeout=10)
        respuesta.raise_for_status()
        return respuesta.json()
    except requests.exceptions.RequestException:
        st.error("❌ Error al conectar con la API.")
        return []

paises = obtener_paises()

if not paises:
    st.stop()

nombres = sorted(
    [pais["name"]["common"] for pais in paises]
)

pais_seleccionado = st.selectbox(
    "Selecciona un país",
    nombres
)

for pais in paises:
    if pais["name"]["common"] == pais_seleccionado:

        st.header(pais["name"]["common"])

        st.image(
            pais["flags"]["png"],
            width=250
        )

        capital = pais.get(
            "capital",
            ["No disponible"]
        )[0]

        poblacion = pais.get(
            "population",
            0
        )

        idiomas = pais.get(
            "languages",
            {}
        )

        idiomas_texto = ", ".join(
            idiomas.values()
        )

        monedas = pais.get(
            "currencies",
            {}
        )

        monedas_texto = ", ".join(
            [datos["name"] for datos in monedas.values()]
        )

        st.write(f"🏙️ Capital: {capital}")
        st.write(f"👥 Población: {poblacion:,}")
        st.write(f"🗣️ Idiomas: {idiomas_texto}")
        st.write(f"💰 Moneda: {monedas_texto}")

        break