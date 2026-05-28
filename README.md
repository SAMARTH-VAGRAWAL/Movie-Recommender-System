# 🎬 Movie Recommender System

A Content-Based Movie Recommender System built using Python, NLP, and Streamlit.

The system recommends similar movies based on movie metadata such as genres, keywords, cast, crew, and overview using cosine similarity.

---

# 🚀 Features

* Movie recommendation based on content similarity
* Interactive Streamlit web application
* NLP preprocessing and stemming
* Cosine similarity based recommendation engine
* Clean and responsive UI

---

# 🛠️ Tech Stack

* Python
* Pandas
* Scikit-learn
* NLTK
* Streamlit

---

# 📂 Dataset

TMDB 5000 Movie Dataset:

* tmdb_5000_movies.csv
* tmdb_5000_credits.csv

---

# ⚙️ How It Works

1. Movie metadata is preprocessed
2. Tags are generated using:

   * genres
   * keywords
   * cast
   * crew
   * overview
3. Text stemming is applied using NLTK
4. CountVectorizer converts text into vectors
5. Cosine similarity calculates similarity between movies
6. Similar movies are recommended

---

# ▶️ Run Locally

Clone the repository:

```bash
git clone https://github.com/SAMARTH-VAGRAWAL/Movie-Recommender-System.git
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Streamlit app:

```bash
streamlit run app2.py
```

---

# 📸 Demo

Select a movie from the dropdown and get top recommended similar movies instantly.

---

# 📌 Future Improvements

* Add movie posters
* Deploy on Streamlit Cloud
* Add filtering by genre
* Improve recommendation quality using advanced NLP models

---

# 👨‍💻 Author

Samarth Agrawal
