from typing import Any

import streamlit as st
import pickle
import pandas as pd
import requests


def fetch_poster(movies_id):
    try:
        url = f"https://api.themoviedb.org/3/movie/{movies_id}?api_key=aa30367af983b50a494f982ad8179877&language=en-US"
        response = requests.get(url)
        data = response.json()
        if "poster_path" in data and data["poster_path"]:
            return 'https://image.tmdb.org/t/p/w500/' + data['poster_path']
        else:
            return "https://via.placeholder.com/500x750?text=No+Poster+Available"
    except Exception:
        # if API fails or no poster found
        return "https://via.placeholder.com/500x750?text=Poster+Unavailable"


def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies: list[Any] = []
    recommended_movies_posters = []
    for i in movies_list:
        movie_id = i[0]
        # fetch poster
        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_movies_posters.append(fetch_poster(movie_id))
    return recommended_movies, recommended_movies_posters



movies_dict = pickle.load(open('movie_dict.pk1', 'rb'))
movies = pd.DataFrame(movies_dict)
similarity = pickle.load(open('similarity.pkl', 'rb'))


st.title('🎬 Movie Recommender System')

selected_movie_name = st.selectbox(
    '🎥 Select a movie to get recommendations:',
    movies['title'].values
)

if st.button('Recommend'):
    names, posters = recommend(selected_movie_name)

    # show recommendations with posters
    cols = st.columns(5)
    for col, name, poster in zip(cols, names, posters):
        with col:
            st.text(name)
            st.image(poster)

