import json
def ouvrir_inventaire(path="data/inventaire.json"):
    with open(path,'r', encoding='utf-8') as fichier :
        inventaire = json.load(fichier)
    return inventaire

def ouvrir_prix(path="data/prix.json"):
    with open(path,'r', encoding='utf-8') as fichier :
        prix  = json.load(fichier)
    return prix

def ecrire_inventaire(inventaire, path='data/inventaire.json'):
    with open(path,'w',encoding='utf-8') as fichier:
        json.dump(inventaire,fichier,ensure_ascii=False,indent=4)
        
def ouvrir_tresorerie( path="data/tresorerie.txt"):
    with open(path,"r", encoding='utf-8') as fichier:
        tresorerie = json.load(fichier)
    return(tresorerie)

def ecrire_tresorerie(tresorerie, path="data/tresorerie.txt"):
    with open(path,'w', encoding='utf-8') as fichier:
        json.dump(tresorerie,fichier,ensure_ascii=False,indent=4)
        
def afficher_tresorerie(tresorerie):
    print(f"\n Trésorerie actuelle : {tresorerie:.2f} $")
    
def afficher_inventaire(inventaire):
    print("Inventaire actuel de la plantation :")
    for fruit, quantite in inventaire.items():
        print(f" - {fruit.capitalize()} : {quantite} unités ")
        
def recolter(inventaire,fruit,quantite):
    
   
    inventaire[fruit] = inventaire.get(fruit,0)+ quantite
    print(f"\n Recolté {quantite} {fruit}supplementaires !")
    
def vendre(inventaire, fruit, quantite, tresorerie,prix):
    if(inventaire.get(fruit,0)>=quantite):
        inventaire[fruit] -= quantite
        tresorerie += prix.get(fruit,0)* quantite
        print(f"\n vendu {quantite} {fruit}")
        return(inventaire, tresorerie)
    else:
        print(f"\n venpas assez de  {fruit} pour vendre {quantite}")
        
        
if __name__ == "__main__":
    inventaire = ouvrir_inventaire()
    tresorerie = ouvrir_tresorerie()
    prix=ouvrir_prix()
    afficher_tresorerie(tresorerie)
    afficher_inventaire(inventaire)
    recolter(inventaire,"bananes",10)
    inventaire, tresorerie = vendre(inventaire,"bananes",5, tresorerie,prix)
    afficher_inventaire(inventaire)
    ecrire_inventaire(inventaire)
    ecrire_tresorerie(tresorerie)