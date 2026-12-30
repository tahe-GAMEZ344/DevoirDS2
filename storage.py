import json
fich="livres.json"



def chargerLivres():
    try:
        with open(fich, 'r' , encoding='utf-8') as f:
            livres = json.load(f)
            return livres
    except FileNotFoundError:
        print("fichier introuvable")
        return []

def sauvegarderLivres(livre):
        with open(fich, 'w', encoding='utf-8') as f:
            json.dump(livre, f, ensure_ascii=False, indent=4)

livres = chargerLivres()

def ajouterLivre(l):
    livres.append(l)
    sauvegarderLivres(livres)