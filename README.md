
# DS2 — Produit de données (Open Library)

Programme en console qui interroge l'API Open Library, enregistre une collection de livres dans un fichier JSON et permet de l'explorer.

## Installation
pip install requests

## Lancement
python main.py

## Menu
1. Afficher la collection
2. Ajouter un livre (recherche via l'API)
3. Rechercher dans la collection
4. Quitter

## Structure
- apilivre.py : appels à l'API et gestion des erreurs réseau
- storage.py : lecture et écriture du fichier livres.json
- main.py : menu et enchaînement des fonctions
- livres.json : données d'exemple

## API
Open Library (https://openlibrary.org/search.json), gratuite et sans clé.