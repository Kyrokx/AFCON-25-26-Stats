import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from utils.preprocessing import *
from core.analysis import Analyser

sns.set_style("whitegrid")

st.set_page_config(page_title="AFCON 2025-26 Stats", layout="wide")
st.title("⚽ AFCON 2025-2026 Dashboard")

# ------------------------
# Charger les données et analyser
# ------------------------
data = preprocess_data("data/afcon_2025_2026_dataset.csv")
analyser = Analyser(data)

# ------------------------
# Stat global stades
# ------------------------
st.subheader("🏟 Statistiques globales sur les stades")
stadium_global = analyser.statium_global_stats()
st.markdown(f"- **Présence moyenne par match :** {stadium_global[0]:.0f}")
st.markdown(f"- **Stade le plus rempli :** {stadium_global[2].values[0]} ({stadium_global[1]} supporters)")
st.markdown(f"- **Stade le moins rempli :** {stadium_global[4].values[0]} ({stadium_global[3]} supporters)")

# ------------------------
# Stats équipe: buts + possession
# ------------------------
st.subheader("📊 Buts marqués et possession moyenne par équipe")
team_stats = analyser.team_stat
teams = list(team_stats.keys())
goals = [team_stats[t]["goals"] for t in teams]
possession = [team_stats[t]["possession_avg"] for t in teams]

fig, ax = plt.subplots(figsize=(14,6))
bars = ax.bar(teams, goals, color=sns.color_palette('viridis', len(teams)))
ax.set_ylabel("Buts marqués")
ax.set_title("Buts marqués et possession moyenne par équipe")

# Ajouter la possession en texte sur chaque barre
for bar, pos in zip(bars, possession):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height()+0.5, f"{pos:.1f}%", ha='center', fontsize=9)

plt.xticks(rotation=75)
st.pyplot(fig)

# ------------------------
# Présence par stade
# ------------------------
st.subheader("🏟 Présence totale par stade")
stadium_attendance = {}
for i in data["Venue"].unique():
    stadium_attendance[i] = int(data["Attendance"][data["Venue"]==i].sum())

fig2, ax2 = plt.subplots(figsize=(14,6))
bars2 = ax2.bar(stadium_attendance.keys(), stadium_attendance.values(), color=sns.color_palette('mako', len(stadium_attendance)))
ax2.set_ylabel("Supporters totaux")
ax2.set_title("Présence totale par stade")
plt.xticks(rotation=45, ha='right')
st.pyplot(fig2)

# ------------------------
# Top 5 meilleurs buteurs
# ------------------------
st.subheader("🏆 Top 5 Meilleurs Buteurs")
top5 = analyser.individual_stats
top5_df = pd.DataFrame(top5).T.rename(columns={"goals":"Buts","avg_minute":"Minute Moyenne"})
st.table(top5_df)
