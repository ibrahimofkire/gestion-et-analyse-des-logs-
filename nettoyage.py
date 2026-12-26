def nettoyer_ligne(ligne):

    decomposser = ligne.split('"')
    
    partie1 = decomposser[0].split()
    partie2 = decomposser[1].split(" ",1)
    partie3 = decomposser[2].split()
    partie4=decomposser[5].split("/")

    date_et_heure=partie1[3].replace("[","")    
    morceaux =  date_et_heure.split(":", 1)           

    infos = {
        "ip": partie1[0],
        "date": morceaux[0],
        "heure": morceaux[1],
        "methode":partie2[0],
        "requete":partie2[1],
        "code": partie3[0],
        "taille":partie3[1],
        "client HTTP": partie4[0],
        }
  
    return infos

def importation_logs(logs):
    logs = []
    path=input("Donner le path du fichier ").strip('"')
    fichier= open(path, "r") 

    for i in fichier:
        DATA = nettoyer_ligne(i)
        logs.append((DATA))
    return logs
importation_logs(logs)
