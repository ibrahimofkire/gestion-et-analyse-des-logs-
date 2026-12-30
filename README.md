 gestion et analyse de logs avec SQL et Python

Projet réalisé dans le cadre du module **SQL et Python**.

LogHub extrait les informations de logs HTTP, les analyse en Python et les stocke dans une base MySQL.

## Fonctionnalités

**Python (menus en console)**
- Consultation détaillée d'une requête
- Filtrage des requêtes par code HTTP (200, 404, 405)
- Classement des clients HTTP par catégorie
- Pourcentages de requêtes réussies et échouées (tout code différent de 200)
- Diagramme en barres des codes HTTP avec Matplotlib

**MySQL**
- Import des logs avec des requêtes paramétrées
- Statistiques par code HTTP et par adresse IP
- Vues `erreurs` et `erreurs_par_ip`
- Fonction `categorie()`
- Déclencheurs `verifier_code` et `alerte_sensible`
- Procédure avec curseur `detecter_ip_suspectes()`
- Transaction avec `ROLLBACK`, utilisateurs et droits (`GRANT`, `REVOKE`)

## Structure

| Fichier | Rôle |
|---|---|
| `nettoyage.py` | Lecture et structuration des logs |
| `analyse.py` | Consultation, filtrage et classements |
| `statistique.py` | Pourcentages et graphique |
| `dossier/connexion.py` | Connexion à MySQL |
| `dossier/importer.py` | Import des logs dans la base |
| `logs_db.sql` | Création de la base et de la table `logs` |
| `logs_db_suite.sql` | Table `alertes`, analyses et objets SQL |
| `access_web.log` | Jeu de logs |

## Prérequis

- Python 3
- MySQL Server et MySQL Workbench

```bash
pip install mysql-connector-python matplotlib
```

## Installation de la base

1. Dans MySQL Workbench, exécuter `logs_db.sql`. **Attention :** si le script contient `DROP TABLE`, les logs existants sont effacés.
2. Dans un terminal PowerShell, importer les logs **une seule fois** :

```powershell
cd dossier
$env:MYSQL_PASSWORD="votre_mot_de_passe"
python importer.py access_web.log
```

Sous Linux, utiliser `export MYSQL_PASSWORD="admin/votre password"`.

3. Dans Workbench, exécuter `logs_db_suite.sql`.

Ce dernier script vide la table `alertes` et recrée les utilisateurs `analyste` et `importateur`. Leurs mots de passe sont des exemples à changer.

## Analyses en Python

Depuis la racine du projet :

```bash
python analyse.py
python statistique.py
```

Au démarrage, saisir le chemin du fichier : `access_web.log`.

## Résultats sur le jeu fourni

| Code HTTP | Requêtes | Part |
|---|---|---|
| 200 (succès) | 117 | 25,77 % |
| 404 (introuvable) | 328 | 72,25 % |
| 405 (méthode non autorisée) | 9 | 1,98 % |
| **Total** | **454** | **100 %** |

La procédure de détection (seuil de 20 erreurs) signale l'adresse `192.168.11.218`, avec 337 erreurs.

## Modèle de données

```text
logs    (id, ip, date_heure, methode, requete, code_http, taille, client_http)
alertes (id, ip, message, date_alerte)
```

Les clés primaires sont les colonnes `id`. Il n'y a pas de clé étrangère.

## Limites

- Les menus Python lisent le fichier de logs, pas la base de données.
- Importer deux fois le même fichier crée des doublons.
- Le jeu de logs provient presque entièrement d'une seule adresse IP.

## Équipe

- OFKIRE Ibrahim
- LHMAIME Yassine

Module SQL et Python, encadré par M. BOKSIM.
