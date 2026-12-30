"""Étape 1 : extraire les sites de torchage du Cameroun.

Source : Zhizhin et al. (2026), VIIRS Nightfire upstream gas-flaring volumes,
2012-2025, Zenodo, doi:10.5281/zenodo.23091822 (licence CC BY-NC 4.0).
Télécharger annual_flare_site_records.csv sur Zenodo, puis lancer :

    python 01_preparer_donnees.py chemin/vers/annual_flare_site_records.csv
"""
import sys
import pandas as pd


def zone(lat, lon):
    """Range un site dans une zone, à partir de ses coordonnées."""
    if 8.1 <= lon <= 9.1 and 4.1 <= lat <= 4.95:
        return "Rio del Rey"
    if 9.2 <= lon <= 10.15 and 2.55 <= lat <= 3.95:
        return "Kribi - Sanaga Sud"
    return "Autres"


brut = pd.read_csv(sys.argv[1], dtype={"flare_id": str})
cmr = brut[brut["country_iso"] == "CMR"].copy()
cmr["zone"] = [zone(a, o) for a, o in zip(cmr["lat"], cmr["lon"])]
cmr["volume_mm3"] = cmr["bcm"] * 1000  # milliards -> millions de m3
cmr.to_csv("data/sites_cameroun_2012_2025.csv", index=False)

monde = brut.groupby("year")["bcm"].sum().rename("monde_bcm")
monde.to_csv("data/total_monde.csv")
print(cmr["flare_id"].nunique(), "sites,", len(cmr), "lignes")
