import pickle
import pandas as pd
import streamlit as st
from sklearn.metrics.pairwise import cosine_similarity

movies = pd.read_csv("data/movies.csv")

with open("models/genre_matrix.pkl", "rb") as f:
    genre_matrix = pickle.load(f)

print("Recommendation artifacts loaded successfully.")
def recommend_movies(movie_title):
    movie_index = movies[movies['title'] == movie_title].index[0]

    similarity = cosine_similarity(genre_matrix)

    similarity_scores = list(enumerate(similarity[movie_index]))

    similar_movies = sorted(
        similarity_scores,
        key=lambda x: x[1],
        reverse=True
    )[1:6]

    recommendations = []

    for index, score in similar_movies:
        recommendations.append(movies.iloc[index]['title'])

    return recommendations
st.title("Movie Recommendation System")

st.write("Select a movie to get similar movie recommendations.")

selected_movie = st.selectbox(
    "Choose a Movie",
    movies["title"].values
)

if st.button("Recommend"):
    recommendations = recommend_movies(selected_movie)

    st.subheader("Recommended Movies")

    for movie in recommendations:
        st.write(movie)