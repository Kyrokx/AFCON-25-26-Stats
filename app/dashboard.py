import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import sys
import os


sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from utils.preprocessing import *
from core.analysis import Analyser
from utils.stuff import get_flag


folder = Path("visualizations")


sns.set_style("whitegrid")

st.set_page_config(page_title="AFCON 2025-26 Stats", layout="wide")
st.title("⚽ | Can 2026 Stats Dashboard")

st.balloons()
st.snow()

# Charger les données et analyser
data = preprocess_data()
analyser = Analyser(data)

st.warning(icon="⚠️", body=" |Il est possible que certaines statistiques soient incomplètes ou incorrectes en raison de données manquantes ou erronées dans le dataset original.")
st.divider()

# Stat global sur stades

st.subheader("🌟 | Statistiques globales sur les stades")
stadium_global = analyser.statium_global_stats()
st.markdown(f"- **Présence moyenne par match :** {stadium_global[0]:.0f} supporters")
st.markdown(f"- **Stade le plus rempli :** **{stadium_global[2].values[0]}** ({stadium_global[1]} supporters)")
st.markdown(f"- **Stade le moins rempli :** **{stadium_global[4].values[0]}** ({stadium_global[3]} supporters)")

st.divider()

st.info(icon="🏟️",body=" | Présence totale par stade durant la compétition")
if folder.is_dir():
    st.image("visualizations/stadium_attendance.png", use_column_width=True)
else:
    pass

st.divider()

# Statistiques par équipe
st.subheader("🌟 | Statistiques globale sur les équipes")
teams = list(analyser.team_stat.items())

for row in range(0, len(teams), 3):
    cols = st.columns(3) 
    for col, (team, stats) in zip(cols, teams[row:row+3]):
        with col:
            with st.expander(f"{get_flag(team)} | {team}"):

                c1, c2, c3, c4 = st.columns(4)

                with c1:
                    st.markdown("### ⚽ Attaque")
                    st.metric("_Buts marqués_", stats["goals"])
                    st.metric("_Différence_", stats["diff"])

                with c2:
                    st.markdown("### 🛡️ Défense")
                    st.metric("_Buts encaissés_", stats["conceded"])
                    st.metric("_Matchs joués_", stats["matchs"])

                with c3:
                    st.markdown("### 📊 Possession")
                    st.metric("_Possession totale_", f"{stats['possession_total']:.1f}")
                    st.metric("_Possession moyenne_", f"{stats['possession_avg']:.2f} %")

                with c4:
                    st.markdown("### 🧮 Ratio")
                    st.metric("_Buts / Match_", f"{stats['goals'] / stats['matchs']:.2f}")
                    st.metric("_Encaissés / Match_", f"{stats['conceded'] / stats['matchs']:.2f}")
st.divider()
st.info(icon="⚽",body=" | Statistiques par équipe (But & Possession moyenne)")
if folder.is_dir():
    st.image("visualizations/team_stats.png", use_column_width=True)
else:
    pass

st.divider()

st.subheader("🏆 | Top 5 Meilleurs Buteurs")

top5 = analyser.individual_stats

top5_df = pd.DataFrame(top5).T.rename(
    columns={"goals": "Buts", "avg_minute": "But marque en moyenne a la"}
)

top5_df["Matches"] = top5_df["minutes"].apply(len)

st.dataframe(
    top5_df[["Buts", "But marque en moyenne a la"]]
    .style.format({"But marque en moyenne a la": "{:.1f}' "})
    .set_properties(**{"text-align": "center"})
)