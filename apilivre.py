
import json

import requests

url='https://openlibrary.org/search.json'

def TrouverLivre(tit):
        
        
    try:
        parms={'title':tit , 'limit': 5}
        response=requests.get(url, params=parms, timeout=5)
        if response.status_code == 200:
            print(response.json()['docs'][0])
            print("\n")
        else:
            print("erreur lors de la requete else:", response.status_code)
    except requests.exceptions.ConnectionError:
        print("erreur lors de la requete ConnectionError: le serveur est injoignable ou le nom de domaine est incorrect")
        return []
    except requests.exceptions.Timeout:
        print("erreur lors de la requete Timeout: la requete a depasse le temps limite")
        return []
    livre_info=response.json()
    livre = []
    for i in response.json()["docs"]:
        livre_info = {
            'title': i.get('title', 'N/A'),
            'author': i.get('author_name', ['N/A']),
            'year': i.get('first_publish_year', 0)
        }
        livre.append(livre_info)
    return livre

