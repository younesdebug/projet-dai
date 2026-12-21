# ADR 009 · Déclencher une inspection à partir de 15 %

Décision retenue pour la simulation du 21 décembre 2026. L’atelier perd 10 000 DH par panne manquée et 1 500 DH par fausse alerte. Les décisions correctes ont un coût nul dans ce modèle.

| Politique | VP | FP | VN | FN | Précision | Rappel | F1 | Coût en DH |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Aucune alerte | 0 | 0 | 864 | 136 | 0 | 0 | 0 | 1 360 000 |
| Ancien seuil 0,30 | 102 | 62 | 802 | 34 | 0,622 | 0,750 | 0,680 | 433 000 |
| F1 maximal à 0,35 | 98 | 53 | 811 | 38 | 0,649 | 0,721 | 0,683 | 459 500 |
| Coût minimal à 0,15 | 119 | 119 | 745 | 17 | 0,500 | 0,875 | 0,636 | 348 500 |

Avec une probabilité calibrée p, on compare 10 000 p à 1 500 (1 − p). Le point d’équilibre est 1 500 / 11 500, soit 0,1304. La grille empirique de 19 seuils donne 0,15. À coût égal, le seuil le plus élevé limite la charge.

Sur 1 000 relevés, passer de 0,30 à 0,15 ajoute 74 inspections. Les 17 pannes supplémentaires détectées évitent 170 000 DH de pertes et les 57 fausses alertes supplémentaires coûtent 85 500 DH. Le gain net simulé atteint 84 500 DH. Vérifier la capacité de traitement des 238 alertes et réestimer les coûts sur un échantillon indépendant avant adoption.
