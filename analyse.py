from nettoyage import importation_logs

logs = importation_logs()

MENU=f"""
0.Exit
1.consultation des logs
2.Voir les Requetes qui sont reussies
3.Voir les Requetes ou les sources sont introuvable
4.Voir les Requetes ou la methoe HTTP n'est pas autorisée  
5.Voir Classamant des client HTTP qui sont les plus succes
6.Voir Classamant des client HTTP qui ont des resoussources introuvables
7.Voir Classamant des client HTTP qui ont HTTP no autorisée
8.Pourcentage des requetes qui sont avec succées"
9.Pourcentage des requetes échouées
"""
def consultation_des_logs(logs):  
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
    



def logs_succes(logs):
        for i in range(len(logs)):
             if(int(logs[i]["code"])==200):
                  print("La requete",i+1,"est reussie") 
                
def logs_ressours_introuvable(logs):
        for i in range(len(logs)):
             if(int(logs[i]["code"])==404):
                  print("La requete",i+1,"la ressource est introuvable")
                  
def logs_HTTP_non_authorisée(logs):
        for i in range(len(logs)):
             if(int(logs[i]["code"])==405):
                  print("La requete",i+1,"la méthode HTTP utilisée n'est pas autorisée") 
               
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


while(True):
   print(MENU)
   choix=int(input("Fait un choix "))
   if(choix==0):break
   elif(choix==1):consultation_des_logs(logs)
   elif(choix==2):logs_succes(logs)
   elif(choix==3):logs_ressours_introuvable(logs)
   elif(choix==4):logs_HTTP_non_authorisée(logs)
   elif(choix==5):succes(logs)
   elif(choix==6):ressource_introuvable(logs)
   elif(choix==7):HTTP_not_allowed(logs)
   elif(choix==8):pourcentage_reqeutes_succées(logs)
   elif(choix==9):pourcentage_reqeutes_échouées(logs)          
   else:print("Donnez un choix convenable")   
         



