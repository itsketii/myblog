# Consignes du TD Django (`myblog`) - Résumé fidèle du cours

Ce document résume l'ensemble des consignes données par le professeur depuis le démarrage du projet jusqu'à l'arrêt du cours, **sans donner les corrigés tout faits**, afin de pouvoir guider la réflexion et la réalisation de l'exercice.

---

## 1. Préparation de l'environnement et création du projet

* **Environnement virtuel** : créer et activer un environnement virtuel dédié au projet afin d'isoler les paquets Python (Django, etc.) du reste du système.
* **Installation des dépendances** : installer Django dans l'environnement virtuel, ainsi que `Pillow` (indispensable dès qu'on utilise des champs `ImageField` dans les modèles).
* **Création du projet et des applications** : initialiser le projet principal `myblog` puis découper l'application en quatre modules distincts :
  * `base`
  * `blog`
  * `contact`
  * `portfolio`

---

## 2. Structure modulaire et configuration globale

* **Architecture des applications** : organiser chaque application avec des sous-dossiers dédiés (notamment `models/`, `views/`, `admin/`, `migrations/`) et veiller à la présence des fichiers `__init__.py` pour que Python et Django reconnaissent bien les packages et modules.
* **Rôle de `base`** : centraliser la configuration globale du projet (`settings.py`, routes/URLs globales, organisation des dossiers `static/` et `media/`, commande `collectstatic`). À l'inverse, ne pas attribuer à `base` d'URLs ou de templates propres comme aux applications fonctionnelles.
* **Fichiers statiques et médias** : prévoir les dossiers `static/` et `media/` à la racine, vérifier la configuration liée aux fichiers statiques/médias dans les paramètres du projet, et utiliser `collectstatic` lorsque nécessaire pour regrouper les ressources statiques.

---

## 3. Modélisation des données (là où le cours s'est arrêté)

Le professeur a demandé de structurer les modèles dans un dossier `models/` par application (un fichier par modèle ou organisation claire) et de les exposer dans le fichier `models/__init__.py` de chaque application.

Chaque modèle suit une même hygiène de conception :
* Hériter de `models.Model`.
* Inclure les champs standards de suivi/état (`created_at`, `last_updated_at`, `active`).
* Définir une classe `Meta` et la méthode `__str__` pour un affichage lisible.

### Application `blog`
* **Modèles à créer** : `Article`, `Categorie` et `Tag`.
* **Relations dans `Article`** :
  * Un lien vers `Categorie` via une relation plusieurs-vers-un (`ForeignKey`).
  * Un lien vers `Tag` via une relation plusieurs-vers-plusieurs (`ManyToManyField`).
* **Média** : prévoir un champ image (`ImageField`) pour l'article avec un chemin `upload_to` dédié (ex. sous-dossier pour les couvertures d'articles).

### Application `contact`
* **Modèles à créer** : `Contact` et `Adresse`.
* **Champs et organisation** : modéliser les informations d'un contact (identité, coordonnées, adresse, etc.) et la structure d'une adresse en conservant les champs standards (`active`, `created_at`, `last_updated_at`), `Meta` et `__str__`.

### Application `portfolio`
* **Modèle à créer** : `Projet`.
* **Champs attendus** : nom du projet, description, lien (URL), champ image/aperçu (`ImageField` avec un chemin `upload_to` dédié et gestion de `null` si l'aperçu peut être absent au départ), en plus des champs standards (`created_at`, `last_updated_at`, `active`), de `Meta` et de `__str__`.

---

## 4. Migrations et point d'arrêt du professeur

* **Génération et application des migrations** : une fois les modèles et leurs `__init__.py` en place (et `Pillow` installé), générer les migrations et les appliquer à la base de données.
* **Règle sur les fichiers de migration** : une fois les migrations créées/appliquées, ne pas supprimer manuellement les fichiers dans `migrations/`, sous peine de désynchroniser l'historique de migration et la base.
* **Fin de l'enregistrement** : le cours s'arrête à cette étape de structuration globale et de création/migration des modèles, avant d'entrer dans l'administration Django, les vues ou les templates.