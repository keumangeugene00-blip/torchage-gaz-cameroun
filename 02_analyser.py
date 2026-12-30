"""Étape 2 : où, combien et comment évolue le torchage au Cameroun ?"""
import geopandas as gpd
import matplotlib.pyplot as plt
import pandas as pd
import pymannkendall as mk

d = pd.read_csv("data/sites_cameroun_2012_2025.csv", dtype={"flare_id": str})
monde = pd.read_csv("data/total_monde.csv", index_col="year")["monde_bcm"]

# Hypothèses de conversion (ordres de grandeur)
KG_CO2E_PAR_M3 = 389 / 151     # Banque mondiale : 389 Mt CO2e pour 151 Gm3 en 2024
KWH_PAR_M3 = 10.6              # chaleur d'un m3 de gaz (38 MJ)
RENDEMENT = 0.40               # part transformée en électricité par une centrale

an = d.groupby("year")["volume_mm3"].sum()
zones = d.pivot_table(index="year", columns="zone", values="volume_mm3", aggfunc="sum")
part_monde = an / (monde * 1000) * 100

# Tendance, sans 2012 (année incomplète : le satellite commence en mars)
def tendance(s):
    t = mk.original_test(s)
    return t.slope, t.p, t.trend

pente, p, sens = tendance(an.loc[2013:])
pente15, p15, _ = tendance(an.loc[2015:])

# Contrôle : même calcul sans les sites jamais observés une année donnée
obs = d.groupby("flare_id")["n_clear"].min()
sur = d[d["flare_id"].isin(obs[obs >= 20].index)].groupby("year")["volume_mm3"].sum()

def concentration(annee, k):
    v = d[d.year == annee].nlargest(k, "volume_mm3")["volume_mm3"].sum()
    return v / an[annee] * 100

site = d.pivot(index="flare_id", columns="year", values="volume_mm3")
ecart = (site[2025] - site[2015]).sort_values()

lignes = [
    f"Sites suivis : {d.flare_id.nunique()} ; actifs en 2025 (volume > 0,1 Mm3) : {(site[2025] > .1).sum()}",
    f"Volume 2013 : {an[2013]:.0f} Mm3 ; maximum {an.idxmax()} : {an.max():.0f} Mm3 ; 2025 : {an[2025]:.0f} Mm3",
    f"Baisse {an.idxmax()}-2025 : {(an[2025] / an.max() - 1) * 100:.0f} %",
    f"Pente 2013-2025 : {pente:.1f} Mm3/an (Mann-Kendall p = {p:.4f}, {sens})",
    f"Pente 2015-2025 : {pente15:.1f} Mm3/an (p = {p15:.5f})",
    f"Contrôle, sites toujours bien observés (>= 20 passages clairs/an) : {obs[obs >= 20].size} sites, "
    f"baisse 2015-2025 = {(sur[2025] / sur[2015] - 1) * 100:.0f} %",
    f"Part du Rio del Rey en 2025 : {zones.loc[2025, 'Rio del Rey'] / an[2025] * 100:.1f} %",
    f"Part du Rio del Rey 2012-2025 : {zones['Rio del Rey'].sum() / an.sum() * 100:.1f} %",
    f"Kribi - Sanaga Sud : {zones.loc[2015:, 'Kribi - Sanaga Sud'].round(1).to_dict()}",
    f"Part des 3 plus gros sites : {concentration(2015, 3):.0f} % en 2015, {concentration(2025, 3):.0f} % en 2025",
    f"Part du total mondial : {part_monde[2015]:.2f} % en 2015, {part_monde[2025]:.2f} % en 2025",
    f"Émissions 2025 : environ {an[2025] * KG_CO2E_PAR_M3 / 1000:.2f} Mt CO2e",
    f"Électricité possible avec le gaz brûlé en 2025 : environ {an[2025] * KWH_PAR_M3 * RENDEMENT / 1000:.1f} TWh",
    f"Cumul 2013-2025 : {an.loc[2013:].sum() / 1000:.1f} Gm3",
    "Plus fortes baisses 2015-2025 (Mm3) : " + ", ".join(f"{i} {v:.0f}" for i, v in ecart.head(5).items()),
    "Plus fortes hausses 2015-2025 (Mm3) : " + ", ".join(f"{i} {v:+.0f}" for i, v in ecart.tail(3).items()),
]
open("resultats.txt", "w", encoding="utf-8").write("\n".join(lignes) + "\n")
print("\n".join(lignes))
zones.assign(total=an, part_mondiale_pct=part_monde).round(3).to_csv("data/volumes_par_zone.csv")

BLEU, ORANGE, GRIS = "#1F3864", "#C8551B", "#8A8A8A"
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False})

# Figure 1 : volume annuel
fig, ax = plt.subplots(figsize=(9, 4.6))
ax.bar(an.index, an, color=[GRIS if y == 2012 else BLEU for y in an.index], width=.72)
for y in (an.idxmax(), 2025):
    ax.text(y, an[y] + 10, f"{an[y]:.0f}", ha="center", fontweight="bold")
ax.set_xticks(an.index)
ax.set_ylabel("Millions de m³ de gaz brûlés")
ax.set_title("Le torchage au Cameroun a plus que diminué de moitié depuis 2015", loc="left", fontweight="bold")
fig.text(.01, .01, "2012 (gris) : année estimée, le satellite commence en mars. Données : Zhizhin et al. 2026 (VIIRS Nightfire).", fontsize=8.5, color="#555")
fig.tight_layout(rect=(0, .04, 1, 1)); fig.savefig("figures/1_volume_annuel.png", dpi=160)

# Figure 2 : carte
cote = gpd.read_file("data/pays_voisins.geojson")
c = d[d.year == 2025]
fig, axes = plt.subplots(1, 2, figsize=(11, 5.6), gridspec_kw={"width_ratios": [1, 1.55]})
for ax, (x0, x1, y0, y1) in zip(axes, [(7.9, 10.6, 2.3, 5.0), (8.3, 8.8, 4.08, 4.48)]):
    cote.plot(ax=ax, color="#EFEDE6", edgecolor="#9A9A9A", linewidth=.8)
    ax.set_facecolor("#DDE9F2")
    ax.scatter(c.lon, c.lat, s=c.volume_mm3 * 9 + 6, color=ORANGE, alpha=.65, edgecolor="white", linewidth=.6)
    ax.set(xlim=(x0, x1), ylim=(y0, y1), xlabel="Longitude (°E)", ylabel="Latitude (°N)")
    ax.set_aspect("equal")
axes[0].add_patch(plt.Rectangle((8.3, 4.08), .5, .4, fill=False, color=BLEU, lw=1.6))
axes[0].text(8.86, 4.06, "Rio del Rey", color=BLEU, fontweight="bold", va="top")
axes[0].text(9.97, 2.90, "Kribi", color="#333")
axes[0].text(9.75, 4.05, "Douala", color="#333")
axes[0].set_title("Côte du Cameroun", loc="left")
axes[1].set_title("Zoom sur le Rio del Rey", loc="left")
for v in (5, 25, 60):
    axes[1].scatter([], [], s=v * 9 + 6, color=ORANGE, alpha=.65, edgecolor="white", label=f"{v} Mm³")
axes[1].legend(title="Gaz brûlé en 2025", loc="lower right", frameon=True, labelspacing=1.4, borderpad=1)
fig.suptitle("Presque tout le gaz est brûlé en mer, dans le Rio del Rey", x=.01, ha="left", fontweight="bold")
fig.tight_layout(); fig.savefig("figures/2_carte_2025.png", dpi=160)

# Figure 3 : 2015 contre 2025, site par site
top = site[[2015, 2025]].max(axis=1).nlargest(12).index
t = site.loc[top].sort_values(2025)
fig, ax = plt.subplots(figsize=(9, 5.2))
for i, (_, r) in enumerate(t.iterrows()):
    ax.plot([r[2015], r[2025]], [i, i], color="#C9C9C9", lw=2.5, zorder=1)
ax.scatter(t[2015], range(len(t)), color=GRIS, s=60, label="2015", zorder=2)
ax.scatter(t[2025], range(len(t)), color=ORANGE, s=60, label="2025", zorder=3)
ax.set_yticks(range(len(t)), t.index); ax.legend(frameon=False)
ax.set_xlabel("Millions de m³ brûlés dans l'année")
ax.set_title("La baisse vient surtout de quelques gros sites", loc="left", fontweight="bold")
fig.tight_layout(); fig.savefig("figures/3_sites_2015_2025.png", dpi=160)
