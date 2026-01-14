import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

# 1. Charger les données du fichier CSV
df = pd.read_csv('data_capteurs.csv')

# 2. Séparer les caractéristiques (X) de la cible (y)
X = df[['temperature', 'vibration']]
y = df['panne']

# 3. Diviser en données d'entraînement et de test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# 4. Créer et entraîner le modèle (Random Forest est excellent pour les pannes)
model = RandomForestClassifier(n_estimators=100)
model.fit(X_train, y_train)

# 5. Sauvegarder le modèle entraîné
joblib.dump(model, 'modele_maintenance.pkl')
print("✅ Modèle entraîné et sauvegardé sous 'modele_maintenance.pkl'")