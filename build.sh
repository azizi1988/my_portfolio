#!/bin/bash

# Construire le script de build
echo "🚀 Début du build..."

# Installer les dépendances
pip install -r requirements.txt

# Aller dans le dossier du projet Django
cd my_portfolio/myportofolio

# Exécuter les migrations
python manage.py migrate

# Collecter les fichiers statiques
python manage.py collectstatic --noinput

echo "✅ Build terminé avec succès!!"