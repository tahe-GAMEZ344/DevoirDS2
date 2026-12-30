
import requests

url='https://openlibrary.org/search.json'

def TrouverLivre(ter):
    try:
        parms={'q': ter, 'limit': 5}
        response=requests.get(url, params=parms, timeout=5)
        if response.status_code == 200:
            libre=response.json()["results"][0]
            print("Titre:" + livre['title'])
        else:
            print("erreur lors de la requete:", response.status_code)
    except requests.exceptions.ConnectionError:
        print("erreur lors de la requete:", response.status_code)
        return None
    except requests.exceptions.Timeout:
        print("erreur lors de la requete:", response.status_code)
        return None
    except requests.exceptions.HTTPError:
        print("erreur lors de la requete:", response.status_code)
        return None
    livre = []
    for i in libre.get('docs', []):
        livre.append({
            'title': i.get('title', 'titre inconnu'),
            'author': i.get('author', ["auteur inconnu"]),
            'year': i.get('year', 'year inconnu'),})
    return livre


