import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium

# 1. Configuration de la page en mode très large (Wide)
st.set_page_config(page_title="CartoChad | Webmapping PNPE", layout="wide")

# Style CSS personnalisé pour maximiser l'espace et moderniser le design
st.markdown("""
    <style>
    /* Supprimer les marges inutiles en haut de la page pour agrandir la carte */
    .block-container {
        padding-top: 1.5rem !important;
        padding-bottom: 0rem !important;
        padding-left: 3rem !important;
        padding-right: 3rem !important;
    }
    .main-header {
        background: linear-gradient(135deg, #1e3d59 0%, #17b978 100%);
        padding: 20px;
        border-radius: 12px;
        margin-bottom: 20px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.08);
    }
    .main-title {
        color: white;
        text-align: center;
        margin: 0;
        font-family: Arial, sans-serif;
        font-weight: bold;
        font-size: 26px;
    }
    .main-subtitle {
        color: #ffc13b;
        text-align: center;
        margin: 5px 0 0 0;
        font-size: 14px;
        font-weight: bold;
        letter-spacing: 1px;
    }
    .legend-item {
        display: flex;
        align-items: center;
        margin-bottom: 8px;
        font-size: 14px;
    }
    .legend-color {
        width: 16px;
        height: 16px;
        border-radius: 50%;
        margin-right: 10px;
        display: inline-block;
    }
    </style>
""", unsafe_allow_html=True)

# Affichage du bandeau supérieur
st.markdown("""
    <div class="main-header">
        <h1 class="main-title">🇹🇩 Plateforme Intégrée de Webmapping — CartoChad</h1>
        <p class="main-subtitle">PILOTAGE CARTOGRAPHIQUE DE LA POLITIQUE NATIONALE DE PROTECTION DE L'ENFANT</p>
    </div>
""", unsafe_allow_html=True)

# 2. Base de données massive (30 localisations simulées entre N'Djamena et la Province du Lac)
data = pd.DataFrame([
    # --- PROVINCE DE N'DJAMENA (15 points) ---
    {"nom": "Jardin d'enfants Public - 4ème Arrondissement", "type": "Petite Enfance", "lat": 12.1325, "lon": 15.0610, "statut": "Public", "capacite": 150, "province": "N'Djamena"},
    {"nom": "Crèche et Garderie Privée 'Les Chérubins'", "type": "Petite Enfance", "lat": 12.1140, "lon": 15.0420, "statut": "Privé", "capacite": 60, "province": "N'Djamena"},
    {"nom": "Siège National - Association ASTOC", "type": "Acteur Protection", "lat": 12.1215, "lon": 15.0512, "statut": "Association Locale", "capacite": 200, "province": "N'Djamena"},
    {"nom": "Maison de la Citoyenneté (Espace Éducatif)", "type": "Petite Enfance", "lat": 12.1280, "lon": 15.0580, "statut": "Communautaire", "capacite": 120, "province": "N'Djamena"},
    {"nom": "École Maternelle de Dembé", "type": "Petite Enfance", "lat": 12.1105, "lon": 15.0712, "statut": "Public", "capacite": 180, "province": "N'Djamena"},
    {"nom": "Garderie Communautaire de Chagoua", "type": "Petite Enfance", "lat": 12.0985, "lon": 15.0680, "statut": "Communautaire", "capacite": 85, "province": "N'Djamena"},
    {"nom": "Centre de Protection de l'Enfance - Diguel", "type": "Acteur Protection", "lat": 12.1480, "lon": 15.0850, "statut": "Public", "capacite": 250, "province": "N'Djamena"},
    {"nom": "ONG Humanité & Protection - Farcha", "type": "Acteur Protection", "lat": 12.1250, "lon": 15.0120, "statut": "ONG Nationale", "capacite": 140, "province": "N'Djamena"},
    {"nom": "Antenne Protection Sociale - Sabangali", "type": "Acteur Protection", "lat": 12.1060, "lon": 15.0380, "statut": "Ministère", "capacite": 90, "province": "N'Djamena"},
    {"nom": "Jardin d'enfants Privé 'Le Petit Poucet' (Amdjarass)", "type": "Petite Enfance", "lat": 12.1420, "lon": 15.0490, "statut": "Privé", "capacite": 75, "province": "N'Djamena"},
    {"nom": "Espace Ami des Enfants - Gassi", "type": "Acteur Protection", "lat": 12.0850, "lon": 15.1150, "statut": "ONG Internationale", "capacite": 320, "province": "N'Djamena"},
    {"nom": "Crèche Municipale - Habena", "type": "Petite Enfance", "lat": 12.0910, "lon": 15.0820, "statut": "Public", "capacite": 110, "province": "N'Djamena"},
    {"nom": "Centre d'Écoute pour Mineurs - Walia", "type": "Acteur Protection", "lat": 12.0540, "lon": 15.0920, "statut": "Association Locale", "capacite": 130, "province": "N'Djamena"},
    {"nom": "Maternelle Sacré-Cœur - Ndjari", "type": "Petite Enfance", "lat": 12.1390, "lon": 15.0990, "statut": "Privé", "capacite": 95, "province": "N'Djamena"},
    {"nom": "Complexe Éducatif d'Appui à la Petite Enfance (Moursal)", "type": "Petite Enfance", "lat": 12.1020, "lon": 15.0510, "statut": "Privé", "capacite": 140, "province": "N'Djamena"},

    # --- PROVINCE DU LAC (15 points) ---
    {"nom": "Espace d'Apprentissage et d'Épanouissement de Bol", "type": "Petite Enfance", "lat": 13.4582, "lon": 14.7145, "statut": "Communautaire", "capacite": 95, "province": "Lac"},
    {"nom": "Garderie d'Enfants de Liwa", "type": "Petite Enfance", "lat": 13.6541, "lon": 14.5822, "statut": "Public", "capacite": 40, "province": "Lac"},
    {"nom": "Centre d'Appui Communautaire de Bagasola", "type": "Acteur Protection", "lat": 13.1842, "lon": 15.2833, "statut": "ONG Internationale", "capacite": 250, "province": "Lac"},
    {"nom": "Espace Ami des Enfants - Baga Sola", "type": "Acteur Protection", "lat": 13.1920, "lon": 15.2910, "statut": "ONG Nationale", "capacite": 180, "province": "Lac"},
    {"nom": "École Maternelle Communautaire - Kangalam", "type": "Petite Enfance", "lat": 13.1520, "lon": 14.4120, "statut": "Communautaire", "capacite": 70, "province": "Lac"},
    {"nom": "Unité de Protection de l'Enfance - Bol Centre", "type": "Acteur Protection", "lat": 13.4620, "lon": 14.7210, "statut": "Ministère", "capacite": 100, "province": "Lac"},
    {"nom": "Foyer Relais pour Enfants Vulnérables - Ngouri", "type": "Acteur Protection", "lat": 13.6330, "lon": 15.3830, "statut": "Association Locale", "capacite": 110, "province": "Lac"},
    {"nom": "Espace Petite Enfance - Ngouri Est", "type": "Petite Enfance", "lat": 13.6210, "lon": 15.3950, "statut": "Public", "capacite": 65, "province": "Lac"},
    {"nom": "Garderie Mobile de Kouloudia", "type": "Petite Enfance", "lat": 13.3850, "lon": 14.4950, "statut": "Communautaire", "capacite": 50, "province": "Lac"},
    {"nom": "Centre d'Éducation Maternelle d'Issei", "type": "Petite Enfance", "lat": 13.5500, "lon": 14.9200, "statut": "Public", "capacite": 80, "province": "Lac"},
    {"nom": "Base Urgence Protection Enfance (Matafo)", "type": "Acteur Protection", "lat": 13.1120, "lon": 14.2850, "statut": "ONG Internationale", "capacite": 300, "province": "Lac"},
    {"nom": "Espace Récréatif et Éducatif - Dabantchali", "type": "Petite Enfance", "lat": 13.2540, "lon": 14.8120, "statut": "Communautaire", "capacite": 90, "province": "Lac"},
    {"nom": "Antenne Croix-Rouge Protection Enfance (Bol)", "type": "Acteur Protection", "lat": 13.4450, "lon": 14.7010, "statut": "ONG Internationale", "capacite": 150, "province": "Lac"},
    {"nom": "Jardin d'enfants de Doum Doum", "type": "Petite Enfance", "lat": 13.4830, "lon": 15.1830, "statut": "Public", "capacite": 75, "province": "Lac"},
    {"nom": "Centre de Transit pour Enfants - Baga Sola Périphérie", "type": "Acteur Protection", "lat": 13.2100, "lon": 15.3120, "statut": "ONG Nationale", "capacite": 120, "province": "Lac"}
])

# 3. Barre latérale de contrôle
st.sidebar.markdown("### 🗺️ Fond de Carte")
fond_carte = st.sidebar.radio(
    "Choisir le type de visualisation :",
    options=["Image Satellite (Esri World Imagery)", "Plan de rue (OpenStreetMap)"]
)

st.sidebar.markdown("---")
st.sidebar.markdown("### 🔍 Filtres de Recherche")
province_choisie = st.sidebar.multiselect("Sélectionner la Province", options=data["province"].unique(), default=data["province"].unique())
type_choisi = st.sidebar.multiselect("Type d'entité", options=data["type"].unique(), default=data["type"].unique())

donnees_filtrees = data[(data["province"].isin(province_choisie)) & (data["type"].isin(type_choisi))]

st.sidebar.markdown("---")
st.sidebar.markdown("### 📌 Légende de la carte")
st.sidebar.markdown("""
    <div class="legend-item">
        <span class="legend-color" style="background-color: #3182bd;"></span>
        <span><b>Bleu :</b> Petite Enfance ({})</span>
    </div>
    <div class="legend-item">
        <span class="legend-color" style="background-color: #de2d26;"></span>
        <span><b>Rouge :</b> Acteurs de Protection ({})</span>
    </div>
""".format(
    len(donnees_filtrees[donnees_filtrees["type"]=="Petite Enfance"]),
    len(donnees_filtrees[donnees_filtrees["type"]=="Acteur Protection"])
), unsafe_allow_html=True)

# 4. Ajustement de l'affichage : La carte occupe une place géante (Ratio 5/1)
col_carte, col_stats = st.columns([5.5, 1.2])

# Détermination du centrage de la carte
if not donnees_filtrees.empty:
    centre_lat = donnees_filtrees["lat"].mean()
    centre_lon = donnees_filtrees["lon"].mean()
    # Si les deux provinces sont cochées, on dézoome pour englober N'Djamena et le Lac
    zoom_initial = 7 if len(province_choisie) > 1 else (12 if "N'Djamena" in province_choisie else 9)
else:
    centre_lat, centre_lon, zoom_initial = 12.8, 14.9, 6

# Application du fond de carte
if fond_carte == "Image Satellite (Esri World Imagery)":
    m = folium.Map(
        location=[centre_lat, centre_lon], 
        zoom_start=zoom_initial,
        tiles="https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}",
        attr="Esri World Imagery"
    )
else:
    m = folium.Map(location=[centre_lat, centre_lon], zoom_start=zoom_initial, tiles="OpenStreetMap")

# Ajout en masse des marqueurs
for _, ligne in donnees_filtrees.iterrows():
    couleur = "blue" if ligne["type"] == "Petite Enfance" else "red"
    icone = "baby-carriage" if ligne["type"] == "Petite Enfance" else "shield-halved"
    
    html_popup = f"""
    <div style="font-family:Arial, sans-serif; width:200px;">
        <h5 style="color:#1e3d59;margin:0 0 5px 0;font-weight:bold;">{ligne['nom']}</h5>
        <hr style="border:0;border-top:1px solid #eee;margin:5px 0;">
        <b>Catégorie :</b> {ligne['type']}<br>
        <b>Statut :</b> {ligne['statut']}<br>
        <b>Capacité :</b> <span style="color:green;font-weight:bold;">{ligne['capacite']} places</span><br>
        <b>Région :</b> {ligne['province']}
    </div>
    """
    
    folium.Marker(
        location=[ligne["lat"], ligne["lon"]],
        popup=folium.Popup(html_popup, max_width=250),
        tooltip=ligne["nom"],
        icon=folium.Icon(color=couleur, icon=icone, prefix="fa")
    ).add_to(m)

# Rendu de la carte élargie (Largeur maximale augmentée à 1100px et hauteur à 650px)
with col_carte:
    st_folium(m, width=1100, height=650, returned_objects=[])

# Rendu des statistiques de l'analyse territoriale
with col_stats:
    st.markdown("### 📊 Analyse")
    
    st.metric(label="Total Entités", value=len(donnees_filtrees))
    
    capacite_totale = donnees_filtrees["capacite"].sum() if not donnees_filtrees.empty else 0
    st.metric(label="Capacité Globale", value=f"{capacite_totale} enf.")
    
    st.markdown("---")
    st.markdown("**Aperçu Rapide :**")
    if "N'Djamena" in province_choisie:
        st.caption("📍 Densité urbaine forte sur les 10 arrondissements de N'Djamena.")
    if "Lac" in province_choisie:
        st.caption("🌊 Couverture des zones insulaires et transfrontalières du Lac Tchad.")