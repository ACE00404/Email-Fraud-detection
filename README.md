# 📧 Email Fraud Detection

A machine learning project that classifies emails as **Spam** or **Not Spam**, paired with a simple **Tkinter desktop GUI** that lets you check a pasted email or fetch and scan emails directly from a Gmail inbox.

## ✨ Features

- **Text classification pipeline** — TF-IDF vectorization feeding into a choice of Logistic Regression, Linear SVC, or Bernoulli Naive Bayes classifiers.
- **Exploratory analysis** — class balance plots, a word cloud of frequent terms, confusion matrices, and classification reports for each model (see the notebook).
- **Desktop GUI app** (`FinalModel.py` / `v1.0.py`) built with Tkinter:
  - **Offline check** — paste any email text and get an instant Spam / Not Spam prediction.
  - **Online check** — log into a Gmail account via IMAP, fetch recent emails, and classify them automatically.
- **Pre-trained models** included as `.joblib` files so the GUI can run without retraining.

## 🛠️ Tech Stack

- **Python 3**
- **scikit-learn** — `TfidfVectorizer`, `LogisticRegression`, `LinearSVC`, `BernoulliNB`, pipelines & metrics
- **pandas / numpy** — data handling
- **nltk**, **nltp** — text preprocessing/cleaning
- **wordcloud**, **matplotlib**, **seaborn** — visualization
- **joblib** — model persistence
- **Tkinter** — desktop GUI
- **imaplib / email** — Gmail inbox fetching for the "online" check

## 📁 Project Structure

```
Email-Fraud-detection/
├── email_fraud detection.ipynb   # Full EDA + model training notebook
├── Model.py                      # Script version of the training pipeline
├── FinalModel.py                 # GUI app: offline paste-check + online Gmail fetch-check
├── v1.0.py                       # Earlier/simpler GUI version (offline check only)
├── test.py                       # Small script for sanity-checking the CSV
├── Fraud_email_.csv              # Dataset (bag-of-words word-count features + label)
├── model.joblib                  # Trained Logistic Regression pipeline
├── modelNB.joblib                # Trained Bernoulli Naive Bayes pipeline
└── requirements.txt              # Python dependencies (UTF-16 encoded)
```

## 📊 Model Performance

Reported in the training notebook on a held-out test split:

| Model | Accuracy | Notes |
|---|---|---|
| Logistic Regression | ~98.6% | Saved as `model.joblib` |
| Linear SVC | ~99.5% | Best performer, **not** saved to disk |
| Bernoulli Naive Bayes | ~92.2% | Saved as `modelNB.joblib` |

The GUI (`FinalModel.py`) loads both `model.joblib` and `modelNB.joblib` and flags an email as **Spam** if *either* model predicts spam.

## 🚀 Getting Started

### Prerequisites

- Python 3.9+
- pip

### Installation

```bash
git clone https://github.com/ACE00404/Email-Fraud-detection.git
cd Email-Fraud-detection
pip install -r requirements.txt
```

> Note: `requirements.txt` is UTF-16 encoded. If `pip install -r requirements.txt` complains about parsing it, re-save it as UTF-8 first (e.g. `iconv -f UTF-16LE -t UTF-8 requirements.txt -o requirements.txt`).

### Running the desktop app

```bash
python FinalModel.py
```

This opens a window with two options:
- **Enter Email** — paste raw email text and click **Test** for an instant prediction.
- **Fetch Emails** — enter Gmail credentials to pull recent messages from the inbox and classify them.

### Retraining the models

Open `email_fraud detection.ipynb` (or run `Model.py`) to reproduce the data cleaning, TF-IDF vectorization, model training, and evaluation steps, and regenerate the `.joblib` files.

## ⚠️ Known Issues & Limitations

- **Dataset/code mismatch:** `Fraud_email_.csv` in this repo is a pre-vectorized bag-of-words file (word-count columns + `Prediction`), but the training scripts (`Model.py`, the notebook) expect a raw-text CSV with `Text`/`Emails` and `Class`/`Prediction` columns. To retrain from scratch, source the raw-text version of the dataset the scripts were originally written against.
- **Best model isn't shipped:** the notebook shows Linear SVC scoring highest (~99.5%), but only the Logistic Regression and Naive Bayes models are persisted to `.joblib` files and used by the GUI.
- **Gmail credentials are handled in plaintext:** the "online" check in `FinalModel.py` logs into Gmail via IMAP using a plaintext username/password entered directly in the GUI. This will fail with normal Google accounts unless [App Passwords](https://support.google.com/accounts/answer/185833) are enabled, and credentials are not stored securely. Consider switching to OAuth2 before using this with a real inbox.
- **Hardcoded sender filter:** `FetchEmails()` currently only pulls messages from one specific hardcoded sender address — update this to fetch general inbox mail or make it configurable.
- **Missing `nltp` module:** `requirements.txt` lists `nltp==0.1.0`, a small text-cleaning helper used for preprocessing. Confirm it installs correctly in your environment, or swap in your own cleaning function based on `nltk`.

## 🗺️ Roadmap Ideas

- [ ] Fix the dataset/pipeline mismatch and retrain on consistent raw-text data
- [ ] Ship the best-performing model (Linear SVC) alongside or instead of the current ones
- [ ] Replace plaintext IMAP login with OAuth2 (e.g. Gmail API)
- [ ] Make the "online" fetch pull general inbox mail rather than one hardcoded sender
- [ ] Add unit tests around the preprocessing and prediction pipeline

## 📄 License

No license specified yet — consider adding one (e.g. MIT) if you plan to open source this project.
