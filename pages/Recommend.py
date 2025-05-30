"""Book Recommender - Recommend Page"""

import streamlit as st
import numpy as np
from utils.data_loader import load_data

st.set_page_config(page_title="Book Recommender - Recommend", layout="wide")

st.title("🔍 Get Book Recommendations")

popular_df, pt, books, similarity_scores = load_data()

user_input = st.text_input("Enter a book title:", key="input_book")

if st.button("Get Recommendations") and user_input:
    """Get book recommendations based on user input.
    This function retrieves book recommendations based on the user's input title.
    Args:
        user_input (str): The title of the book entered by the user.
    Returns:
        None
    If the book is found in the dataset, it retrieves similar books based on precomputed similarity scores.
    If the book is not found, it displays a warning message.
    Displays the top 3 similar books with their images, titles, and authors.
    """
    try:
        index = np.where(pt.index == user_input)[0][0]
        sim_scores = list(enumerate(similarity_scores[index]))
        sim_scores_sorted = sorted(sim_scores, key=lambda x: x[1], reverse=True)

        threshold = 0.5
        filtered_similar_items = [
            item for item in sim_scores_sorted[1:] if item[1] >= threshold
        ]
        top_similar_items = filtered_similar_items[:3]

        st.subheader("📖 Recommendations:")
        cols = st.columns(3)
        for idx, (i, _) in enumerate(top_similar_items):
            temp_df = books[books["Book-Title"] == pt.index[i]].drop_duplicates(
                "Book-Title"
            )
            if not temp_df.empty:
                with cols[idx]:
                    st.image(temp_df["Image-URL-M"].values[0], width=150)
                    st.markdown(f"**{temp_df['Book-Title'].values[0]}**")
                    st.caption(temp_df["Book-Author"].values[0])
    except IndexError:
        st.warning(f"❗ Book '{user_input}' not found in the dataset.")
