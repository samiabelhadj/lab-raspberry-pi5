#!/bin/bash
set -e

echo "Redémarrage de l'application..."
sudo systemctl restart app-lab
sleep 2

if curl -fs http://127.0.0.1/ > /dev/null; then
    echo "OK : l'application répond."
else
    echo "ERREUR : l'application ne répond pas."
    exit 1
fi
