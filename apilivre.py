
import requests

url='https://openlibrary.org/search.json'

def TrouverLivre(ter="dune"):
    try:
        parms={'title': ter, 'author': '', 'limit': 5}
        response=requests.get(url, params=parms, timeout=5)
        if response.status_code == 200:
            livre_info=response.json()["results"][0]
            print("Titre:" + livre_info['title'])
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
    for livre in response.json()["docs"]:
        livre_info = {
            'title': livre.get('title', 'N/A'),
            'author': livre.get('author_name', ['N/A']),
            'year': livre.get('first_publish_year', 'N/A')
        }
        livre.append(livre_info)
    return livre


