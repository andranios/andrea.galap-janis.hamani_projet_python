import os
import requests
import pandas as pd
from scrapy import Selector
from urllib.parse import urljoin

def parse_list_page(page_url, sel):  #votre code que vous m'avez donné
    products_urls = []
    for a in sel.css("article.product_pod h3 a"):
        href = a.attrib.get("href")
        if href:
            products_urls.append(urljoin(page_url, href))
    next_link = sel.css("li.next a::attr(href)").get()
    next_url = urljoin(page_url, next_link) if next_link else None
    return products_urls, next_url

def scrape_category(category_name): #pour bien tout scrappé et faire tout correctement
    base_url = "https://books.toscrape.com/" 
    #on va recuperer l'url des category pour pouvoir bien faire notre csv
    

    response = requests.get(base_url) #pour recup le html
    response.encoding = "utf-8" #pour que tout soit bien avec les accents bien mis
    sel = Selector(text=response.text)
    
    category_href = sel.css(f"ul.nav-list li ul li a::attr(href)").getall() #recup les liens des cate
    category_names = [c.strip() for c in sel.css("ul.nav-list li ul li a::text").getall()] #et les noms des cate
    
    if category_name not in category_names:
        print(f"Catégory '{category_name}'n'existe tout simplement pas")
        return #condition pour nous dire si j'ai tapé le bon nom
    
    category_index = category_names.index(category_name) #trouve index
    category_url = urljoin(base_url, category_href[category_index]) #on obtient maintenant le vrai lien de la category(le lien complet)
    
    #initialisation des listes
    all_titles = []
    all_prices = []
    all_ratings = []
    all_stock = []
    all_upc = []
    all_images = []

   
    images_dir = os.path.join("images", category_name.replace(" ", "_"))#avec ça on va crée un dossier pour chaque category demandé par exemple si on tape Travel on aura un dossier Travel dans le dossier iamges qui contiandra toutes les images de la cate
    os.makedirs(images_dir, exist_ok=True)
    

    next_url = category_url
    while next_url:
        response = requests.get(next_url)
        response.encoding = "utf-8"
        sel = Selector(text=response.text)
        #boucle pour parcourir toutes les pages
        
        
        book_links, next_url = parse_list_page(next_url, sel)# la on recupère le lien des livres et de la page suivante pour pouvoir faire la suite si il y a une page suivante
        
       #ces lignes vont nous servir à extraire les données
        titles = sel.css("article.product_pod h3 a::attr(title)").getall()
        prices = sel.css("article.product_pod p.price_color::text").getall()
        ratings = sel.css("article.product_pod p.star-rating::attr(class)").getall()
        stocks = [s.strip() for s in sel.css("article.product_pod p.instock.availability::text").getall() if s.strip()]
        image_urls = [urljoin(base_url, img) for img in sel.css("article.product_pod div.image_container img::attr(src)").getall()]
        
        
        upc_list = []
        for link in book_links:
            book_resp = requests.get(link)
            book_sel = Selector(text=book_resp.text)#pour le html
            upc = book_sel.css('table.table.table-striped tr:nth-child(1) td::text').get() #la on cible le upc pour l'extraitre des tables correspondantes
            upc_list.append(upc) #la on peu ajouter l'upc extrait dans la liste upc_list
        
        
        for i, img_url in enumerate(image_urls): #la je me suis aidé de l'ia pour compléte cette boucle car elle ne marchait pas
            img_response = requests.get(img_url)
            img_name = f"{titles[i].replace('/', '_').replace(' ', '_')}.jpg"
            img_path = os.path.join(images_dir, img_name)
            with open(img_path, "wb") as f:
                f.write(img_response.content)
        
        #la on ajoute les données extraites dans les listes correspondantes
        all_titles.extend(titles)
        all_prices.extend(prices)
        all_ratings.extend([r.split()[-1] for r in ratings])
        all_stock.extend(stocks)
        all_images.extend(image_urls)
        all_upc.extend(upc_list)
        
        print(f"la page est scrappé: {len(titles)} livres dans '{category_name}'") #je m'aide de ça pour savoir si il y a bien le bon nombre de livbres scrappés pour m'en assuré
    
    # ça c'est pour la création du Dataframe
    df = pd.DataFrame({
        "Titre": all_titles,
        "Prix": all_prices,
        "Note": all_ratings,
        "Stock": all_stock,
        "Image_URL": all_images,
        "Catégory": [category_name] * len(all_titles),
        "UPC": all_upc
    })
    
    #maintant on a la sauvegarde csv
    filename = f"{category_name.replace(' ', '_')}.csv"
    df.to_csv(filename, index=False, encoding="utf-8")
    print(f"Scraping fini '{category_name}' non du fichier: {filename}")

# la je fais un input pour nous demander la category que l'on veut scrappé
category = input("nom category: ")
scrape_category(category)
