# TP10 · Quand faut-il inspecter une machine ?
Younes Radouani · EMSI Casablanca · 5IAD Anfa G2 · 21 décembre 2026

## 1. Protocole et contrôle
Cette adaptation du TP9 suit le polycopié de la séance 12. L’archive de départ étant chiffrée, la sortie initiale du professeur est indisponible. Le TP9 de référence donne 102 tests réussis. Les 31 cas complémentaires de cette adaptation ont été écrits à partir des exigences du cours. Dernière ligne de la vérification locale sous Python 3.12 avec télémétrie désactivée :

    133 passed, 5 warnings in 17.50s

La conformité à la suite originale, la construction Docker et la publication restent à contrôler.

## 2. Mesurer
L’[hypothèse de départ](docs/previsions_tp10.md) était un seuil inférieur à 0,30 car manquer une panne coûte environ 6,67 fois plus qu’une inspection inutile. Sur 5 000 observations simulées, 4 000 servent à entraîner la régression logistique et 1 000 à comparer les seuils. La séparation est stratifiée, avec une graine de 42. Le classement donne une aire ROC de 0,9444 et une précision moyenne de 0,7596.

La règle p ≥ 0,15 minimise le coût sur la [grille complète](docs/seuils.txt). L’[ADR 009](docs/adr/009-seuil-par-le-cout.md) compare les matrices de confusion. Le rappel passe de 75 % à 87,5 % au prix d’une alerte injustifiée sur deux. La [fiche du modèle](docs/model_card.md) détaille les limites.

## 3. Expliquer
Prévision fondée sur la dispersion des variables et la règle de génération, puis observation après standardisation :

| Variable | Rang prévu | Coefficient absolu | Relevé | Contribution au logit |
|---|---:|---:|---:|---:|
| Vibration | 1 | 2,164 | 6,1 mm/s | +3,125 |
| Température | 2 | 1,370 | 72,5 °C | +1,733 |
| Charge | 3 | 1,248 | 85 % | +1,313 |
| Fonctionnement | 4 | 0,718 | 15 000 h | +0,619 |

Le classement global confirme la prévision. Pour ce relevé, chaque contribution égale le coefficient multiplié par l’écart à la moyenne en unités d’écart type. Avec la base de −3,728, le logit atteint 3,062. La sigmoïde donne 95,53 %, donc une alerte. La vibration pèse le plus dans ce calcul. On peut proposer de vérifier le capteur et le roulement sans conclure à une cause. [Sortie numérique](docs/explication.txt).

## 4. Couverture des tests
Les noms ci-dessous correspondent aux fichiers test_*.py. conftest.py partage les fixtures.

| Niveau | Fichiers |
|---|---|
| Données | data |
| Modèle | train, tracking, evaluation, explain, comportement, model_card |
| API | api, explain_api, security, monitoring, assistant_api |
| Client et interface | cli, client, ui |
| RAG et LLM | rag, llm, answer, securite_rag |
| Livraison | package, docker, ci |

Les tests font varier chaque capteur séparément et permutent les clés du JSON. Ils contrôlent une machine très sollicitée, le rappel minimal de 0,80 et la précision minimale de 0,35. L’API rejette une requête sans clé (401) et une charge de 130 % (422). Les probabilités de predict et explain concordent après arrondi.

## Ticket de sortie
1. En annonçant toujours « aucune panne », on obtient déjà 864 réponses correctes sur 1 000 et on manque les 136 pannes. L’exactitude seule masque ce défaut.
2. Le F1 combine précision et rappel sans intégrer les montants en DH. Son optimum coûte 111 000 DH de plus que celui de l’atelier.
3. Reconstituer le logit vérifie la cohérence numérique de l’explication avec le modèle. La cause physique reste à diagnostiquer.
4. Point à approfondir en soutenance — comment réajuster le seuil si la disponibilité des techniciens varie selon le poste ?
