# andrea.galap-janis.hamani_projet_python
📚 Scraping de livres – Books to Scrape
Description

Ce projet est un scraper Python permettant de récupérer les informations de livres depuis le site Books to Scrape
.
Il permet de :

Scraper une catégorie spécifique choisie par l’utilisateur.

Récupérer pour chaque livre :

Titre

Prix

Note (étoiles)

Disponibilité en stock

URL de l’image

UPC (identifiant unique)

Catégorie

Télécharger toutes les images des livres dans un dossier dédié par catégorie.

Sauvegarder toutes les informations dans un fichier CSV.

Prérequis

Avant de lancer le projet, assurez-vous d’avoir installé les bibliothèques Python suivantes :

pip install requests pandas scrapy

Utilisation

Cloner ou télécharger le projet.

Exécuter le script Python :

python scrape_books.py


Entrer le nom de la catégorie à scraper lorsqu’on vous le demande.
Exemple :

nom category: Travel


Le script va :

Parcourir toutes les pages de la catégorie.

Récupérer toutes les informations de chaque livre.

Télécharger les images dans images/Travel/.

Créer un fichier CSV Travel.csv contenant toutes les données.

Organisation du projet
books_scraper/
│
├─ scrape_books.py          # Script principal
├─ images/                  # Dossier créé automatiquement pour les images
│   └─ Travel/              # Exemple de catégorie
└─ Travel.csv               # Exemple de fichier CSV généré

Fonctionnement du script

Récupération de la page principale → Pour obtenir toutes les catégories disponibles.

Vérification de la catégorie → Vérifie que la catégorie entrée existe.

Scraping des pages de la catégorie → Pour chaque page :

Extraction des informations visibles : titre, prix, note, stock, image.

Extraction de l’UPC en visitant chaque page de livre.

Téléchargement des images.

Création du CSV → Toutes les informations sont enregistrées dans un fichier CSV.
