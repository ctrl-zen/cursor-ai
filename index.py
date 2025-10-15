from datetime import datetime

# Afficher l'heure actuelle
heure_actuelle = datetime.now()
print(f"Heure actuelle : {heure_actuelle.strftime('%H:%M:%S')}")
print(f"Date et heure complètes : {heure_actuelle.strftime('%d/%m/%Y %H:%M:%S')}")
