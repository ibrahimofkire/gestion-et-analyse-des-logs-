def nettoyer_ligne(ligne):

    decomposser = ligne.split('"')
    
    partie1 = decomposser[0].split()
    partie2 = decomposser[1].split(" ",1)
    partie3 = decomposser[2].split()
    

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
        "user_agent": decomposser[5],
        }
  
    return infos


logs = []
path=input("Donner le path du fichier ").strip('"')
fichier= open(path, "r") 

for i in fichier:
        DATA = nettoyer_ligne(i)
        logs.append((DATA))
while(True):
    numlog=int(input("Quelle log vous voulez savoir ? "))
    if(numlog==0):
            break
    elif(numlog>=1 and numlog<=len(logs)):
        print("Adresse ip ",logs[numlog -1]["ip"])
        print("Date ",logs[numlog -1]["date"])
        print("Heure ",logs[numlog -1]["heure"])
        print("Methode ",logs[numlog -1]["methode"])
        print("Requete ",logs[numlog -1]["requete"])
        print("Code ",logs[numlog -1]["code"])
        print("Taille en Octet",logs[numlog -1]["taille"])
        print("User agent ",logs[numlog -1]["user_agent"])  
        if(int(logs[numlog -1]["code"])==200):
            print("Requête réussie ")  
        elif(int(logs[numlog -1]["code"])==404):
            print("La ressource est introuvable")  
        elif(int(logs[numlog -1]["code"])==405):
            print("la ressource existe, mais la méthode HTTP utilisée n'est pas autorisée")  
    else:
         print("Vous devez choisir un choix convenable superieur à 0 et inferieur a ",len(logs)+1)                   
    
MENU2=f"""
0.Exit
1.Voir les Requetes qui sont reussies
2.Voir les Requetes ou les sources sont introuvable
3.Voir les Requetes ou la methoe HTTP n'est pas autorisée  
"""
print(MENU2)
while(True):
    choix=int(input("Donner votre choix "))
    if(choix==0):
        break
    elif(choix==1):
        for i in range(len(logs)):
             if(int(logs[i]["code"])==200):
                  print("La requete",i+1,"est reussie") 
    elif(choix==2):
        for i in range(len(logs)):
             if(int(logs[i]["code"])==404):
                  print("La requete",i+1,"la ressource est introuvable") 
    elif(choix==3):
        for i in range(len(logs)):
             if(int(logs[i]["code"])==405):
                  print("La requete",i+1,"la méthode HTTP utilisée n'est pas autorisée")  
    else:
           print("Vous devez choisir un choix convenable")                                                   
     

                    