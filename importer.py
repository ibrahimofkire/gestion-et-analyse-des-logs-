import re
import sys
from datetime import datetime

from connexion import connecter

MOTIF = re.compile(
    r'(\S+) \S+ \S+ \[([^\]]+)\] "([A-Z]+) (\S+)[^"]*" '
    r'(\d{3}) (\d+|-) "[^"]*" "([^"]*)"'
)

SQL = """INSERT INTO logs
(ip, date_heure, methode, requete, code_http, taille, client_http)
VALUES (%s, %s, %s, %s, %s, %s, %s)"""


def analyser(ligne):
    m = MOTIF.match(ligne)
    if not m:
        return None
    ip, date, methode, requete, code, taille, client = m.groups()
    date = datetime.strptime(date, "%d/%b/%Y:%H:%M:%S %z").replace(tzinfo=None)
    taille = 0 if taille == "-" else int(taille)
    return (ip, date, methode[:10], requete[:255], int(code), taille, client[:255])


def importer(chemin):
    lignes, rejets = [], 0
    with open(chemin, encoding="utf-8", errors="replace") as f:
        for ligne in f:
            valeurs = analyser(ligne)
            if valeurs:
                lignes.append(valeurs)
            else:
                rejets += 1

    cnx = connecter()
    try:
        cur = cnx.cursor()
        cur.executemany(SQL, lignes)
        cnx.commit()
    finally:
        cnx.close()
    print(f"{len(lignes)} lignes importées, {rejets} rejetées")


if __name__ == "__main__":
    importer(sys.argv[1])