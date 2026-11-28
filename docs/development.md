# Développement de Lab Toolkit

## 1. Prérequis

- Python compatible avec la version déclarée dans `pyproject.toml`.
- pipx.
- Git.

Un accès au dépôt Git de Lab Toolkit est également nécessaire pour installer ou mettre à jour le paquet.

## 2. Organisation du projet

```text
lab-toolkit/
├── src/
│   └── lab_toolkit/
│       ├── cli/
│       │   ├── main.py
│       │   └── commands/
│       │       └── deployment.py
│       ├── decorators/
│       │   └── cli.py
│       ├── deployment/
│       │   ├── constants/
│       │   ├── pipeline/
│       │   ├── config.py
│       │   ├── git.py
│       │   ├── paths.py
│       │   ├── validation.py
│       │   └── configuration.py
│       └── exceptions/
├── tests/
│   ├── cli/
│   └── deployment/
├── docs/
│   ├── architecture.md
│   ├── commands.md
│   ├── development.md
│   └── deployment-workflow.md
├── pyproject.toml
├── README.md
└── .gitignore
```

Cette organisation sépare les responsabilités :

- `cli/` : définition des commandes et gestion des arguments.
- `decorators/` : gestion commune des erreurs et des retours de commandes.
- `deployment/` : logique métier liée à la configuration de déploiement.
- `deployment/constants/` : constantes utilisées par le module de déploiement.
- `deployment/pipeline/` : enchaînement des opérations des commandes.
- `exceptions/` : exceptions propres à Lab Toolkit.
- `tests/` : tests unitaires et fonctionnels.
- `docs/` : documentation du projet.

## 3. Installation pour le développement

Depuis la racine du dépôt :

```bash
pipx install --editable .
```

L'option `--editable` permet de développer le paquet tout en utilisant la commande installée par pipx.

Après une modification du code, les changements sont disponibles sans réinstaller le paquet.

Pour vérifier l'installation :

```bash
lab-toolkit --version
```

## 4. Tests

Les tests doivent couvrir les principales fonctionnalités du projet :

- Lecture et écriture des fichiers de configuration.
- Création des fichiers sans écrasement des fichiers existants.
- Détection et vérification des branches Git.
- Calcul des chemins de déploiement.
- Validation des paramètres.
- Gestion des erreurs.
- Fonctionnement des pipelines.
- Codes de sortie et comportement des commandes CLI.

Les tests ne doivent jamais modifier les fichiers réels d'un dépôt de laboratoire.

Utiliser des répertoires temporaires et des dépôts Git de test.

Exécuter les tests depuis la racine du projet :

```bash
pytest
```

## 5. Distribution et installation

Lab Toolkit est distribué exclusivement depuis son dépôt Git. Aucune publication sur un registre Python n'est prévue.

Installation depuis le dépôt :

```bash
pipx install git+https://<url-du-depot-git>/lab-toolkit.git
```

Pour mettre à jour une installation existante :

```bash
pipx upgrade lab-toolkit
```

Pour installer une version ou une branche particulière, il est possible de préciser une référence Git :

```bash
pipx install git+https://<url-du-depot-git>/lab-toolkit.git@<branche-ou-tag>
```

L'accès au dépôt Git est nécessaire pour installer ou mettre à jour l'outil.

## 6. Intégration continue (CI)

La CI doit installer Lab Toolkit depuis son dépôt Git dans un environnement pipx temporaire.

Les répertoires `PIPX_HOME` et `PIPX_BIN_DIR` doivent être isolés dans l'espace temporaire du runner.

La version installée doit être déterminée afin de garantir la reproductibilité des vérifications.

Les étapes de CI peuvent notamment exécuter :

```bash
lab-toolkit deployment validate
```

Après les vérifications, l'environnement temporaire doit être supprimé, même si une étape échoue.

## 7. Déploiement continu (CD)

La phase CD ne doit pas installer Lab Toolkit.

Elle ne doit pas dépendre de son code, de son environnement Python ou de ses commandes.

Elle utilise uniquement les paramètres de déploiement déjà validés et les outils nécessaires au déploiement.

## 8. Règles de développement

- Ajouter un test pour chaque nouvelle fonctionnalité importante.
- Préserver la compatibilité de la CLI autant que possible.
- Documenter chaque nouvelle commande.
- Ne pas introduire de dépendance propre à un seul laboratoire dans le cœur de l'outil.
- Séparer la logique métier de la gestion des arguments CLI.
- Centraliser les constantes et les valeurs par défaut.
- Garder les modifications de configuration explicites et contrôlées.
- Ne jamais écraser silencieusement un fichier de configuration existant.
- Utiliser les exceptions propres à Lab Toolkit pour signaler les erreurs métier.

## 9. Ajout d'une commande

Toute nouvelle commande doit respecter l'organisation existante :

1. Définir la commande dans `cli/commands/`.
2. Implémenter sa logique métier dans `deployment/` ou dans le module concerné.
3. Placer l'enchaînement des opérations dans un pipeline lorsque nécessaire.
4. Utiliser les exceptions adaptées pour gérer les erreurs.
5. Ajouter les tests correspondants.
6. Mettre à jour `docs/commands.md` et le README si nécessaire.
