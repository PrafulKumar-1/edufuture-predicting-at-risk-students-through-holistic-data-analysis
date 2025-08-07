
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns

# Generate synthetic student data
np.random.seed(42)
n_samples = 100

data = {
    'age': np.random.randint(15, 20, n_samples),
    'gender': np.random.choice(['Male', 'Female'], n_samples),
    'study_hours': np.random.randint(1, 10, n_samples),
    'attendance': np.random.randint(70, 100, n_samples),
    'extracurricular': np.random.choice([True, False], n_samples),
    'family_income': np.random.randint(30000, 100000, n_samples),
    'grades': np.random.choice(['A', 'B', 'C', 'D', 'F'], n_samples, p=[0.2, 0.3, 0.25, 0.15, 0.1]),
    'at_risk': np.random.choice([True, False], n_samples, p=[0.3, 0.7]) # 30% at risk
}

df = pd.DataFrame(data)

# Convert categorical features to numerical
df['gender'] = df['gender'].map({'Male': 0, 'Female': 1})
df['extracurricular'] = df['extracurricular'].astype(int)

# Create a target variable: 'at_risk' (True/False)
X = df[['age', 'gender', 'study_hours', 'attendance', 'extracurricular', 'family_income']]
y = df['at_risk']

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train a Random Forest Classifier model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Make predictions on the test set
y_pred = model.predict(X_test)

# Evaluate the model
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy}")

print("Classification Report:")
print(classification_report(y_test, y_pred))

cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt='d')
plt.title('Confusion Matrix')
plt.xlabel('Predicted')
plt.ylabel('Actual')
plt.show()

# Feature Importance
feature_importances = pd.Series(model.feature_importances_, index=X.columns)
feature_importances.nlargest(10).plot(kind='barh')
plt.title('Feature Importances')
plt.show()