# Classification des émotions faciales à partir d’images  
## Détection des émotions *Happy* et *Angry* par apprentissage profond

## 📌 Contexte du projet
Ce projet a été réalisé dans un **cadre académique**, avec pour objectif d’explorer les techniques de **vision par ordinateur** et d’**apprentissage profond** appliquées à la reconnaissance des émotions faciales.

La reconnaissance automatique des émotions constitue un domaine clé de l’intelligence artificielle, avec des applications potentielles dans l’interaction homme-machine, l’éducation, la psychologie et la surveillance intelligente.

## 🎯 Objectif
L’objectif principal de ce travail est de **concevoir un modèle de classification des émotions faciales** capable de distinguer deux états émotionnels :
- **Happy**
- **Angry**

Le projet vise à analyser l’efficacité des **modèles pré-entraînés** dans un contexte de données limitées, à travers une approche de **fine-tuning**.

## 📷 Collecte des données
Dans un premier temps, nous avons constitué notre propre jeu de données.

La collecte des images a été réalisée par :
- le **filming** de nos camarades,
- des **aînés académiques**,
- et des **cadets académiques**.

Pour chaque personne, environ **10 images** ont été collectées :
- **5 images** avec une expression faciale *happy*,
- **5 images** avec une expression faciale *angry*.

Cette approche a permis de constituer un jeu de données équilibré, tout en respectant un cadre académique et expérimental.

## 🧠 Modèles utilisés
Plusieurs **modèles pré-entraînés** de vision par ordinateur ont été évalués dans le cadre de ce projet.

Après différentes expérimentations et comparaisons, le modèle qui a fourni les **meilleurs résultats en termes de performance et d’efficacité** est :

- **EfficientNet-B0**

Les raisons de ce choix incluent :
- un excellent compromis entre performance et complexité,
- une bonne capacité de généralisation,
- une efficacité computationnelle adaptée aux ressources limitées,
- de très bons résultats après fine-tuning sur notre jeu de données.

## ⚙️ Méthodologie
Le travail présenté dans ce projet comprend les étapes suivantes :
1. Collecte et organisation des images  
2. Prétraitement des données (redimensionnement, normalisation, augmentation)  
3. Sélection de plusieurs modèles pré-entraînés  
4. Fine-tuning des modèles sur le jeu de données émotionnel  
5. Évaluation et comparaison des performances  
6. Sélection du modèle final (EfficientNet-B0)


---


**Type de projet :** Projet académique  
**Domaine :** Vision par ordinateur & Apprentissage profond
