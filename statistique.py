import matplotlib.pyplot as plt
from nettoyage import importation_logs

logs = importation_logs()
MENU=f"""
O.Exit
1.Pourcentage des requetes qui sont avec succées"
2.Pourcentage des requetes échouées
3.Visualisation de la repartition des codes HTTP
"""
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
def visualisation_repartition_codes(logs):
    c1=c2=c3=0
    for i in range(len(logs)):
        if int(logs[i]["code"]) == 200:
            c1 += 1
        elif int(logs[i]["code"]) == 404:
            c2 += 1
        elif int(logs[i]["code"]) == 405:
            c3 += 1

    codes = ["200", "404", "405"]
    valeurs = [c1, c2, c3]

    plt.bar(codes, valeurs)

    plt.title("Repartition des codes HTTP")
    plt.xlabel("Codes HTTP")
    plt.ylabel("Nombre de requetes")
    plt.show()     
while(True):
   print(MENU)
   choix=int(input("Fait un choix "))
   if(choix==0):break
   elif(choix==1):pourcentage_reqeutes_succées(logs)
   elif(choix==2):pourcentage_reqeutes_échouées(logs)   
   elif(choix==3):visualisation_repartition_codes(logs)  
   else:print("Donnez un choix convenable")       