# Movie Recommendation System

A content-based movie recommendation system that recommends similar movies based on movie genres using TF-IDF and Cosine Similarity.

## Project Overview

This project uses content-based filtering to recommend movies similar to a movie selected by the user.

Movie genres are converted into numerical features using TF-IDF vectorization. Cosine Similarity is then used to measure the similarity between movies and return the top 5 recommendations.

## Features

- Content-based movie recommendation
- Genre-based movie feature preprocessing
- TF-IDF feature extraction
- Cosine Similarity for movie comparison
- Top 5 similar movie recommendations
- Interactive Streamlit web application

## Technologies Used

- Python
- Pandas
- Scikit-learn
- TF-IDF
- Cosine Similarity
- Streamlit
- Jupyter Notebook

## Project Structure

```text
movie_recommendation_system/
├── data/
│   ├── movies.csv
│   └── ratings.csv
├── models/
│   ├── genre_matrix.pkl
│   └── tfidf_vectorizer.pkl
├── notebooks/
│   └── movie_recommendation.ipynb
├── app.py
├── requirements.txt
└── README.md
```

## How It Works

1. Movie genre data is cleaned and preprocessed.
2. Genres are converted into numerical vectors using TF-IDF.
3. Cosine Similarity measures similarity between movies.
4. The selected movie is compared with all movies in the dataset.
5. The top 5 most similar movies are recommended.

## How to Run

1. Install the required libraries:

```bash
pip install -r requirements.txt
```

2. Run the Streamlit application:

```bash
streamlit run app.py
```

3. Select a movie from the dropdown and click **Recommend**.

## Dataset

This project uses the MovieLens Latest Small Dataset provided by GroupLens.

The recommendation system works only with movies available in the dataset.

## Limitations

- Recommendations are based only on movie genres.
- The system can recommend only movies present in the dataset.
- User preferences and viewing history are not considered.
- Movies with identical genre combinations may receive similar recommendation scores.

## Future Improvements

- Include movie descriptions, cast, and directors.
- Use average user ratings to improve recommendation ranking.
- Implement collaborative filtering.
- Integrate an external movie database API for newer movies.
- Add movie posters and additional movie information.

## Author

Vedhanth