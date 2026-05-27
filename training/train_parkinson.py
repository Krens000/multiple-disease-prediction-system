import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score
import joblib
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

data_path = os.path.join(BASE_DIR, "data", "parkinsons.data")
model_path = os.path.join(BASE_DIR, "models", "parkinson_model.pkl")

os.makedirs(os.path.join(BASE_DIR, "models"), exist_ok=True)

df = pd.read_csv(data_path)

X = df.drop(["name", "status"], axis=1)
y = df["status"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = SVC()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))

joblib.dump(model, model_path)