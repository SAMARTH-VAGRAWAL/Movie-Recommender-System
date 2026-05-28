import streamlit as st
import pandas as pd
import requests
import ast
import nltk

from nltk.stem.porter import PorterStemmer
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# -------------------------------
# Load datasets
# -------------------------------

movies = pd.read_csv('Data_set/tmdb_5000_movies.csv')
credits = pd.read_csv('Data_set/tmdb_5000_credits.csv')

movies = movies.merge(credits, on='title')


# -------------------------------
# Keep required columns
# -------------------------------

movies = movies[['movie_id', 'title', 'overview',
                 'genres', 'keywords', 'cast', 'crew']]

movies.dropna(inplace=True)


# -------------------------------
# Convert string lists to actual lists
# -------------------------------

def convert(obj):
    L = []

    for i in ast.literal_eval(obj):
        L.append(i['name'])

    return L


movies['genres'] = movies['genres'].apply(convert)
movies['keywords'] = movies['keywords'].apply(convert)


# -------------------------------
# Fetch top 3 cast members
# -------------------------------

def convert_cast(obj):

    L = []
    counter = 0

    for i in ast.literal_eval(obj):

        if counter != 3:
            L.append(i['name'])
            counter += 1

        else:
            break

    return L


movies['cast'] = movies['cast'].apply(convert_cast)


# -------------------------------
# Fetch director name
# -------------------------------

def fetch_director(obj):

    L = []

    for i in ast.literal_eval(obj):

        if i['job'] == 'Director':
            L.append(i['name'])
            break

    return L


movies['crew'] = movies['crew'].apply(fetch_director)


# -------------------------------
# Split overview into words
# -------------------------------

movies['overview'] = movies['overview'].apply(lambda x: x.split())


# -------------------------------
# Remove spaces
# -------------------------------

movies['genres'] = movies['genres'].apply(
    lambda x: [i.replace(" ", "") for i in x]
)

movies['keywords'] = movies['keywords'].apply(
    lambda x: [i.replace(" ", "") for i in x]
)

movies['cast'] = movies['cast'].apply(
    lambda x: [i.replace(" ", "") for i in x]
)

movies['crew'] = movies['crew'].apply(
    lambda x: [i.replace(" ", "") for i in x]
)


# -------------------------------
# Create tags
# -------------------------------

movies['tags'] = (
    movies['overview'] +
    movies['genres'] +
    movies['keywords'] +
    movies['cast'] +
    movies['crew']
)


# -------------------------------
# New dataframe
# -------------------------------

new_df = movies[['movie_id', 'title', 'tags']]

new_df['tags'] = new_df['tags'].apply(
    lambda x: " ".join(x)
)

new_df['tags'] = new_df['tags'].apply(
    lambda x: x.lower()
)


# -------------------------------
# Stemming
# -------------------------------

ps = PorterStemmer()


def stem(text):

    y = []

    for i in text.split():
        y.append(ps.stem(i))

    return " ".join(y)


new_df['tags'] = new_df['tags'].apply(stem)


# -------------------------------
# Vectorization
# -------------------------------

cv = CountVectorizer(
    max_features=5000,
    stop_words='english'
)

vectors = cv.fit_transform(new_df['tags']).toarray()


# -------------------------------
# Similarity matrix
# -------------------------------

similarity = cosine_similarity(vectors)


# -------------------------------
# Fetch movie poster TMDB banned in India
# -------------------------------

def fetch_poster(movie_id):

    try:
        url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=YOUR_API_KEY&language=en-US"
        response = requests.get(url, timeout=5)
        data = response.json()
        poster_path = data.get('poster_path')
        if poster_path:
            return "https://image.tmdb.org/t/p/w500/" + poster_path
        else:
            return "https://via.placeholder.com/300x450?text=No+Image"
    except:
        return "https://via.placeholder.com/300x450?text=Connection+Error"


# -------------------------------
# Recommendation function
# -------------------------------

def recommend(movie):

    index = new_df[new_df['title'] == movie].index[0]
    distances = sorted(
        list(enumerate(similarity[index])),
        reverse=True,
        key=lambda x: x[1]
    )
    recommended_movie_names = []
    # recommended_movie_posters = []
    
    for i in distances[1:6]:
        movie_id = new_df.iloc[i[0]].movie_id
        recommended_movie_names.append(
            new_df.iloc[i[0]].title
        )
        # recommended_movie_posters.append(
        #     fetch_poster(movie_id)
        # )

    return recommended_movie_names


# -------------------------------
# Streamlit UI
# -------------------------------

st.title('🎬 Movie Recommender System')

movie_list = new_df['title'].values

selected_movie = st.selectbox(
    "Type or select a movie from the dropdown",
    movie_list
)

if st.button('Show Recommendation'):

    recommended_movie_names = recommend(selected_movie)

    st.subheader("Recommended Movies")

    for movie in recommended_movie_names:
        st.write("🎬", movie)