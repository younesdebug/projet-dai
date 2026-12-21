# Fiche du modèle MaintAI 1.0.0
**Younes Radouani • EMSI Casablanca • 5IAD G2**

## Usage
Classer des relevés de capteurs pour orienter une inspection humaine. La sortie est une estimation de probabilité et une décision d’alerte. Aucune commande automatique de la machine.

## Données et apprentissage
5 000 observations simulées, graine 42, séparation stratifiée de 4 000 exemples pour l’entraînement et 1 000 pour la comparaison. La régression logistique utilise température, vitesse vibratoire, charge et durée cumulée après standardisation sur l’apprentissage seul.

## Résultats sur les 1 000 exemples de comparaison
Seuil utilisé : 0,15. Précision 0,500 et rappel 0,875. AUC ROC 0,944 et précision moyenne 0,760. Sur 238 alertes, 119 sont justifiées. Le modèle manque 17 pannes et identifie 745 négatifs. Le coût simulé est de 348 500 DH, contre 1 360 000 DH si aucune alerte n’est émise. Les deux méthodes ont pourtant 86,4 % d’exactitude.

## Limites
Le choix de seuil réutilise les observations de comparaison conformément à l’exercice. Il faut un jeu indépendant et chronologique pour estimer le résultat futur. Les coûts sont hypothétiques. Vérifier la calibration, la dérive des capteurs et les performances par famille de machines avant tout essai réel. Les contributions décrivent le modèle sans prouver de causalité physique.
