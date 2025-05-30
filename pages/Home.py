"""
Book Recommender System - Home Page
"""

import streamlit as st
from utils.data_loader import load_data

st.set_page_config(page_title="Book Recommender - Home", layout="wide")

st.title("📚 Top 50 Popular Books")

popular_df, _, _, _ = load_data()

for i in range(0, len(popular_df), 4):
    cols = st.columns(4)
    for j in range(4):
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
