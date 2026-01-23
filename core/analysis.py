import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from utils.preprocessing import *
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import re
from collections import defaultdict

plt.figure(figsize=(12, 6))
plt.style.use('seaborn-v0_8-whitegrid')

class Analyser:

    def __init__(self, data):
        self.data = data

        
        BASE_DIR = Path(__file__).resolve().parent.parent
        self.VIS_DIR = BASE_DIR / "visualizations"
        self.VIS_DIR.mkdir(exist_ok=True)

        self.stadium_stats()
        self.team_stat = self.team_stats()
        self.individual_stats = self.individual_stats()
        

    """
     Calcul global sur les presences dans les stades
     """
    def statium_global_stats(self):
        attendance_agv = np.mean(self.data["Attendance"])

        attendance_max = np.max(self.data["Attendance"])
        attendance_max_stadium_name = self.data["Venue"][self.data["Attendance"] == np.max(self.data["Attendance"])]


        attendance_min = np.min(self.data["Attendance"])
        attendance_min_stadium_name = self.data["Venue"][self.data["Attendance"] == np.min(self.data["Attendance"])]
        return [attendance_agv, attendance_max, attendance_max_stadium_name, attendance_min, attendance_min_stadium_name]

    def stadium_stats(self):
        stadium_list = []
        stadium_attendance_sum_list = []

        for i in self.data["Venue"]:
            if i not in stadium_list:
                stadium_list.append(str(i))

        for e in range(len(stadium_list)):
            stadium_attendance_sum_list.append(np.sum(self.data["Attendance"][self.data["Venue"] == stadium_list[e]]))

        colors = sns.color_palette('viridis', len(stadium_list))
        plt.title('Nombre presence total par stade au cours de la competition', fontsize=16, fontweight='bold')
        plt.xlabel('Stades', fontsize=12)
        plt.ylabel('Supporters totals', fontsize=12)
        plt.xticks(rotation=45, ha='right')
        plt.bar(stadium_list, stadium_attendance_sum_list, width=1, edgecolor="white", linewidth=0.7, color=colors)
        plt.savefig(
            self.VIS_DIR / "stadium_attendance.png",
            bbox_inches="tight",
            dpi=300
        )
        plt.close()


    """
    ⚠️ | **Ce bout de code a été conçu avec l’aide d’une intelligence artificielle (ChatGPT)**
    """
    def team_stats(self):
        team_stats = {}

        for i in range(len(self.data)):
            team1 = self.data["Team1"][i]
            team2 = self.data["Team2"][i]

            goals1, goals2 = map(int, self.data["Score (Team1 - Team2)"][i].split(" - "))
            pos1 = float(self.data["Team 1 Possession percentage"][i])
            pos2 = float(self.data["Team 2 Possession percentage"][i])

            # Initialisation des équipes
            for team, pos in [(team1, pos1), (team2, pos2)]:
                if team not in team_stats:
                    team_stats[team] = {
                        "goals": 0,
                        "conceded": 0,
                        "matchs": 0,
                        "diff": 0,
                        "possession_total": 0.0  # ajout de la possession
                    }

            # Team1
            team_stats[team1]["goals"] += goals1
            team_stats[team1]["conceded"] += goals2
            team_stats[team1]["diff"] += goals1 - goals2
            team_stats[team1]["matchs"] += 1
            team_stats[team1]["possession_total"] += pos1

            # Team2
            team_stats[team2]["goals"] += goals2
            team_stats[team2]["conceded"] += goals1
            team_stats[team2]["diff"] += goals2 - goals1
            team_stats[team2]["matchs"] += 1
            team_stats[team2]["possession_total"] += pos2

        # Calcul de la possession moyenne
        for team in team_stats:
            team_stats[team]["possession_avg"] = team_stats[team]["possession_total"] / team_stats[team]["matchs"]

        # Affichage
        teams = list(team_stats.keys())
        goals_scored = [team_stats[t]["goals"] for t in teams]
        possession_avg = [team_stats[t]["possession_avg"] for t in teams]

        colors = sns.color_palette('viridis', len(teams))

        plt.figure(figsize=(12,6))
        bars = plt.bar(teams, goals_scored, color=colors)
        plt.xticks(rotation=75)
        plt.ylabel("Buts marqués")
        plt.title("AFCON 2025–2026 — Buts marqués et possession moyenne par équipe")

        # Ajouter la possession moyenne sur le graphique
        for bar, pos in zip(bars, possession_avg):
            plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                    f"{pos:.1f}%", ha='center', fontsize=9)

        plt.tight_layout()
        plt.savefig(
            self.VIS_DIR / "team_stats.png",
            bbox_inches="tight",
            dpi=300
        )
        plt.close()

        return team_stats

        """
        Stats indiduels (Meilleurs buteurs)
        """

    def individual_stats(self):
        results = []

        for team1_goals, team2_goals in zip(self.data["Goal Scorers Team 1"], self.data["Goal Scorers Team 2"]):
            results.extend(split_goals(team1_goals))
            results.extend(split_goals(team2_goals))

        player_stats = defaultdict(lambda: {"goals": 0, "minutes": []})

        for name, minute in results:
            player_stats[name]["goals"] += 1
            player_stats[name]["minutes"].append(int(minute))

        for player in player_stats:
            player_stats[player]["avg_minute"] = sum(player_stats[player]["minutes"]) / len(player_stats[player]["minutes"])

        top5 = dict(sorted(player_stats.items(), key=lambda x: x[1]["goals"], reverse=True)[:5])

        return top5


if __name__ == "__main__":
    data = preprocess_data()
    analyser = Analyser(data)