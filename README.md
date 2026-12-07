#LogHub : gestion et analyse de logs avec SQL et Python

Projet réalisé dans le cadre du module **SQL et Python**.

##En une phrase

LogHub lit des fichiers de logs (Nginx et SSH), les range proprement dans une base **MySQL**, puis les analyse en **SQL** pour repérer automatiquement des comportements anormaux (attaques, pannes).

##Pourquoi ce projet ?

Un serveur écrit des milliers de lignes de logs par heure. Dans un fichier texte, elles sont impossibles à exploiter à la main. En les stockant dans une base de données, on peut les compter, les trier, les comparer et détecter des anomalies en quelques requêtes.

##Comment ça marche

```
Fichiers de logs  ->  Parseur Python  ->  Base MySQL  ->  Analyses SQL  ->  Alertes
 (Nginx, SSH)         (expressions        (tables         (12 requêtes)     (8 règles)
                       régulières)         reliées)
```

1. **Lecture** : chaque ligne de log est découpée en champs (date, niveau, service, adresse IP, message).
2. **Import** : les lignes valides sont enregistrées dans MySQL, les lignes illisibles sont mises de côté.
3. **Analyse** : des requêtes SQL calculent des statistiques (erreurs par service, pages les plus demandées...).
4. **Alertes** : des règles détectent les comportements suspects et les enregistrent dans la base.

## Technologies

| Outil | Rôle |
|---|---|
| Python 3.10+ | Lecture, découpage et import des logs |
| MySQL 8.0+ | Stockage et analyse des données |
| `mysql-connector-python` | Connexion entre Python et MySQL |
| `pytest` | Tests automatiques du parseur |
| Machine virtuelle Ubuntu (Nginx + SSH) | Source des logs réels |

## Contenu du projet

| Fichier | Rôle |
|---|---|
| `sql/schema.sql` | Crée les tables, les index et la vue |
| `db.py` | Connexion à MySQL |
| `creer_base.py` | Lance la création des tables |
| `parseur_reel.py` | Découpe les lignes Nginx et SSH |
| `ingest.py` | Importe un fichier de logs dans la base |
| `analyse.py` | Exécute 12 requêtes d'analyse |
| `alertes.py` | Détecte les anomalies et remplit la table `alertes` |
| `verifier_logs.py` | Contrôle les logs sans utiliser MySQL |
| `test_parseur_reel.py` | Tests automatiques du parseur |
| `generer_logs_reels.py` | Génère un jeu de logs de démonstration |
| `data/` | Fichiers de logs (`nginx_access.log`, `auth.log`) |

## La base de données

| Table | Contenu |
|---|---|
| `services` | Liste des services (`nginx`, `sshd`, `cron`...) |
| `logs` | Une ligne par log valide : date, niveau, service, IP, message |
| `fichiers_importes` | Mémorise chaque fichier importé pour éviter les doublons |
| `logs_rejetes` | Lignes illisibles, conservées pour mesurer la qualité des données |
| `alertes` | Anomalies détectées |
| `v_erreurs` (vue) | Raccourci qui ne montre que les erreurs |

Liens : un service émet plusieurs logs ; un fichier contient plusieurs logs et plusieurs lignes rejetées.

##Installation

**1. Préparer MySQL** (dans MySQL Workbench) :

```sql
CREATE DATABASE loghub CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'loghub_user'@'localhost' IDENTIFIED BY 'ITIRC';
GRANT ALL PRIVILEGES ON loghub.* TO 'loghub_user'@'localhost';
FLUSH PRIVILEGES;
```

**2. Installer les bibliothèques Python** :

```bash
python -m pip install mysql-connector-python pytest
```

**3. Configurer la connexion** : dans `db.py`, mettre le mot de passe choisi à l'étape 1 (ou le définir avec la variable d'environnement `LOGHUB_PASSWORD`). Ne jamais publier un vrai mot de passe sur GitHub.

##Utilisation

Toutes les commandes se lancent depuis le dossier du projet.

```bash
python creer_base.py                                         # crée les tables
python ingest.py data/nginx_access.log --format nginx        # importe les logs web
python ingest.py data/auth.log --format ssh                  # importe les logs SSH
python alertes.py                                            # détecte les anomalies
python analyse.py                                            # affiche les analyses
```

Options utiles :

```bash
python analyse.py --liste                 # liste des analyses disponibles
python analyse.py --requete top_404       # une seule analyse
python analyse.py --csv                   # exporte les résultats dans docs/
python verifier_logs.py                   # contrôle des logs sans MySQL
pytest                                    # lance les tests
```

##Résultats attendus avec les logs fournis

Après l'import : **5 645 logs** dans la base et **6 lignes rejetées**.

Relancer un import affiche `Fichier déjà importé` : le même fichier ne peut pas être enregistré deux fois.

`alertes.py` détecte **8 alertes** :

| Type d'alerte | Ce qui est détecté |
|---|---|
| Force brute SSH | 3 adresses IP avec plus de 20 échecs de connexion (la plus active en compte 110) |
| Pic d'erreurs serveur | 75 erreurs 500/502 en moins de 10 minutes, le 4 décembre vers 14h20 |
| Scanner web | 2 adresses IP qui testent des pages comme `/.env` ou `/wp-login.php` |
| Force brute web | 89 mots de passe refusés sur `/api/login` depuis une même IP |

##Ce qui garantit la fiabilité des données

- **Pas de doublons** : chaque fichier est identifié par son empreinte SHA-256.
- **Tout ou rien** : si l'import échoue au milieu, rien n'est enregistré (transaction).
- **Lignes illisibles conservées** : elles vont dans `logs_rejetes` au lieu d'être perdues.
- **Requêtes sécurisées** : les valeurs sont passées en paramètres, ce qui évite l'injection SQL.

##Compétences mises en pratique

- **SQL** : création de tables et d'index, clés étrangères, jointures, regroupements (`GROUP BY`, `HAVING`), fonctions de fenêtre (`LAG`, `ROW_NUMBER`), vue, transactions.
- **Python** : expressions régulières, lecture de fichiers, connexion à une base, requêtes paramétrées, gestion d'erreurs, ligne de commande (`argparse`), tests (`pytest`).

##Avancement

- [x] Environnement et structure du projet
- [x] Schéma de la base de données
- [x] Parseurs de logs Nginx et SSH, avec tests
- [x] Import dans MySQL (sans doublon, tout ou rien)
- [x] Logs réels issus d'une machine virtuelle
- [ ] Analyses SQL
- [ ] Alertes automatiques
- [ ] Graphiques (`rapport.py`)
- [ ] Mesures de performance (avec et sans index)
- [ ] Rapport écrit et soutenance

##Limites et pistes d'amélioration

- Les seuils des alertes (20 échecs, 10 erreurs...) sont fixes : on pourrait les rendre configurables.
- L'import se fait fichier par fichier : on pourrait le rendre automatique et continu.
- Un tableau de bord (Streamlit) permettrait de visualiser les résultats en direct.
- Pour de très gros volumes, il faudrait partitionner la table `logs` ou changer de moteur de base.

##Équipe

- Nom 1 : OFKIRE IBRAHIM
- Nom 2 : LHMAIME YASSINE

Module SQL et Python, encadré par : M.BOKSIM
