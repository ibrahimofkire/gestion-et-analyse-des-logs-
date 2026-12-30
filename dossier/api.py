from fastapi import FastAPI, Query

from connexion import connecter

app = FastAPI(title="API LogHub")


def lire(sql, valeurs=()):
    """Exécute un SELECT et retourne une liste de dictionnaires."""
    cnx = connecter()
    try:
        cur = cnx.cursor(dictionary=True)
        cur.execute(sql, valeurs)
        return cur.fetchall()
    finally:
        cnx.close()


@app.get("/")
def accueil():
    return {"message": "API LogHub", "documentation": "/docs"}


@app.get("/codes")
def codes_http():
    return lire("SELECT code_http, categorie(code_http) AS categorie, "
                "COUNT(*) AS total FROM logs "
                "GROUP BY code_http ORDER BY total DESC")


@app.get("/ips")
def ips_actives(limite: int = Query(10, ge=1, le=100)):
    return lire("SELECT ip, COUNT(*) AS total FROM logs "
                "GROUP BY ip ORDER BY total DESC LIMIT %s", (limite,))


@app.get("/erreurs")
def erreurs_par_ip():
    return lire("SELECT ip, nb_erreurs FROM erreurs_par_ip "
                "ORDER BY nb_erreurs DESC")


@app.get("/pages-introuvables")
def pages_introuvables(limite: int = Query(10, ge=1, le=100)):
    return lire("SELECT requete, COUNT(*) AS total FROM logs "
                "WHERE code_http = 404 "
                "GROUP BY requete ORDER BY total DESC LIMIT %s", (limite,))


@app.get("/alertes")
def alertes():
    return lire("SELECT ip, message, date_alerte FROM alertes "
                "ORDER BY date_alerte DESC")