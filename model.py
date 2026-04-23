import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
import joblib

# Load dataset
df = pd.read_csv("US_graduate_schools_admission_parameters_dataset.csv")

# Preprocessing
df = df.drop(['Serial No.'], axis=1)

X = df.drop('Chance of Admit ', axis=1)
y = df['Chance of Admit ']

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Train model
model = RandomForestRegressor()
model.fit(X_train, y_train)

# Save model
joblib.dump(model, "model.pkl")

print("Model trained and saved!")