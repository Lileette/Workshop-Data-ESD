import requests
from bs4 import BeautifulSoup


url = "http://quotes.toscrape.com/"
response = requests.get(url)

print("--- 2.2 TEST REQUESTS ---")
print("Code statut HTTP :", response.status_code)
print("Les 500 premiers caracteres du HTML brut :")
print(response.text[:500])
print("\n")


print("--- 2.3 TEST BEAUTIFULSOUP ---")
soup = BeautifulSoup(response.text, "html.parser")

print("Titre de la page :", soup.title.text)

quotes = soup.find_all("div", class_="quote")
print(f"Nombre de citations trouvees sur la page : {len(quotes)}")
print("\n")

if len(quotes) > 0:
    premier = quotes[0]
    texte = premier.find("span", class_="text").text.strip()
    auteur = premier.find("small", class_="author").text.strip()
    
    print("Premiere citation extraite avec succes :")
    print("Texte  :", texte)
    print("Auteur :", auteur)