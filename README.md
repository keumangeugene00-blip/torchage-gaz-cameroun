# Torchage de gaz au Cameroun, vu par satellite (2012–2025)

Quand on extrait du pétrole, du gaz remonte avec lui. S'il n'est ni vendu ni utilisé, on le brûle à la sortie d'une cheminée : c'est le **torchage**. La flamme est si chaude qu'un satellite la voit la nuit.

**La question :** où brûle-t-on du gaz au Cameroun, combien, et est-ce que cela diminue ?

## Ce que montrent les données

| Question | Réponse |
|---|---|
| Où ? | En mer, dans le bassin du **Rio del Rey** : 98,7 % du gaz brûlé en 2025 |
| Combien ? | **331 millions de m³ en 2025**, contre 782 millions en 2015 (le maximum) |
| Quelle évolution ? | **−58 % en dix ans**, une baisse régulière et statistiquement nette (Mann-Kendall, p < 0,001) |
| Quels sites ? | Trois sites font 47 % du total en 2025 |
| Part mondiale ? | 0,52 % en 2015, 0,20 % en 2025 |

![Volume annuel](figures/1_volume_annuel.png)

![Carte des sites](figures/2_carte_2025.png)

La baisse n'est pas la même partout. Le site `s_3837` est passé de 188 à 16 millions de m³. À l'inverse, `s_3994` a augmenté de 20 millions de m³, et `s_3983`, le plus gros site en 2025, a peu bougé.

![Sites 2015 et 2025](figures/3_sites_2015_2025.png)

## Pourquoi c'est important

Ordres de grandeur pour 2025, à partir d'hypothèses simples :

- **Énergie perdue :** ce gaz aurait pu produire environ **1,4 TWh** d'électricité (10,6 kWh de chaleur par m³, centrale à 40 % de rendement).
- **Climat :** environ **0,85 million de tonnes de CO₂ équivalent** (même rapport que la moyenne mondiale de la Banque mondiale en 2024 : 389 Mt pour 151 milliards de m³).

Les sites encore actifs sont proches les uns des autres. C'est un point à étudier pour récupérer le gaz, mais cette étude ne dit pas si ce serait rentable.

## Méthode

1. Partir du catalogue mondial des sites de torchage détectés par le capteur VIIRS (algorithme Nightfire).
2. Garder les 36 sites du Cameroun et les ranger par zone.
3. Calculer les volumes par année, par zone et par site.
4. Tester la tendance (Mann-Kendall), sans 2012, car le satellite commence en mars.
5. Vérifier que la baisse ne vient pas des nuages : avec les 34 sites observés au moins 20 fois par an, elle reste de −58 %.

## Limites

- Les données ne disent pas **pourquoi** le torchage baisse. Moins de pétrole produit, plus de gaz utilisé ou les deux : il faudrait les chiffres de production pour trancher.
- Les volumes sont des **estimations** faites à partir de la chaleur vue par le satellite, pas des mesures au compteur.
- Les données s'arrêtent en **décembre 2025**. Elles ne permettent pas encore de mesurer l'effet du départ du navire Hilli Episeyo en juillet 2026.
- Les usines de gaz liquéfié et les raffineries ne sont pas comptées.
- Deux satellites ont été ajoutés en 2021 et 2024 : les années récentes sont mieux observées.

## Refaire l'étude

```bash
pip install -r requirements.txt
python 01_preparer_donnees.py chemin/vers/annual_flare_site_records.csv
python 02_analyser.py
```

Le fichier `annual_flare_site_records.csv` se télécharge sur [Zenodo](https://zenodo.org/records/23091822). Les données du Cameroun sont déjà dans `data/` : on peut lancer directement la deuxième commande. Tous les chiffres sont dans [`resultats.txt`](resultats.txt).

## Sources

- Zhizhin, M., Ghosh, T., Gleason, G., Elvidge, C. D., Bazilian, M. (2026). *VIIRS Nightfire upstream gas-flaring volumes, 2012–2025*, version 1.0. Zenodo. doi:10.5281/zenodo.23091822. Licence CC BY-NC 4.0. Les fichiers de `data/` en sont extraits (filtre sur le Cameroun, ajout de la zone et des volumes en millions de m³).
- Banque mondiale (2025). *Global Gas Flaring Tracker Report*.
- Fond de carte : Natural Earth.

**Auteur :** Eugène KEUMANG TCHATAT
