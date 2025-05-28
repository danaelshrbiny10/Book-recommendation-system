"""
app.py

Flask web application for a Book Recommender System.

Loads preprocessed data from pickle files including popular books, 
pivot table, book details, and similarity scores. 

Provides routes for:
- Homepage displaying popular books.
- Recommendation page with search input.
- Recommendation result page showing similar books based on user input.

"""

from flask import Flask, render_template, request
import pickle
import numpy as np

# Load data from pickle files
popular_df = pickle.load(open('output/popular.pkl', 'rb'))
pt = pickle.load(open('output/pt.pkl', 'rb'))
books = pickle.load(open('output/books.pkl', 'rb'))
similarity_scores = pickle.load(open('output/similarity_scores.pkl', 'rb'))

app = Flask(__name__)


@app.route('/')
def index():
    """
    Render the homepage displaying the top popular books.

    Passes book titles, authors, images, votes, and ratings to the template.
    """
    return render_template(
        'index.html',
        book_name=list(popular_df['Book-Title'].values),
        author=list(popular_df['Book-Author'].values),
        image=list(popular_df['Image-URL-M'].values),
        votes=list(popular_df['num_ratings'].values),
        rating=list(popular_df['avg_rating'].values)
    )


@app.route('/recommend')
def recommend_ui():
    """
    Render the book recommendation page with a search input form.

    Does not pass any recommendation data initially.
    """
    return render_template('recommend.html')


@app.route('/recommend_books', methods=['POST'])
def recommend():
    """
    Process the submitted book title from the user and return recommended books.

    - Checks if the user input exists in the pivot table index.
    - If the book is not found, returns a warning message.
    - If found, computes the top 4 most similar books using similarity scores.
    - Passes recommendation data (title, author, image) to the template.
    """

    user_input = request.form.get('user_input')
    try:
        index = np.where(pt.index == user_input)[0][0]
    except IndexError:
        return render_template('recommend.html', message=f"Book '{user_input}' not found.", data=[])

    # Get similarity scores and sort descending
    sim_scores = list(enumerate(similarity_scores[index]))
    sim_scores_sorted = sorted(sim_scores, key=lambda x: x[1], reverse=True)

    # Define similarity threshold
    threshold = 0.5

    # Filter by threshold, exclude the input book itself (first element)
    filtered_similar_items = [item for item in sim_scores_sorted[1:] if item[1] >= threshold]

    # Limit to top 3 results only
    top_similar_items = filtered_similar_items[:3]

    data = []
    for i in top_similar_items:
        temp_df = books[books['Book-Title'] == pt.index[i[0]]].drop_duplicates('Book-Title')
        if not temp_df.empty:
            item = [
                temp_df['Book-Title'].values[0],
                temp_df['Book-Author'].values[0],
                temp_df['Image-URL-M'].values[0]
            ]
            data.append(item)

    if not data:
        return render_template('recommend.html', message="No sufficiently similar books found.", data=[])

    return render_template('recommend.html', data=data)


if __name__ == '__main__':
    app.run(debug=True)
