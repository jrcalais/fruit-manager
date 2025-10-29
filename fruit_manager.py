import json
def ouvrir_inventaire(path="inventaire.json"):
    with open(path,'r', encoding='utf-8') as fichier :
        inventaire = json.load(fichier)
    return inventaire

def ecrire_inventaire(inventaire, path='inventaire.json'):
    with open(path,'w',encoding='utf-8') as fichier:
        json.dump(inventaire,fichier,ensure_ascii=False,indent=4)
        
def afficher_inventaire(inventaire):
    print("Inventaire actuel de la plantation :")
    for fruit, quantite in inventaire.items():
        print(f" - {fruit.capitalize()} : {quantite} unités ")
        
def recolter(inventaire,fruit,quantite):
    inventaire[fruit] = inventaire.get(fruit,0)+ quantite
    print(f"\n Recolté {quantite} {fruit}supplementaires !")
    
def vendre(inventaire, fruit, quantite):
    if(inventaire.get(fruit,0)>=quantite):
        inventaire[fruit] -= quantite
        print(f"\n vendu {quantite} {fruit}")
    else:
        print(f"\n venpas assez de  {fruit} pour vendre {quantite}")
        
        
if __name__ == "__main__":
    afficher_inventaire(inventaire)
    recolter(inventaire,"banaes",10)
    vendre(inventaire,"banaes",5)
    afficher_inventaire(inventaire)