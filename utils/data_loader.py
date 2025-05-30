import pickle

def load_data():
    popular_df = pickle.load(open('output/popular.pkl', 'rb'))
    pt = pickle.load(open('output/pt.pkl', 'rb'))
    books = pickle.load(open('output/books.pkl', 'rb'))
    similarity_scores = pickle.load(open('output/similarity_scores.pkl', 'rb'))
    return popular_df, pt, books, similarity_scores
