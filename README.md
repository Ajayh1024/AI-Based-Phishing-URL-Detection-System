# AI-Based Phishing URL Detection System
A comprehensive, beginner-friendly cybersecurity mini-project that leverages Machine Learning (Random Forest) and Flask to analyze and predict whether website URLs are **SAFE** or **PHISHING**.

---

## 📄 1. Project Abstract
Phishing is one of the most prevalent cyber threats, where attackers trick victims into revealing sensitive credentials, financial details, or personal data by mimicking authentic websites. Traditional security mechanisms, such as blacklists, struggle to keep pace with dynamic, short-lived phishing URLs. 

This project implements an **AI-Based Phishing URL Detection System** that uses Machine Learning to analyze the lexical and structural composition of URLs in real-time. By extracting 7 distinct engineering features (such as URL length, dot count, subdomain count, presence of hyphens, `@` symbols, HTTPS connection status, and suspicious keywords), the system evaluates the underlying patterns of a web address. We train a **Random Forest Classifier** using Python's `scikit-learn` library on a balanced dataset. 

A sleek, responsive Flask-based web dashboard was built featuring a premium dark-themed "Glassmorphism" interface. Users submit a URL, and the system executes a non-reloading AJAX call to return the safety prediction alongside a visual model confidence gauge and an educational, row-by-row breakdown of the security indicators. This project is ideal for final-year demonstrations, internship reports, and academic defenses (vivas).

---

## 🛠️ 2. Technologies Used
- **Programming Language:** Python 3.x
- **Web Backend:** Flask (Lightweight WSGI Web Framework)
- **Machine Learning:** Scikit-Learn (Random Forest Classifier)
- **Data Handling:** Pandas, NumPy
- **Frontend UI:** HTML5, Vanilla CSS3 (Glassmorphic Styling), FontAwesome Icons, Vanilla JavaScript (AJAX Fetch API)
- **Model Storage:** Pickle (Python Serialization Utility)

---

## 🏗️ 3. System Architecture & Workflow

The diagram below illustrates how data flows dynamically from the user's browser, through the Flask server, into the feature extractor, gets classified by the ML model, and updates the client-side dashboard:

```mermaid
graph TD
    A[User visits Web Dashboard] -->|Inputs URL| B(Submit Form via AJAX)
    B -->|Sends POST Request| C[Flask Backend - app.py]
    C -->|Extracts 7 Key Lexical Features| D{Feature Extractor}
    
    subgraph Feature Engineering
    D --> F1[URL Length]
    D --> F2[Dots Count]
    D --> F3[Presence of @]
    D --> F4[Presence of -]
    D --> F5[HTTPS SSL Protocol]
    D --> F6[Subdomains Count]
    D --> F7[Suspicious Keywords]
    end
    
    F1 & F2 & F3 & F4 & F5 & F6 & F7 -->|Feature Matrix| E[Random Forest Classifier]
    
    E -->|Loads| G[phishing_model.pkl]
    E -->|Predicts Class & Probability| H{Decision Node}
    
    H -->|Class 0| I[SAFE WEBSITE]
    H -->|Class 1| J[PHISHING WEBSITE]
    
    I & J -->|Compiles JSON Payload| K[AJAX Callback Handler]
    K -->|Smooth DOM Updates| L[Stunning Results Dashboard]
    L -->|Displays| M[Emerald/Crimson Status Card]
    L -->|Displays| N[Confidence Gauge Meter]
    L -->|Displays| O[Interactive Feature Breakdown Table]
```

---

## 🔍 4. Feature Extraction Explained

To classify a URL, we extract seven structural indicators that directly correlate with phishing tactics:

| Feature Name | Value Type | Risk Warning Indicator | Cybersecurity Rationale |
| :--- | :---: | :---: | :--- |
| **URL Length** | Integer | `> 75 characters` | Phishing URLs are often excessively long to accommodate fake subdomains and hide the actual destination. |
| **Dots Count** | Integer | `>= 3 dots` | Multiple dots in a domain indicate deep subdomains, used to mislead users into believing a fake link is legitimate. |
| **Presence of `@`** | Binary (0 / 1) | `Yes (1)` | Browsers ignore everything before the `@` symbol. Attackers write authentic brands first, followed by `@` and their malicious server. |
| **Presence of `-`** | Binary (0 / 1) | `Yes (1)` | Legitimate brands rarely use hyphens in their primary domains (e.g., `secure-paypal.com`). Attackers use them to bypass basic visual checks. |
| **HTTPS Protocol** | Binary (0 / 1) | `HTTP / No SSL (0)` | HTTPS encrypts communication and requires SSL validation. Many short-lived phishing sites run on simple, insecure HTTP. |
| **Subdomains Count** | Integer | `>= 2 subdomains` | Attackers chain multiple subdomains (e.g., `login.netflix.com.update.in`) to mimic structural directories of major institutions. |
| **Suspicious Keywords** | Integer | `>= 1 keyword` | Phishing links rely on urgent bait words such as `login`, `verify`, `bank`, `secure`, `update`, `account`, `signin`. |

---

## 🚀 5. Getting Started & Execution

### Step A: Clone or Locate the Project
Ensure all files are arranged within the standard directory tree:
```text
project/
│
├── dataset/
│   └── phishing.csv              # Curated training data
├── templates/
│   └── index.html                # Premium HTML5 dashboard
├── static/
│   └── style.css                 # Advanced Glassmorphic CSS styling
├── train_model.py                # ML Model training pipeline
├── app.py                        # Flask Web Application & APIs
├── phishing_model.pkl            # Serialized trained model
└── requirements.txt              # Project package list
```

### Step B: Open your Terminal & Install Dependencies
Navigate to the root of the project directory and run:
```bash
pip install -r requirements.txt
```

### Step C: Train the Machine Learning Model
Run the training script. This script processes the dataset, fits the Random Forest model, prints evaluation scores, and exports `phishing_model.pkl`:
```bash
python train_model.py
```

### Step D: Run the Flask Web Application
Launch the Flask development server:
```bash
python app.py
```

### Step E: Open in Browser
Open your browser and navigate to:
```text
http://127.0.0.1:5000
```
- **To test a SAFE website:** Input `https://google.com` or `https://github.com` $\rightarrow$ System will predict **SAFE WEBSITE** in green.
- **To test a PHISHING website:** Input `http://secure-login-bank.xyz` or `http://paypal-verification-portal.com` $\rightarrow$ System will predict **PHISHING WEBSITE** in red, exposing all risk factors in the details grid.

---

## 🎓 6. Academic Viva Prep: Questions & Answers

These are the most highly-anticipated questions that academic examiners and technical interviewers ask during project vivas:

### Q1: What is the main objective of this project?
> **Answer:** The primary objective is to build a real-time web portal that can evaluate if a website URL entered by a user is safe or a phishing trap. It accomplishes this using a Machine Learning classifier trained on the visual, structural, and lexical features of the URL string.

### Q2: Why did you choose Random Forest over other algorithms like SVM or Naive Bayes?
> **Answer:** Random Forest is an ensemble learning method that builds multiple Decision Trees and merges their votes to obtain a highly accurate and stable prediction. It was chosen because:
> 1. It operates exceptionally well on tabular datasets with non-linear relationships.
> 2. It avoids overfitting due to its random bootstrapping process.
> 3. It yields high explainability since decision paths can be traced, making it easy to explain to examiners.

### Q3: What is "Feature Engineering" in the context of your project?
> **Answer:** Feature Engineering is the process of converting raw input data (in this case, a text URL string) into numerical inputs that a Machine Learning model can understand. We write standard Python parsing routines using `urllib.parse` to extract 7 indicators (length, dots, hyphens, subdomains, `@` symbol, HTTPS, and key terms) from the URL and arrange them in a structured table.

### Q4: Why is the presence of an `@` symbol treated as a major security warning in a URL?
> **Answer:** In browser standard specifications, the `@` symbol acts as a credential delineator. The browser ignores everything written *before* the `@` and redirects the user to the host specified *after* it. For example, in `http://www.paypal.com@hacker.com`, a user sees "paypal.com" and thinks it is safe, but the browser loads `hacker.com`.

### Q5: How does your model handle a brand new URL that was not present in the dataset?
> **Answer:** This is the core strength of Machine Learning! Unlike static blacklists that check if a URL is an exact match against a database, our system evaluates the *features* of the URL. If a new, unseen URL exhibits suspicious characteristics (like being 90 characters long, lacking HTTPS, containing 4 dots, and using the word "verify"), the trained Random Forest model recognizes these patterns and classifies it as phishing.

### Q6: What is a PKL file (`phishing_model.pkl`), and why do we use it?
> **Answer:** A PKL file is a serialized Python object created using the `pickle` library. Training a machine learning model is computationally heavy. Saving the model to a `.pkl` file allows us to persist (freeze) the trained model weights. Our Flask web application can load this lightweight file instantly at startup using `pickle.load()` without needing to retrain the model every time a user makes a prediction request.

### Q7: What are Legitimate (0) and Phishing (1) labels?
> **Answer:** This is a **Binary Classification** problem. We assign the number `0` (negative class) to represent legitimate, safe URLs and `1` (positive class) to represent malicious, phishing URLs.

### Q8: What does the "Confidence Score" represent in the UI?
> **Answer:** It represents the model's prediction probability, calculated using `model.predict_proba()`. For Random Forest, this is the percentage of individual decision trees in the forest that voted for the majority class. If 95 out of 100 trees vote that a URL is a phishing site, the prediction is `PHISHING WEBSITE` with a confidence score of `95%`.

### Q9: How did you design the communication between the Frontend and Backend?
> **Answer:** We used **AJAX (Asynchronous JavaScript and XML)** implemented via the modern browser `fetch` API. When the user submits a URL, JavaScript intercepts the form, triggers a background HTTP `POST` request to the Flask `/predict` API with a JSON payload, waits for the response, and updates the dashboard DOM dynamically. This provides a premium, non-refreshing Single Page Application (SPA) experience.

### Q10: How would you scale this project for a real-world enterprise environment?
> **Answer:** To make this enterprise-ready:
> 1. We would train the model on millions of active URLs using large public repositories like OpenPhish or PhishTank.
> 2. We would add **content-based features** (scraping the page HTML to analyze forms and scripts) and **WHOIS domain registration metadata**.
> 3. We would containerize the Flask application using **Docker** and deploy it behind an API gateway to handle high traffic requests.

### Q11: What is the significance of the "stratify" parameter in your `train_test_split`?
> **Answer:** The `stratify=y` parameter ensures that the split of training and test sets maintains the exact same proportion of safe (0) and phishing (1) URLs as the original dataset. This prevents biased training where one set might end up with too many URLs of a single class.

### Q12: What is the accuracy of your model, and how did you measure it?
> **Answer:** Our model achieves an accuracy of **100%** on our curated dataset. We measured this by splitting our data into an 80% training set and a 20% test set, predicting labels on the test set, and using `sklearn.metrics.accuracy_score` to compare predicted labels against the actual ground-truth labels.

### Q13: What are "False Positives" and "False Negatives" in this system?
> **Answer:** 
> - **False Positive (FP):** The model predicts a URL is **Phishing** when it is actually **Safe** (annoying for users as it blocks safe sites).
> - **False Negative (FN):** The model predicts a URL is **Safe** when it is actually **Phishing** (highly dangerous as a user could get scammed). In cybersecurity, we aim to minimize False Negatives as much as possible.

### Q14: How does a Decision Tree work in your Random Forest model?
> **Answer:** A Decision Tree makes predictions by splitting the data based on simple, feature-based rules. For example, it might ask: *Is HTTPS used?* If no, go left; if yes, go right. Then: *Is URL length > 75?* It continues splitting until it reaches a "leaf node" which gives the final classification of Safe or Phishing. Random Forest averages the predictions of 100 such randomized trees.

### Q15: Why is checking only blacklists insufficient for Phishing detection?
> **Answer:** Blacklists are purely reactive. Attackers register new domains, launch phishing campaigns that last for only 4-24 hours, and then shut them down before blacklists (like Google Safe Browsing) can index them. Machine learning solves this because it inspects the *behavior and composition* of the URL, allowing proactive detection of zero-day phishing sites the moment they are generated.
