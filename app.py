import streamlit as st


# Set Streamlit page config
st.set_page_config(
    page_title="Book Recommender System 📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Style for larger font and cleaner layout
st.markdown("""
    <style>
        .main-title {
            font-size: 3rem !important;
            font-weight: 700;
        }
        .subtitle {
            font-size: 1.4rem;
            line-height: 1.6;
            margin-top: 1rem;
        }
        .social-icons {
            margin-top: 1.5rem;
        }
        .social-icons a {
            text-decoration: none;
            font-size: 1.1rem;
            margin-right: 20px;
            display: inline-flex;
            align-items: center;
            color: #1f77b4;
        }
        .social-icons svg {
            height: 1.2rem;
            width: 1.2rem;
            margin-right: 8px;
            fill: currentColor;
        }
    </style>
""", unsafe_allow_html=True)

# Title
st.markdown('<div class="main-title">📚 Book Recommender System</div>', unsafe_allow_html=True)

# Description
st.markdown("""
<div class="subtitle">
Welcome to the Book Recommender System an intelligent tool that helps you discover books you'll love based on your interests, reading history, or favorite titles.

This project is designed for book enthusiasts, data science learners, and developers looking to explore recommendation systems using collaborative filtering and content-based techniques.

👉 Use the sidebar to:
- 📚 View popular books on the <strong>Home</strong> page.
- 🔍 Get personalized recommendations on the <strong>Recommend</strong> page.
</div>
""", unsafe_allow_html=True)


# Social Links
st.markdown("---")
st.markdown("### 🔗 Connect with me:")
st.markdown("""
<div class="social-icons">
    <a href="https://github.com/danaelshrbiny10" target="_blank">
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16"><path d="M8 0C3.58 0 0 3.58 0 8a8 8 0 005.47 7.59c.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.5-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.01.08-2.12 0 0 .67-.21 2.2.82a7.67 7.67 0 012 0c1.53-1.03 2.2-.82 2.2-.82.44 1.11.16 1.92.08 2.12.51.56.82 1.28.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.01 8.01 0 0016 8c0-4.42-3.58-8-8-8z"/></svg>
        GitHub
    </a>
    <a href="https://dev.to/danaelshrbiny" target="_blank">
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 32 447.99999 448"><path d="M120.81 208.56a24.14 24.14 0 00-12.29 4.05v74.74a24.17 24.17 0 0012.29 4.05c12.63 0 22.82-11.13 22.82-41.43s-10.19-41.45-22.82-41.45zm327.19-88.55v239.98c0 35.35-28.65 64-64 64H64c-35.35 0-64-28.65-64-64V120.01c0-35.35 28.65-64 64-64h320c35.35 0 64 28.65 64 64zM154.75 248.5c0-32.87-12.51-56.28-45.08-56.28-7.65 0-16.06 1.9-24.06 5.23V165.8H58.64v151.89h27.06v-39.58a36.89 36.89 0 0023.97 8.36c31.87 0 45.08-26.21 45.08-56.28zm85.5 18.13c0-20.69-10.28-30.74-31.94-36.13l-11-2.61c-10.41-2.57-12.17-5.33-12.17-10.29 0-6.52 5.24-9.94 13.82-9.94 11.55 0 22.57 3.53 30.29 7.6l6.12-23.17c-7.56-3.78-18.72-7.6-33.02-7.6-28.2 0-46.64 14.69-46.64 38.44 0 21.17 15.18 31.56 35.57 36.58l10.41 2.53c10.28 2.53 13.58 5.69 13.58 11.11 0 6.52-5.24 11.11-15.18 11.11-13.14 0-26.77-4.69-36.37-10.09l-6.11 23.34c8.38 5.15 23.09 9.52 38.55 9.52 31.71 0 49.18-14.1 49.18-39.03zm103.36-68.33H316.4v46.92h30.1v27.38H316.4v47.3h-29.36V165.8h85.57z"/></svg>
        Dev.to
    </a>
    <a href="https://www.linkedin.com/in/danaelshrbiny/" target="_blank">
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 448 512"><path d="M100.28 448H7.4V148.9h92.88zm-46.44-341A53.61 53.61 0 010 53.58 53.64 53.64 0 0153.62 0a53.64 53.64 0 0153.6 53.58 53.61 53.61 0 01-53.6 53.42zM447.9 448h-92.4V302.4c0-34.7-12.4-58.4-43.5-58.4-23.7 0-37.7 16-43.9 31.4-2.3 5.4-2.8 13-2.8 20.6V448h-92.4s1.2-269.4 0-297.1h92.4v42.1c12.3-19 34.2-46.2 83.4-46.2 60.9 0 106.6 39.8 106.6 125.4V448z"/></svg>
        LinkedIn
    </a>
</div>
""", unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align:center; margin-top: 2rem; font-size: 0.9rem; color: #666;">
        👩‍💻 Created with ❤️ by <a href="mailto:danaelshrbiny55@gmail.com" style="color:#1f77b4; text-decoration:none;">Dana Elshrbiny</a><br>
    </div>
""", unsafe_allow_html=True)


