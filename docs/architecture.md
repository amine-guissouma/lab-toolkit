# Architecture de Lab Toolkit

## 1. Rôle du projet

Lab Toolkit est un outil de développement commun aux différents dépôts du laboratoire.

Il centralise les opérations qui doivent respecter les mêmes conventions, sans avoir à recopier des scripts Bash dans chaque dépôt.

Il est installé indépendamment des projets avec `pipx` et expose une interface en ligne de commande.

## 2. Répartition des responsabilités

### Poste de travail

Lab Toolkit est installé de manière permanente avec pipx.

Il permet notamment de :

- vérifier les paramètres de déploiement ;
- contrôler les conventions de nommage ;
- détecter les incohérences entre une branche et sa configuration ;
- proposer la génération ou la modification de configurations ;
- appliquer les modifications uniquement après une action explicite du développeur.

### Pre-commit

Le hook pre-commit utilise la commande installée localement.

Il lance les vérifications nécessaires avant la création d'un commit.

Il ne doit pas modifier automatiquement les fichiers du projet.

### CI

La CI installe temporairement Lab Toolkit avec pipx dans un environnement isolé.

Elle utilise l'outil pour vérifier les paramètres de déploiement et les conventions du projet.

L'environnement temporaire est nettoyé à la fin du job, y compris en cas d'échec.

L'installation doit utiliser une version déterminée de Lab Toolkit afin de garantir la reproductibilité des vérifications.

### CD

La phase CD ne dépend pas de Lab Toolkit.

Elle ne l'installe pas et ne l'exécute pas.

Elle utilise les paramètres du projet, préalablement contrôlés par la CI, pour effectuer le déploiement.

## 3. Configuration des projets

Chaque dépôt conserve ses propres fichiers de configuration.

Exemple :

```text
lab-front-react/
├── deployment.json
├── .pre-commit-config.yaml
└── src/
```

Lab Toolkit lit la configuration du dépôt courant.

Il ne doit pas centraliser les paramètres spécifiques aux différents projets dans son installation globale.

## 4. Principales responsabilités fonctionnelles

### Validation

- Lecture de la configuration.
- Détection de la branche courante.
- Vérification de la cohérence entre branche et configuration.
- Vérification des chemins et conventions de nommage.
- Retour d'un résultat exploitable par le terminal, pre-commit et GitHub Actions.

### Configuration

- Détection du contexte Git.
- Calcul des paramètres attendus.
- Présentation des modifications proposées.
- Application après confirmation explicite.

### Journalisation

- Messages homogènes.
- Niveaux de journalisation.
- Codes d'erreur stables.
- Messages adaptés au terminal et à GitHub Actions.

## 5. Principes de conception

- Lab Toolkit ne contient pas le code métier des laboratoires.
- Les projets restent autonomes.
- Les paramètres spécifiques restent dans les dépôts concernés.
- Les commandes de validation ne modifient aucun fichier.
- Les commandes de modification nécessitent une action explicite.
- La CI et le poste de travail doivent obtenir les mêmes résultats pour un même contexte et une même configuration.
- Le CD reste indépendant de Lab Toolkit.
