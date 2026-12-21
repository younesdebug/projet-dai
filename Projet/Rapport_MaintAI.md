# MaintAI · Décider d’une inspection et vérifier sa justification
Younes Radouani · EMSI Casablanca · 5IAD Anfa G2 · Projet individuel · Version de préparation

Le dépôt projet-dai porte le nom MaintAI. Cette proposition réutilise les briques du cours et ajoute un parcours reproductible de diagnostic. Le dossier Projet du dépôt ne précisait pas les critères de l’étude initiale. Les objectifs ci-dessous sont donc proposés pour la démonstration. Ils restent à confronter au sujet validé par l’enseignant.

## Architecture

```mermaid
flowchart TD
  A[Technicien] --> B[Streamlit ou client HTTP]
  B --> C[FastAPI · authentification et validation]
  C --> D[Prédiction et explication]
  D --> E[Standardisation et modèle logistique]
  D --> F[Journal des prédictions et dérive]
  C --> G[Question de maintenance]
  G --> H[Recherche filtrée selon le rôle]
  H --> I[Ollama et validation des citations]
  J[Administrateur] --> K[Réindexation du corpus]
  K --> H
```

L’entraînement est séparé des requêtes. Le modèle chargé en mémoire calcule une probabilité puis applique le seuil. Une panne du service de génération de texte ne doit pas empêcher la prédiction. Le technicien décide de l’intervention, aucune commande machine ne part de l’API.

## Critères vérifiés

| Critère de démonstration | Résultat local | Justificatif |
|---|---|---|
| Rappel ≥ 80 % et précision ≥ 35 % | 87,5 % et 50 % | tests/test_comportement.py |
| Réduire le coût face à la règle sans alerte | 348 500 DH au lieu de 1 360 000 DH sur 1 000 relevés | docs/seuils.txt |
| Expliquer deux décisions opposées | 0,28 % sans alerte et 95,53 % avec alerte | essai.txt |
| Refuser une clé absente et une charge invalide | 401 puis 422 | demo_atelier.py |
| Empêcher une réindexation par le technicien | refus vérifié par les tests de droits | tests/test_assistant_api.py |
| Démontrer un service accessible depuis une autre machine | Non vérifié | Déploiement et test distant nécessaires |

Les chemins de code sont relatifs à TP/TP10. Les décisions documentées dans docs/adr sont le choix de morceaux de 150 mots avec recouvrement de 30 (007), la validation des réponses et des citations (008), puis le seuil de coût (009). Voir aussi docs/model_card.md.

## Coût et risques

Sur 50 appels séquentiels par route avec TestClient, la médiane est de 3,37 ms pour la prédiction et de 2,99 ms pour l’explication. Le test inclut la validation HTTP en mémoire et exclut le réseau externe. Ces deux routes n’appellent aucun LLM. Une question utilise un encodage et au plus une génération si des extraits sont retenus. La réindexation dépend du nombre de morceaux. Les ressources CPU, la mémoire et l’électricité restent à chiffrer sur la cible.

Lors de l’essai du TP9, une réponse a confondu vibration et température malgré une citation. La procédure d’origine doit rester accessible. Vérifier les droits avant la recherche, limiter les données journalisées, surveiller la dérive et valider sur des machines réelles. Une alerte sur deux est injustifiée dans la simulation. Le seuil doit tenir compte du nombre de techniciens disponibles.

## Démonstration de huit minutes

| Temps | Manipulation et point à défendre |
|---|---|
| 0–1 min | Ouvrir /health, présenter le rôle du technicien et le coût d’une panne. |
| 1–3 min | À 85 % de charge et 15 000 h, passer de 45 °C et 1 mm/s à 72,5 °C et 6,1 mm/s. Montrer les deux décisions. |
| 3–4 min | Ouvrir /v1/explain. Vérifier la somme avec la base et distinguer contribution et cause. |
| 4–5 min | Comparer les seuils 0,15 et 0,30. Justifier les 74 inspections de plus. |
| 5–6 min | Envoyer 130 % de charge, puis essayer sans clé. Montrer les refus. |
| 6–7 min | Avec Ollama et l’index disponibles, demander la fréquence de vidange de la presse et contrôler la notice citée. |
| 7–8 min | Montrer la fiche, les limites des données simulées et la procédure de retour à la version précédente. |

## Reproduction

Dans une extraction neuve du ZIP, lancer git init à sa racine pour que les tests identifient le workflow. Suivre TP/TP10/README.md, puis lancer python demo_atelier.py depuis TP/TP10. Pour la partie documentaire, télécharger les deux modèles Ollama indiqués dans le README et bâtir l’index avant de démarrer l’API. Configurer des clés distinctes dans .env. Vérifier les conteneurs, le domaine HTTPS et les droits sur la cible avant de communiquer une URL. Communiquer la clé de démonstration par un canal séparé.
