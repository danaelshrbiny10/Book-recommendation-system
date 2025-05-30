"""
Book Recommender System - Home Page
"""

import streamlit as st
from utils.data_loader import load_data

st.set_page_config(page_title="Book Recommender - Home", layout="wide")

st.title("📚 Top 50 Popular Books")

popular_df, _, _, _ = load_data()

for i in range(0, len(popular_df), 4):
    """Display popular books in rows of 4 with images, titles, authors, and ratings.
    This function iterates through the popular books DataFrame and displays them in a grid format.
    Args:
        popular_df (DataFrame): DataFrame containing popular books with columns 'Image-URL-M', 'Book-Title', 'Book-Author', 'avg_rating', and 'num_ratings'.
    Returns:
        None
    Displays the popular books in a grid layout using Streamlit columns.
    Each row contains 4 books with their images, titles, authors, and average ratings.
    The images are displayed with a width of 150 pixels.
    The function uses Streamlit's columns feature to create a responsive layout.
    The books are displayed in groups of 4 per row, with each book showing its image, title, author, and average rating.
    """
    cols = st.columns(4)
    for j in range(4):
        """Display each book in the corresponding column.
        Args:
            i (int): The starting index for the current row of books.
            j (int): The index of the current book in the row.
        Returns:
            None
        Displays the book image, title, author, and average rating in the specified column.
        """
        # Check if the index is within the bounds of the DataFrame
        # to avoid IndexError when accessing elements
        if i + j < len(popular_df):
            with cols[j]:
                st.image(popular_df["Image-URL-M"].iloc[i + j], width=150)
                st.markdown(f"**{popular_df['Book-Title'].iloc[i + j]}**")
                st.caption(f"{popular_df['Book-Author'].iloc[i + j]}")
                st.text(
                    f"⭐ {popular_df['avg_rating'].iloc[i + j]} ({popular_df['num_ratings'].iloc[i + j]} votes)"
                )
