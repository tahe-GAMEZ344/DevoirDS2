
import json

import requests

url='https://openlibrary.org/search.json'

def TrouverLivre(ter="dune"):
    try:
        parms={'title': ter, 'author': '', 'limit': 5}
        response=requests.get(url, params=parms, timeout=5)
        if response.status_code == 200:
            print("Titre:" + response.json()['docs'][0]['title'])
        else:
            print("erreur lors de la requete:", response.status_code)
    except requests.exceptions.ConnectionError:
        print("erreur lors de la requete:", response.status_code)
        return None
    except requests.exceptions.Timeout:
        print("erreur lors de la requete:", response.status_code)
        return None
    livre_info=response.json()
    livre = [livre_info]
    for i in response.json()["docs"]:
        livre_info = {
            'title': i.get('title', 'N/A'),
            'author': i.get('author_name', ['N/A']),
            'year': i.get('first_publish_year', 0)
        }
        livre.append(livre_info)
    return livre

if __name__ == "__main__":
    print(TrouverLivre("dune"))

