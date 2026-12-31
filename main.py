from apilivre import TrouverLivre
from storage import chargerLivres, sauvegarderLivres


def main():
    while True:
        print("/n 1) Rechercher un livre")
        print("2) Ajouter un livre")
        print("3) Voir tous les livres sauvegardés")
        print("4) Quitter")
        choix = input("Entrez votre choix: ")
        if choix == "1":
            title = input("Entrez le titre du livre à rechercher: (taper none si oubliee) ")
            livres = TrouverLivre(title)
            if livres:
                for i in livres:
                        print("Titre: " + str(i["title"]) + ", Auteur: " + str(i['author']) + ", Année: " + str(i['year']))
            else:
                print("Aucun livre trouvé.")
            
        elif choix == "2":
                title = input("Entrez le titre du livre à rechercher: ( ne taper rien si oubliee) ")
                annee= int(input("donner l'annee : (ne taper rien si oubliee)"))
                auteur=input("donner le nom de l'auteur ne taper rien si oubliee ")
                l={'title': title,'author':auteur,'year':annee}
                livres = chargerLivres()
                livres.append(l)
                sauvegarderLivres(livres)
                print("Livre ajouté avec succès.")
        elif choix == "3":
            print("Au revoir!")
            return
        else:
            print("Choix invalide. Veuillez réessayer.")
if __name__ == "__main__":
    main()
