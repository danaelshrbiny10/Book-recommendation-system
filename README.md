# 📚 Book Recommendation System
A content-based recommendation system that suggests similar books based on a given input using cosine similarity on user-book interaction data.

## 🚀 Features
- Recommend books based on a user's favorite title.

- Clean and intuitive Bootstrap-powered interface.

- Top 50 popular books displayed on the home page.

- Book metadata includes author, cover image, votes, and average rating.

- Handles invalid or not-found inputs gracefully.

## 🛠️ Tech Stack
- Python (Flask)

- Pandas, NumPy, Scikit-learn

- Bootstrap 4 for frontend design

- Pickle for model serialization

## 📁 Folder Structure

```bash
Book-Recommendation-System/
│
├── app.py                     # Flask backend
├── system.ipynb               # model notebook
├── data/                      # for dataset
│   ├── Books.csv         
│   ├── Ratings.csv         
│   ├── Users.csv         
├── templates/
│   ├── index.html         # Home page showing popular books
│   └── recommend.html     # Recommendation results page
├── output/                # Serialized model and data
│   ├── books.pkl
│   ├── pt.pkl
│   ├── similarity_scores.pkl
│   └── popular.pkl
├── requirements
│   ├── base.txt           # List of dependencies
└── README.md              # Project documentation
```

## 📦 Setup Instructions
1. Clone the repository
```bash
git clone https://github.com/danaelshrbiny10/Book-recommendation-system.git
cd book-recommendation-system
```

2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
```

3. Install dependencies
```bash
pip install -r requirements/base.txt
```

4. Run the application
```bash
python app.py
```
Visit `http://127.0.0.1:5000` in your browser.

## 📬 Contact
For questions or contributions, feel free to reach out at [danaelshrbiny55@gmail.com](mailto:danaelshrbiny55@gmail.com).


## 📝 License
This project is open-source under the [MIT License](./LICENSE).
