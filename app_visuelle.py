import streamlit as st
import joblib
import pandas as pd
import plotly.graph_objects as go
from fpdf import FPDF
from datetime import datetime

# --- CONFIGURATION DE LA PAGE ---
st.set_page_config(page_title="IA Maintenance Pro", layout="wide")

# --- FONCTION GÉNÉRATION PDF (SANS WARNINGS) ---
def generer_pdf(temp, vibr, proba, etat):
    pdf = FPDF()
    pdf.add_page()
    
    # Remplacement de 'Arial' par 'helvetica'
    pdf.set_font("helvetica", "B", 16)
    pdf.cell(200, 10, "RAPPORT D'INTERVENTION DE MAINTENANCE", align="C")
    pdf.ln(15) # Remplace ln=True
    
    pdf.set_font("helvetica", "", 12)
    pdf.cell(200, 10, f"Date du releve : {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
    pdf.ln(10)
    pdf.cell(200, 10, f"Statut machine : {etat}")
    pdf.ln(15)
    
    pdf.set_font("helvetica", "B", 12)
    pdf.cell(200, 10, "Donnees des capteurs :")
    pdf.ln(10)
    
    pdf.set_font("helvetica", "", 12)
    pdf.cell(200, 10, f"- Temperature : {temp} C")
    pdf.ln(10)
    pdf.cell(200, 10, f"- Vibration : {vibr} mm/s")
    pdf.ln(10)
    pdf.cell(200, 10, f"- Risque estime par l'IA : {proba*100:.1f}%")
    
    return bytes(pdf.output())

# --- CHARGEMENT DU MODÈLE ---
try:
    model = joblib.load('modele_maintenance.pkl')
except:
    st.error("Modèle introuvable.")
    st.stop()

# --- INTERFACE ---
st.title("🛠️ Dashboard Maintenance IA")

with st.sidebar:
    st.header("Simulation")
    t = st.slider("Température (°C)", 30.0, 90.0, 50.0)
    v = st.slider("Vibration (mm/s)", 0.0, 1.0, 0.2)

entree = pd.DataFrame([[t, v]], columns=['temperature', 'vibration'])
proba = model.predict_proba(entree)[0][1]

col1, col2 = st.columns([1.5, 1])

with col1:
    if proba > 0.5:
        st.error(f"### ⚠️ ALERTE PANNE ({proba*100:.1f}%)")
        pdf_bytes = generer_pdf(t, v, proba, "ALERTE CRITIQUE")
        st.download_button("📥 Télécharger le Rapport PDF", pdf_bytes, "rapport.pdf", "application/pdf")
    else:
        st.success(f"### ✅ SYSTÈME STABLE ({proba*100:.1f}%)")

    # Jauge Plotly (CORRECTION width="stretch")
    fig = go.Figure(go.Indicator(
        mode="gauge+number", value=proba*100,
        gauge={'axis': {'range': [0, 100]},
               'steps': [{'range': [0, 45], 'color': "#2ecc71"},
                         {'range': [45, 75], 'color': "#f1c40f"},
                         {'range': [75, 100], 'color': "#e74c3c"}],
               'bar': {'color': "black"}}
    ))
    st.plotly_chart(fig, width="stretch") # Correction ici

with col2:
    st.subheader("📊 Historique")
    try:
        df_hist = pd.read_csv('data_capteurs.csv')
        # Correction ici aussi
        st.dataframe(df_hist.tail(15), width="stretch") 
    except:
        st.info("Données indisponibles.")