
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score
data = pd.read_csv("iris.csv")

# Display first 5 rows

print("First 5 Rows of Dataset:")

print(data.head())
X = data.iloc[:, :-1] # all columns except last

y = data.iloc[:, -1]
X_train, X_test, y_train, y_test = train_test_split(

X, y, test_size=0.2
, random_state=42

)
knn = KNeighborsClassifier(n_neighbors=3)

# Train the model

knn.fit(X_train, y_train)
y_pred = knn.predict(X_test)
print("\nPrediction Results:\n")


for i in range(len(y_test)):

 if y_test.iloc[i] == y_pred[i]:

  result = "Correct"

 else:

  result = "Wrong"


print(f"Actual: {y_test.iloc[i]} | Predicted: {y_pred[i]} | Result: {result}")
accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:", accuracy)