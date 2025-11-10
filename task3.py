## Task 3: Predictive Analytics for Resource Allocation
## Dataset: Custom Breast Cancer Dataset

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score

# --- Load dataset ---
data = pd.read_csv("breast_cancer_data.csv")  # ensure your file name matches

# --- Preprocessing ---
# Drop any missing values just in case
data = data.dropna()

# Define features (X) and target (y)
X = data[["mean_radius", "mean_texture", "mean_perimeter", "mean_area", "mean_smoothness"]]
y = data["diagnosis"]

# --- Split the data ---
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# --- Train Model ---
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# --- Evaluate Model ---
y_pred = model.predict(X_test)

print("Accuracy:", round(accuracy_score(y_test, y_pred), 3))
print("F1 Score:", round(f1_score(y_test, y_pred), 3))
