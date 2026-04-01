# 🌸 KNN Iris Classification

This project demonstrates the implementation of the **K-Nearest Neighbors (KNN)** algorithm using Python and Scikit-learn to classify iris flower species.

---

## 📌 Overview

The Iris dataset is one of the most popular datasets in machine learning for classification tasks.  
In this project, we use the KNN algorithm to predict the species of iris flowers based on their physical features.

---

## ⚙️ Technologies Used

- Python 🐍
- Pandas 📊
- Scikit-learn 🤖

---

## 📊 Dataset Information

The dataset contains the following features:

- Sepal Length
- Sepal Width
- Petal Length
- Petal Width

### 🎯 Target Variable:
- Iris Setosa
- Iris Versicolor
- Iris Virginica

---

## 🚀 Steps Performed

1. Loaded the dataset using Pandas
2. Split data into training and testing sets
3. Applied KNN algorithm (k = 3)
4. Predicted results on test data
5. Compared predicted values with actual values
6. Calculated model accuracy

---

## 📈 Output

- Displays actual vs predicted values
- Shows whether prediction is correct or wrong
- Prints overall model accuracy

---

## 🧠 Algorithm Used

### K-Nearest Neighbors (KNN)
KNN is a simple and effective supervised learning algorithm used for classification.  
It classifies data points based on the majority class of their nearest neighbors.

---

## ▶️ How to Run the Project

1. Install required libraries:
   ```bash
   pip install pandas scikit-learn
2. Place the dataset file:
   iris.csv
3. Run the Python script:
   python knn_iris.py