# ML-based RealEstate House Price Predictor

A beginner Machine Learning project that predicts Mumbai house prices using Linear Regression.

This project uses real Mumbai real-estate data and predicts house prices based on:

* BHK
* Area (sqft)
* Property type
* Region/locality

---

# Features

* Real Mumbai housing dataset
* Data preprocessing
* Label Encoding
* Linear Regression model
* House price prediction
* Beginner-friendly ML workflow

---

# Tech Stack

* Python
* Pandas
* NumPy
* Scikit-learn

---

# Project Structure

```text
ML-based-RealEstate-house-price-predictor/
│
├── Mumbai House Prices.csv
├── main.py
├── README.md
```

---

# Dataset

The project uses a Mumbai housing dataset containing:

| Column     | Description              |
| ---------- | ------------------------ |
| bhk        | Number of bedrooms       |
| type       | Apartment/Villa          |
| locality   | Property locality        |
| area       | Area in square feet      |
| price      | House price              |
| price_unit | Lakh/Crore               |
| region     | Mumbai region            |
| status     | Ready/Under Construction |
| age        | Property age             |

---

# How the ML Model Works

The model learns patterns from existing house listings.

Example:

| Region  | BHK | Area | Price  |
| ------- | --- | ---- | ------ |
| Andheri | 2   | 850  | 2 Cr   |
| Powai   | 3   | 1200 | 3.5 Cr |

Then it predicts prices for new houses.

Example:

Input:

* 2 BHK
* 850 sqft
* Apartment
* Andheri West

Output:

* Estimated house price

---

# Machine Learning Workflow

## 1. Load Dataset

Dataset is loaded using Pandas.

## 2. Data Cleaning

* Removes missing values
* Converts Lakhs to Crores

## 3. Encoding

Machine Learning models understand numbers only.

Text values like:

* Andheri West
* Apartment

are converted into numerical values using Label Encoding.

## 4. Train/Test Split

Dataset is divided into:

* 80% Training Data
* 20% Testing Data

Training data teaches the model.
Testing data checks prediction accuracy.

## 5. Linear Regression Training

The model learns relationships between:

* BHK
* Area
* Region
* Property Type

and house price.

## 6. Prediction

The trained model predicts estimated house prices.

---

# How to Run the Project

## Step 1 — Clone Repository

```bash
git clone https://github.com/neelstar8/ML-based-RealEstate-house-price-predictor.git
```

## Step 2 — Open Project Folder

```bash
cd ML-based-RealEstate-house-price-predictor
```

## Step 3 — Create Virtual Environment

```bash
python3 -m venv venv
```

## Step 4 — Activate Virtual Environment

### Mac/Linux

```bash
source venv/bin/activate
```

### Windows

```bash
venv\Scripts\activate
```

---

## Step 5 — Install Dependencies

```bash
pip install pandas numpy scikit-learn
```

---

## Step 6 — Run Project

```bash
python main.py
```

or

```bash
python3 main.py
```

---

# Example Prediction

The model currently predicts:

* 2 BHK
* Apartment
* 850 sqft
* Andheri West

Example output:

```text
Predicted House Price (Crores): 2.34
```

---

# Understanding Test Data

The dataset is divided into:

| Data Type     | Purpose                              |
| ------------- | ------------------------------------ |
| Training Data | Used to teach the model              |
| Test Data     | Used to evaluate prediction accuracy |

Code used:

```python
train_test_split(X, y, test_size=0.2)
```

This means:

* 80% data → training
* 20% data → testing

---

# Current Limitations

This model predicts estimated current market prices only.

It does NOT:

* predict future prices
* understand legal issues
* understand exact building quality
* understand floor/view/amenities

The model learns only from dataset patterns.

---

# Future Improvements

Possible upgrades:

* Streamlit web app
* Deep learning model
* Future price forecasting
* Interactive UI
* AI chatbot
* Map integration
* Real-estate investment analyzer
* Android app integration

---

# Auth
