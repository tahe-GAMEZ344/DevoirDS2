from apilivre import TrouverLivre
from storage import ajouterLivre

def main():
    try:
        print("/n 1) Ajouter un livre")
        print("2) Rechercher un livre")
        print("3) Quitter")
        choix = input("Entrez votre choix: ")
        if choix == "1":
            livre= input("Entrez le titre du livre: ")
            ajouterLivre(livre)
        elif choix == "2":
            terme = input("Entrez le titre du livre à rechercher: ")
            livres = TrouverLivre(terme)
            if livres:
                for livre in livres:
                    print("Titre:" + livre['title'] + ", Auteur:" + ', '.join(livre['author']) + ", Année:" + str(livre['year']))

            else:
                print("Aucun livre trouvé.")    
        elif choix == "3":
            print("Au revoir!")
            return
        else:
            print("Choix invalide. Veuillez réessayer.")
    except Exception as e:
        print("Une erreur s'est produite: " + str(e))