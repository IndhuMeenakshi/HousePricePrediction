# 🏠 House Price Prediction App
⭐ A machine learning project to predict house prices based on location and property features.
## 📌 Overview
This project demonstrates an end-to-end machine learning workflow including data preprocessing, feature engineering (city encoding), model training using Random Forest, and deployment with Streamlit.

This project predicts house prices based on:

* Area (sq ft)
* BHK (number of bedrooms)
* City

It uses a **Random Forest Machine Learning model** and is deployed using Streamlit.

---

## 🚀 Features

* 📍 City-based price prediction
* 📏 Area & BHK input
* 💰 Price estimation in Lakhs
* 📊 Price per sq ft calculation
* 🌐 Interactive web application

---

## 🛠 Technologies Used

* Python
* Pandas
* Scikit-learn
* Streamlit

---

## 📂 Project Structure

```
house-price-prediction/
│── train.py        # Model training
│── app.py          # Streamlit app
│── requirements.txt
│── README.md
│── .gitignore
```

---

## ⚙️ How to Run the Project

### Step 1: Install dependencies

```
pip install -r requirements.txt
```

---

### Step 2: Add dataset

Download dataset and place it in the project folder as:

```
data.csv
```

---

### Step 3: Train model

```
python train.py
```
After running, the following files will be generated:
- model.pkl
- columns.pkl
- scaler.pkl

### Step 4: Run application

```
streamlit run app.py
```

---

## 📊 Output

The app predicts:

* House price (in Lakhs)
* Price per square foot

---

## 📌 Example Use Case

User selects:

* Area = 1200 sq ft
* BHK = 2
* City = Chennai

➡️ App predicts estimated house price.

## 📸 Application Preview

<p align="center">
  <img src="app_preview.png" width="700"/>
</p>


---

## 🔮 Future Improvements

* Add more features (location, amenities)
* Improve UI design
* Deploy online for public access

---

## 👨‍💻 Author

Indhu Meenakshi N
