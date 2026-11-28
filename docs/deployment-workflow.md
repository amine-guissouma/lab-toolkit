# Cycle d'utilisation de Lab Toolkit

Cette documentation présente le cycle d'utilisation de Lab Toolkit pour initialiser, vérifier et gérer la configuration de déploiement d'un dépôt de laboratoire.

L'objectif est de garantir une configuration cohérente entre la branche Git courante et les paramètres de déploiement.

## 1. Vue d'ensemble

Le cycle de configuration repose sur quatre commandes :

| Commande | Rôle |
|---|---|
| `deployment init` | Initialise les fichiers de configuration. |
| `deployment validate` | Vérifie la cohérence de la configuration. |
| `deployment show_config` | Affiche la configuration calculée. |
| `deployment apply_config` | Applique la configuration calculée. |

Le cycle habituel commence sur la branche `socle`.

```text
              Dépôt du laboratoire
                       |
                       v
              Branche Git socle
                       |
                       v
               deployment init
                       |
                       v
           Création des fichiers manquants
                       |
                       v
          Configuration de expectedRemoteDir
                       |
                       v
             deployment validate
                       |
                       v
             deployment show_config
                       |
                       v
          Vérification des changements proposés
                       |
                       v
             deployment apply_config
                       |
                       v
             Configuration appliquée
```

## 2. Initialisation du dépôt

L'initialisation doit être effectuée sur la branche locale `socle`.

```bash
lab-toolkit deployment init
```

Cette commande initialise les deux fichiers nécessaires :

- `deployment.json`
- `deployment_expected.json`

Les fichiers sont créés uniquement s'ils n'existent pas déjà. Aucun fichier existant n'est écrasé.

### Valeurs initiales

`deployment.json` :

```json
{
    "remoteDir": "socle",
    "base": "/"
}
```

`deployment_expected.json` :

```json
{
    "expectedRemoteDir": "/var/www/labs/un-configured"
}
```

La valeur `un-configured` doit être remplacée par le véritable répertoire de déploiement du laboratoire.

### Workflow

```text
lab-toolkit deployment init
                 |
                 v
       Identification branche Git
                 |
                 v
       La branche courante est socle ?
                 |
          +------+------+
          |             |
         NON           OUI
          |             |
          v             v
  Affichage des     Vérification des
  instructions      fichiers existants
  de changement          |
  de branche              v
                 Création des fichiers
                 manquants uniquement
                          |
                          v
                  Affichage du résultat
                          |
                          v
                         Fin
```

## 3. Configuration du répertoire de déploiement

Après l'initialisation, il faut renseigner le véritable chemin de déploiement dans `deployment_expected.json`.

Exemple :

```json
{
    "expectedRemoteDir": "/var/www/labs/mon-laboratoire"
}
```

Ce chemin constitue la référence utilisée pour calculer les paramètres de déploiement.

Cette modification est effectuée manuellement par le développeur.

## 4. Vérification de la configuration

Avant de calculer ou d'appliquer une configuration, il est recommandé de vérifier les fichiers.

```bash
lab-toolkit deployment validate
```

Cette commande vérifie notamment :

- La présence et la validité des fichiers de configuration.
- La présence des paramètres nécessaires.
- La branche Git courante.
- La cohérence de la configuration avec cette branche.
- La validité des chemins de déploiement.

### Workflow

```text
lab-toolkit deployment validate
                 |
                 v
       Lecture des configurations
                 |
                 v
        Identification branche Git
                 |
                 v
       Vérification des paramètres
                 |
                 v
       Vérification de cohérence
                 |
                 v
       Configuration valide ?
                 |
          +------+------+
          |             |
         NON           OUI
          |             |
          v             v
    Affichage des   Affichage du
    erreurs         succès
          |             |
          +------+------+
                 |
                 v
                Fin
```

Cette commande ne modifie aucun fichier.

## 5. Visualisation de la configuration

La commande `show_config` permet de visualiser les modifications qui seraient appliquées à partir de la branche Git courante.

```bash
lab-toolkit deployment show_config
```

Elle :

- Lit les fichiers de configuration.
- Identifie la branche courante.
- Calcule les valeurs attendues de `remoteDir` et `base`.
- Affiche la configuration actuelle et la configuration proposée.

### Workflow

```text
lab-toolkit deployment show_config
                 |
                 v
       Lecture des configurations
                 |
                 v
        Identification branche Git
                 |
                 v
        Calcul remoteDir et base
                 |
                 v
       Affichage de la configuration
                 |
                 v
          Fin sans modification
```

Cette commande est en lecture seule. Elle permet de contrôler les changements avant leur application.

## 6. Application de la configuration

Lorsque la configuration proposée est correcte, elle peut être appliquée explicitement.

```bash
lab-toolkit deployment apply_config
```

Cette commande :

- Effectue les lectures et les calculs nécessaires.
- Conserve les champs supplémentaires présents dans `deployment.json`.
- Met à jour `remoteDir` et `base`.
- Enregistre le résultat dans `deployment.json`.

### Workflow

```text
lab-toolkit deployment apply_config
                 |
                 v
       Lecture des configurations
                 |
                 v
        Identification branche Git
                 |
                 v
        Calcul remoteDir et base
                 |
                 v
       Conservation des champs existants
                 |
                 v
       Mise à jour de remoteDir et base
                 |
                 v
       Enregistrement deployment.json
                 |
                 v
          Fin avec succès
```

## 7. Gestion des branches experience

Une fois la configuration du socle initialisée, les branches d'expérience peuvent disposer de leur propre configuration de déploiement calculée à partir de leur nom.

Exemple de branche :

```text
experience/auth/token
```

La configuration attendue est calculée à partir du chemin de référence et du nom de la branche.

Exemple de résultat :

```json
{
    "remoteDir": "/var/www/labs/mon-laboratoire/experiences/auth/token",
    "base": "/experiences/auth/token/"
}
```

Le cycle sur une branche d'expérience est le suivant :

```text
        Branche experience/auth/token
                       |
                       v
             deployment validate
                       |
                       v
             deployment show_config
                       |
                       v
          Vérification des changements
                       |
                       v
             deployment apply_config
                       |
                       v
             Configuration appliquée
```

Les fichiers de configuration doivent être présents dans le dépôt. La commande `init` reste réservée à la branche `socle`.

## 8. Récapitulatif des commandes

| Commande | Lecture | Calcul | Écriture |
|---|:---:|:---:|:---:|
| `deployment init` | Non | Non | Oui, si fichiers manquants |
| `deployment validate` | Oui | Vérifications | Non |
| `deployment show_config` | Oui | Oui | Non |
| `deployment apply_config` | Oui | Oui | Oui |

## 9. Bonnes pratiques

- Exécuter `deployment init` sur la branche `socle` lors de la première initialisation.
- Vérifier le chemin `expectedRemoteDir` avant toute utilisation.
- Exécuter `deployment validate` pour contrôler la configuration.
- Consulter `deployment show_config` avant d'appliquer des modifications.
- Utiliser `deployment apply_config` uniquement lorsque les valeurs proposées sont correctes.
- Ne pas modifier manuellement les paramètres calculés sans raison particulière.
- Vérifier la configuration après toute modification importante.

## 10. Codes de sortie

| Code | Signification |
|---|---|
| `0` | Opération réussie |
| `1` | Erreur de configuration, de branche Git ou d'exécution |

Ces codes permettent notamment d'intégrer les vérifications dans les hooks Pre-commit et les pipelines CI.
