"""data_loader.py
This module provides a function to load preprocessed data for a book recommendation system.
It loads data from pickle files that contain popular books, user ratings, book details,
and similarity scores.
The data is expected to be stored in the 'output' directory.
Usage:
    popular_df, pt, books, similarity_scores = load_data()
"""

import pickle


def load_data():
    """Load preprocessed data from pickle files.
    Returns:
        popular_df (DataFrame): DataFrame containing popular books.
        pt (DataFrame): Pivot table of user ratings.
        books (DataFrame): DataFrame containing book details.
        similarity_scores (dict): Dictionary of similarity scores for books.
    This function loads the necessary data for the recommendation system from pickle files.
    It is assumed that the files are stored in the 'output' directory.
    The files include:
        - popular.pkl: Contains the most popular books.
        - pt.pkl: Contains the pivot table of user ratings.
        - books.pkl: Contains details of the books.
        - similarity_scores.pkl: Contains similarity scores for books.
    Usage:
        popular_df, pt, books, similarity_scores = load_data()

    """
    popular_df = pickle.load(open("output/popular.pkl", "rb"))
    pt = pickle.load(open("output/pt.pkl", "rb"))
    books = pickle.load(open("output/books.pkl", "rb"))
    similarity_scores = pickle.load(open("output/similarity_scores.pkl", "rb"))
    return popular_df, pt, books, similarity_scores
