# 📰 Fake News Detection using Machine Learning

## 📌 Project Overview

This project is a **Fake News Detection** web application built using **Machine Learning** and **Streamlit**. It predicts whether a given news article is **Real** or **Fake** by converting the input text into numerical features using **TF-IDF Vectorization** and classifying it with the **Multinomial Naive Bayes** algorithm.

The application provides a simple web interface where users can enter news text and instantly receive a prediction.

---

## 🚀 Features

* Predicts whether a news article is **Real** or **Fake**
* User-friendly interface built with **Streamlit**
* Uses **TF-IDF Vectorizer** for text feature extraction
* Uses **Multinomial Naive Bayes** for text classification
* Saves the trained model and vectorizer using **Joblib**

---

## 🛠️ Technologies Used

* Python
* Pandas
* Scikit-learn
* Streamlit
* Joblib

---

## 📂 Project Structure

```
Fake-News-Detection/
│
├── app.py                 # Streamlit application
├── train_model.py         # Model training script
├── all-data.csv           # Dataset
├── model.pkl              # Trained model
├── tfidf.pkl              # TF-IDF vectorizer
├── requirements.txt
├── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/Fake-News-Detection.git
```

### 2. Move into the project folder

```bash
cd Fake-News-Detection
```

### 3. Create a virtual environment (Optional)

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS**

```bash
python -m venv venv
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Train the Model

Run the training script:

```bash
python train_model.py
```

This generates:

* `model.pkl`
* `tfidf.pkl`

---

## ▶️ Run the Streamlit Application

```bash
streamlit run app.py
```

Open the browser and navigate to:

```
http://localhost:8501
```

---

## 📊 Machine Learning Workflow

1. Load the dataset
2. Split data into training and testing sets
3. Encode labels
4. Convert text into TF-IDF features
5. Train a Multinomial Naive Bayes classifier
6. Save the trained model and vectorizer
7. Predict whether new news text is Real or Fake

---

## 📈 Model

**Algorithm**

* Multinomial Naive Bayes

**Feature Extraction**

* TF-IDF Vectorizer

---

## 📸 Application Preview

```
👩‍💻 Fake News Detection 🕵️‍♀️

Enter the News and Check whether it is Real or Fake

------------------------------------------------

News:
[___________________________________________]

            [ Predict ]

Prediction:
✅ Real News

or

❌ Fake News
```

---

## 📌 Future Improvements

* Improve model accuracy using advanced algorithms
* Add confidence score for predictions
* Deploy on Streamlit Community Cloud
* Support multiple languages
* Add data visualization dashboard

---

## 👨‍💻 Author

**Vignesh M**

* Python Developer
* Machine Learning Enthusiast
* Generative AI Learner

---
