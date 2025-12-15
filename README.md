# 📩 Spam Message Classifier – Machine Learning Web App

A Machine Learning–based Spam Message Classification web application built using Python, Scikit-learn, and Flask.  
The application classifies SMS messages as Spam or Ham (Not Spam) using Natural Language Processing (NLP).

---

## 🚀 Features
- Classifies messages as Spam or Ham
- Uses TF-IDF for text feature extraction
- Implements Naive Bayes classification algorithm
- Simple Flask-based web interface
- Beginner-friendly and interview-ready project

---

## 🧠 Machine Learning Approach
- Dataset: UCI SMS Spam Collection Dataset
- Preprocessing: Label encoding (ham → 0, spam → 1)
- Feature Extraction: TF-IDF Vectorization
- Model: Multinomial Naive Bayes
- Evaluation Metric: Accuracy (~97%)

---

## 🛠️ Tech Stack
- Language: Python
- Libraries: Pandas, Scikit-learn
- Web Framework: Flask
- Frontend: HTML
- IDE: VS Code

---

## 📂 Project Structure

spam-classifier-web/
│
├── app.py                  # Flask application
├── model.py                # ML model and prediction logic
├── requirements.txt        # Project dependencies
│
├── dataset/
│   └── spam.csv            # Dataset
│
├── templates/
│   └── index.html          # Web UI
│
└── README.md               # Project documentation


---

## ▶️ How to Run the Project Locally

### 1. Clone the repository
```bash
git clone https://github.com/USERNAME/spam-classifier-web.git
cd spam-classifier-web

2. Create and activate virtual environment
python -m venv venv

Windows
venv\Scripts\activate

3. Install dependencies
pip install -r requirements.txt

4. Run the Flask application
python app.py

5. Open in browser
http://127.0.0.1:5000

🧪 Example

Input Message

Congratulations! You have won a free iPhone.


Output

Prediction: SPAM

🎯 Learning Outcomes

Text preprocessing and classification using ML

TF-IDF feature extraction

Naive Bayes model training

Flask web application integration

Real-world project structuring for GitHub

💡 Future Improvements

Save and load trained model using Pickle

Add confidence score to predictions

Improve UI with CSS

Deploy application using Render or Railway

Extend to email spam detection

🧑‍💻 Author

Siddhaant Verma
B.Tech – Computer & Communication Engineering

📜 License

This project is for educational and learning purposes only.