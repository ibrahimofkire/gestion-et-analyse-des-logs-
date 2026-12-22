def lire_ligne(ligne):

    parties = ligne.split('"')
    
    debut = parties[0].split()
    requete = parties[1].split("/",1)
    reponse = parties[2].split()
    

    date_et_heure=debut[3].replace("[","")    
    morceaux =  date_et_heure.split(":", 1)           

    infos = {
        "ip": debut[0],
        "date": morceaux[0],
        "heure": morceaux[1],
        "methode":requete[0],
        "protocole":requete[1],
        "code": reponse[0],
        "navigateur": parties[5],
        }
    return infos

logs = []
fichier= open("C:/Users/yassi/Downloads/access_web.log", "r") 

for ligne in fichier:
        infos = lire_ligne(ligne)
        logs.append(infos)

for i in range(10):   
        print(logs[i])
