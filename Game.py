import streamlit as st

st.set_page_config(page_title="Würfelspiel", page_icon="🎲", layout="centered")
st.title("🎲 Würfelspiel")

# 1. Spielstand dauerhaft im Sitzungsspeicher merken
if "gestartet" not in st.session_state:
    st.session_state.gestartet = False
    st.session_state.p1 = "Spieler 1"
    st.session_state.p2 = "Spieler 2"
    st.session_state.ziel = 3500
    st.session_state.p1counter = 0
    st.session_state.p2counter = 0
    st.session_state.runde = 1
    st.session_state.rAll = 1
    st.session_state.p1cAll = 0
    st.session_state.p2cAll = 0
    st.session_state.spiel_vorbei = False

# --- ANSICHT 1: Start-Einstellungen ---
if not  st.session_state.gestartet:
    st.subheader("Spiel einrichten")
    p1_input = st.text_input("Name Spieler 1:", value="Marina")
    p2_input = st.text_input("Name Spieler 2:", value="Julian")
    ziel_input = st.number_input("Wie weit spielen wir?", min_value=1, value=3500, step=50)

    if st.button("Spiel starten 🚀", use_container_width=True, type="primary"):
        if p1_input.strip() and p2_input.strip():
            st.session_state.p1 = p1_input.strip()
            st.session_state.p2 = p2_input.strip()
            st.session_state.ziel = int(ziel_input)
            st.session_state.gestartet = True
            st.rerun()
        else:
            st.error("Bitte beide Spielernamen eingeben!")

# --- ANSICHT 2: Laufendes Spiel ---
else:
    # Kopfzeile mit Spielnummer, Runde & Gesamtsiegen
    st.caption(
        f"Spiel #{st.session_state.rAll} | Runde {st.session_state.runde} | "
        f"Ziel: {st.session_state.ziel} Punkte"
    )
    st.info(
        f"🏆 **Gesamtsiege:** {st.session_state.p1}: **{st.session_state.p1cAll}x**  |  "
        f"{st.session_state.p2}: **{st.session_state.p2cAll}x**"
    )

    # Aktuelle Punktestände nebeneinander
    col1, col2 = st.columns(2)
    with col1:
        st.metric(label=st.session_state.p1, value=f"{st.session_state.p1counter} Pkt.")
    with col2:
        st.metric(label=st.session_state.p2, value=f"{st.session_state.p2counter} Pkt.")

    st.divider()

    # Wenn das Spiel noch läuft: Würfe eingeben
    if not st.session_state.spiel_vorbei:
        with st.form("wuerfel_form", clear_on_submit=True):
            x1 = st.number_input(f"Wurf {st.session_state.p1}:", min_value=0, step=1, value=0)
            x2 = st.number_input(f"Wurf {st.session_state.p2}:", min_value=0, step=1, value=0)
            abgesendet = st.form_submit_button("Runde eintragen 🎲", use_container_width=True, type="primary")

        if abgesendet:
            st.session_state.p1counter += int(x1)
            st.session_state.p2counter += int(x2)

            # Prüfen, ob jemand das Ziel erreicht hat
            if st.session_state.p1counter >= st.session_state.ziel or st.session_state.p2counter >= st.session_state.ziel:
                st.session_state.spiel_vorbei = True
                if st.session_state.p1counter >= st.session_state.ziel:
                    st.session_state.p1cAll += 1
                if st.session_state.p2counter >= st.session_state.ziel:
                    st.session_state.p2cAll += 1
            else:
                st.session_state.runde += 1

            st.rerun()

    # Wenn jemand gewonnen hat: Siegesmeldung & Neustart-Button
    else:
        if st.session_state.p1counter >= st.session_state.ziel and st.session_state.p2counter >= st.session_state.ziel:
            st.success(f"🤝 Unentschieden! Beide haben mindestens {st.session_state.ziel} Punkte erreicht!")
        elif st.session_state.p1counter >= st.session_state.ziel:
            st.success(f"🎉 **{st.session_state.p1}** gewinnt ({st.session_state.p1cAll}x)!")
        else:
            st.success(f"🎉 **{st.session_state.p2}** gewinnt ({st.session_state.p2cAll}x)!")

        if st.button("Nächstes Spiel starten 🔄", use_container_width=True, type="primary"):
            st.session_state.p1counter = 0
            st.session_state.p2counter = 0
            st.session_state.runde = 1
            st.session_state.rAll += 1
            st.session_state.spiel_vorbei = False
            st.rerun()

    # Optionaler Reset ganz unten
    if st.button("Namen / Ziel ändern", use_container_width=True):
        st.session_state.gestartet = False
        st.session_state.p1counter = 0
        st.session_state.p2counter = 0
        st.session_state.runde = 1
        st.session_state.rAll = 1
        st.session_state.p1cAll = 0
        st.session_state.p2cAll = 0
        st.session_state.spiel_vorbei = False
        st.rerun()