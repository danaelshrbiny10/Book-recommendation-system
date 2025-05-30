# 📚 Book Recommendation System
[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org) [![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat&logo=streamlit&logoColor=white)](https://streamlit.io/) [![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat&logo=pandas&logoColor=white)](https://pandas.pydata.org/) [![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat&logo=numpy&logoColor=white)](https://numpy.org/) [![Scikit-learn](https://img.shields.io/badge/Scikit--learn-F7931E?style=flat&logo=scikit-learn&logoColor=white)](https://scikit-learn.org/) ![Pickle](https://img.shields.io/badge/Pickle-serialization-green)



A content-based recommendation system that suggests similar books based on a given input using cosine similarity on user-book interaction data.

## 🚀 Features
- Recommend books based on a user's favorite title.

- Clean and intuitive streamlit-powered interface.

- Top 50 popular books displayed on the home page.

- Book metadata includes author, cover image, votes, and average rating.

- Handles invalid or not-found inputs gracefully.

## 🛠️ Tech Stack
- Python

- Pandas, NumPy, Scikit-learn

- stramlit for frontend design

- Pickle for model serialization

## 📁 Folder Structure

```bash
Book-Recommendation-System/
│
├── app.py                     
├── system.ipynb               # model notebook
├── data/                      # for dataset
│   ├── Books.csv         
│   ├── Ratings.csv         
│   ├── Users.csv         
├── pages/
│   ├── Home.py            # Home page showing popular books
│   └── Recommend.py       # Recommendation results page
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
streamlit run app.py
```
Visit `http://localhost:8501/` in your browser.

## 📬 Contact
For questions or contributions, feel free to reach out at [danaelshrbiny55@gmail.com](mailto:danaelshrbiny55@gmail.com).


## 📝 License
This project is open-source under the [MIT License](./LICENSE).
