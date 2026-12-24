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


logs = []
path=input("Donner le path du fichier ").strip('"')
fichier= open(path, "r") 
MENU1=f"""
Entrez 0 pour Quitter
Entrez le numéro de la ligne de log que vous souhaitez consulter

"""
for i in fichier:
        DATA = nettoyer_ligne(i)
        logs.append((DATA))
print(MENU1)        
while(True):
    numlog=int(input("Quelle log vous voulez savoir ? "))
    if(numlog==0):
            break
    elif(numlog>=1 and numlog<=len(logs)):
        print("Adresse ip :",logs[numlog -1]["ip"])
        print("Date :",logs[numlog -1]["date"])
        print("Heure :",logs[numlog -1]["heure"])
        print("Methode :",logs[numlog -1]["methode"])
        print("Requete :",logs[numlog -1]["requete"])
        print("Code :",logs[numlog -1]["code"])
        print("Taille en Octet :",logs[numlog -1]["taille"])
        print("User agent :",logs[numlog -1]["client HTTP"])  
        if(int(logs[numlog -1]["code"])==200):
            print("Requête réussie ")  
        elif(int(logs[numlog -1]["code"])==404):
            print("La ressource est introuvable")  
        elif(int(logs[numlog -1]["code"])==405):
            print("la ressource existe, mais la méthode HTTP utilisée n'est pas autorisée")  
    else:
         print("Vous devez choisir un choix convenable superieur à 0 et inferieur a ",len(logs)+1) 
    print(MENU1)                       
    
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
    print(MENU2)

def succes(logs):
     dic_succes={}
     for i in range(len(logs)):
          if int(logs[i]["code"])==200:
               if not logs[i]["client HTTP"] in dic_succes:
                    dic_succes[logs[i]["client HTTP"]]=1
               else:
                    dic_succes[logs[i]["client HTTP"]]+=1      
     for i in sorted(dic_succes,key=dic_succes.get,reverse=True): 
          print(i,dic_succes[i])               
def ressource_introuvable(logs):
     dic_succes={}
     for i in range(len(logs)):
          if int(logs[i]["code"])==404:
               if not logs[i]["client HTTP"] in dic_succes:
                    dic_succes[logs[i]["client HTTP"]]=1
               else:
                    dic_succes[logs[i]["client HTTP"]]+=1      
     for i in sorted(dic_succes,key=dic_succes.get,reverse=True): 
          print(i,dic_succes[i])
def HTTP_not_allowed(logs):
     dic_succes={}
     for i in range(len(logs)):
          if int(logs[i]["code"])==405:
               if not logs[i]["client HTTP"] in dic_succes:
                    dic_succes[logs[i]["client HTTP"]]=1
               else:
                    dic_succes[logs[i]["client HTTP"]]+=1      
     for i in sorted(dic_succes,key=dic_succes.get,reverse=True): 
          print(i,dic_succes[i])  
def pourcentage_reqeutes_succées(logs):
     cmpt_suc=0
     for i in range(len(logs)):
          if(int(logs[i]["code"])==200):
               cmpt_suc+=1
     pourcentage_suc=(cmpt_suc/len(logs))*100
     print("Pourcentage des requetes qui sont avec succées",round(pourcentage_suc,2),"%")       
def pourcentage_reqeutes_échouées(logs):
     cmpt_ech=0
     for i in range(len(logs)):
          if(int(logs[i]["code"])!=200):
               cmpt_ech+=1
     pourcentage_ech=(cmpt_ech/len(logs))*100
     print("Pourcentage des requetes échouées",round(pourcentage_ech,2),"%")                                  
MENU3=f"""
0.EXIT
1.Voir Classamant des client HTTP qui sont les plus succes
2.Voir Classamant des client HTTP qui ont des resoussources introuvables
3.Voir Classamant des client HTTP qui ont HTTP no autorisée
4.Pourcentage des requetes qui sont avec succées"
5.Pourcentage des requetes échouées
"""
print(MENU3)
while(True):
   choix1=int(input("Fait un choix "))
   if(choix1==0):break
   elif(choix1==1):succes(logs)
   elif(choix1==2):ressource_introuvable(logs)
   elif(choix1==3):HTTP_not_allowed(logs)
   elif(choix1==4):pourcentage_reqeutes_succées(logs)
   elif(choix1==5):pourcentage_reqeutes_échouées(logs)
   else:print("Donnez un choix convenable")   
   print(MENU3)       



