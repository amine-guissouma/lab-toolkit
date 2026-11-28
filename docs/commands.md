# Commandes Lab Toolkit

Cette documentation présente les commandes disponibles dans Lab Toolkit pour gérer la configuration de déploiement des dépôts des laboratoires.

Les commandes sont conçues pour avoir un comportement explicite et distinguer clairement l'initialisation, la validation, la visualisation et l'application des configurations.

## 1. Informations générales

Afficher la version installée :

```bash
lab-toolkit --version
```

Afficher l'aide générale :

```bash
lab-toolkit --help
```

Afficher l'aide des commandes de déploiement :

```bash
lab-toolkit deployment --help
```

## 2. Initialisation de la configuration

```bash
lab-toolkit deployment init
```

Cette commande initialise les fichiers nécessaires à la configuration du déploiement.

Fichiers concernés :

- `deployment.json`
- `deployment_expected.json`

**Conditions et comportement :**

- La commande doit être exécutée sur la branche locale `socle`.
- Si la branche locale `socle` n'existe pas, la commande indique comment la créer.
- Si la commande est exécutée sur une autre branche, elle indique comment basculer sur `socle`.
- Les fichiers manquants sont créés avec les valeurs par défaut.
- Les fichiers existants ne sont jamais écrasés.
- Si les deux fichiers existent déjà, aucune modification n'est effectuée.

Le fichier `deployment_expected.json` contient initialement un chemin par défaut :

```json
{
    "expectedRemoteDir": "/var/www/labs/un-configured"
}
```

Ce chemin doit être remplacé manuellement par le véritable répertoire de déploiement du laboratoire.

## 3. Validation du déploiement

```bash
lab-toolkit deployment validate
```

Cette commande vérifie la cohérence de la configuration du dépôt courant.

Contrôles effectués :

- Présence et validité des fichiers de configuration.
- Validité des paramètres nécessaires.
- Détection de la branche Git courante.
- Cohérence entre la branche et les paramètres de déploiement.
- Respect des règles de configuration.
- Cohérence des chemins de déploiement.

**Comportement :**

Aucune modification de fichier n'est effectuée.

La commande retourne un code de sortie non nul si une erreur est détectée.

## 4. Visualisation de la configuration

```bash
lab-toolkit deployment show_config
```

Cette commande calcule et affiche la configuration attendue à partir du contexte du dépôt.

Étapes effectuées :

- Lecture de `deployment.json`.
- Lecture de `deployment_expected.json`.
- Identification de la branche Git courante.
- Calcul des valeurs attendues de `remoteDir` et `base`.
- Affichage de la configuration actuelle et de la configuration proposée.

**Comportement :**

Cette commande est en lecture seule. Elle permet de vérifier les modifications proposées avant de les appliquer.

## 5. Application de la configuration

```bash
lab-toolkit deployment apply_config
```

Cette commande applique la configuration calculée pour la branche Git courante.

Étapes effectuées :

- Lecture des fichiers de configuration.
- Identification de la branche Git courante.
- Calcul des valeurs attendues de `remoteDir` et `base`.
- Conservation des champs supplémentaires présents dans `deployment.json`.
- Mise à jour des paramètres calculés.
- Enregistrement du résultat dans `deployment.json`.

**Comportement :**

L'application des modifications est explicite et déclenchée uniquement par cette commande.

## 6. Codes de sortie

Les commandes utilisent des codes de sortie permettant aux hooks et aux pipelines CI de déterminer le résultat de leur exécution.

| Code | Signification |
|---|---|
| `0` | Opération réussie |
| `1` | Erreur de configuration, de validation, de branche Git ou d'exécution |

## 7. Règles générales

- Une commande de validation ne modifie jamais les fichiers.
- Une commande de visualisation ne modifie jamais les fichiers.
- L'application des modifications nécessite l'exécution explicite de `apply_config`.
- L'initialisation ne remplace jamais un fichier de configuration existant.
- Les erreurs doivent indiquer le fichier et le paramètre concernés lorsque cela est possible.
- Les messages doivent être compréhensibles sans consulter le code source.
- Les commandes doivent pouvoir être exécutées depuis la racine d'un dépôt de laboratoire.

## 8. Récapitulatif des commandes

| Commande | Rôle | Modification des fichiers |
|---|---|---|
| `deployment init` | Initialise les fichiers de configuration | Oui, si manquants |
| `deployment validate` | Vérifie la configuration | Non |
| `deployment show_config` | Affiche la configuration calculée | Non |
| `deployment apply_config` | Applique la configuration calculée | Oui |
