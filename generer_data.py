import pandas as pd
import numpy as np

# 1. Configuration : on veut 1000 lignes de données
nombre_de_mesures = 1000

# 2. Simulation de la Température (entre 30°C et 90°C)
# On utilise une distribution uniforme pour avoir toutes les plages
temperature = np.random.uniform(30, 90, nombre_de_mesures)

# 3. Simulation des Vibrations (entre 0.0 et 1.0 mm/s)
vibration = np.random.uniform(0.0, 1.0, nombre_de_mesures)

# 4. Création de la règle de "Panne" (La Logique de l'IA)
# On définit qu'une panne (1) arrive si :
# La température est > 75°C ET la vibration est > 0.7
panne = ((temperature > 75) & (vibration > 0.7)).astype(int)

# 5. Création du tableau final
df = pd.DataFrame({
    'temperature': np.round(temperature, 2), # On arrondit à 2 chiffres
    'vibration': np.round(vibration, 2),
    'panne': panne
})

# 6. Sauvegarde du fichier
df.to_csv('data_capteurs.csv', index=False)

print("✅ Fichier 'data_capteurs.csv' créé avec succès !")
print(df.head()) # Affiche les 5 premières lignes pour vérifier