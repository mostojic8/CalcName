import streamlit as st
from calc_engine import CalculatorError, izracunaj_izraz, resi_jednacinu
from tok_funkcije import analiziraj_tok_za_web

st.set_page_config(page_title="Kalkulator & Tok funkcije", page_icon="🧮", layout="wide")

st.title("🧮 Matematički kalkulator & Analiza funkcija")
st.caption("Izaberi šta želiš da radiš, unesi podatak i dobij rezultat i grafik direktno na sajtu.")

rezim = st.radio(
    "Izaberi opciju:",
    ["Računanje izraza", "Rešavanje jednačine", "Crtanje & Tok funkcije"],
    horizontal=True,
)

st.divider()

if rezim == "Računanje izraza":
    izraz = st.text_input("Unesi izraz:", placeholder="npr. sqrt(25) + 2^3 * sin(pi/2)")
    if st.button("Izračunaj", type="primary"):
        try:
            rez = izracunaj_izraz(izraz)
            st.success(f"Rezultat: **{rez}**")
        except CalculatorError as err:
            st.error(str(err))

elif rezim == "Rešavanje jednačine":
    jednacina = st.text_input("Unesi jednačinu po x:", placeholder="npr. x^2 - 5*x + 6 = 0")
    if st.button("Reši jednačinu", type="primary"):
        try:
            resenja = resi_jednacinu(jednacina)
            if resenja:
                st.success(f"Rešenja po x: **{resenja}**")
            else:
                st.warning("Jednačina nema realnih rešenja.")
        except CalculatorError as err:
            st.error(str(err))

else:
    col_f, col_min, col_max = st.columns([3, 1, 1])
    with col_f:
        funkcija = st.text_input("Funkcija f(x):", value="x^3 - 3*x", placeholder="npr. (x^2 - 1)/(x - 2)")
    with col_min:
        x_min = st.number_input("x_min", value=-10.0)
    with col_max:
        x_max = st.number_input("x_max", value=10.0)

    if st.button("Analiziraj i nacrtaj grafik", type="primary"):
        try:
            podaci, fig = analiziraj_tok_za_web(funkcija, x_min, x_max)

            levo, desno = st.columns([1.1, 1.2])
            with levo:
                st.subheader(f"Tok funkcije: f(x) = {podaci['izraz']}")
                st.markdown(f"**1. Domen:** `{podaci['domen']}`")
                st.markdown(f"**2. Parnost:** {podaci['parnost']}")
                st.markdown(f"**3. Nule:** `{podaci['nule']}` | **Presek sa y-osom:** `{podaci['y_presek']}`")
                st.markdown(f"**4. Znak:** `f(x) > 0` za `{podaci['pozitivna']}`, `f(x) < 0` za `{podaci['negativna']}`")
                st.markdown(
                    f"**5. Asimptote:** Vertikalne: `{', '.join(podaci['vertikalne'])}` | "
                    f"Horizontalne: `{', '.join(podaci['horizontalne'])}` | "
                    f"Kose: `{', '.join(podaci['kose'])}`"
                )
                st.markdown(f"**6. Prvi izvod:** `f'(x) = {podaci['prvi_izvod']}`")
                st.markdown(f"   - Raste: `{podaci['rast']}` | Opada: `{podaci['opadanje']}`")
                st.markdown(f"**7. Ekstremi:** `{', '.join(podaci['ekstremi'])}`")
                st.markdown(f"**8. Drugi izvod:** `f''(x) = {podaci['drugi_izvod']}`")
                st.markdown(f"   - Konveksna: `{podaci['konveksna']}` | Konkavna: `{podaci['konkavna']}`")
                st.markdown(f"   - Prevojne tačke: `{', '.join(podaci['prevojne'])}`")

            with desno:
                st.subheader("Grafik funkcije")
                st.pyplot(fig)

        except CalculatorError as err:
            st.error(str(err))