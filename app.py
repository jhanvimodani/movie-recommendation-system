import warnings
warnings.filterwarnings('ignore')

import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

st.set_page_config(page_title="🎬 Movie Recommender", layout="centered")
st.title("🎬 Movie Recommendation System")
st.write("Built with Collaborative Filtering on MovieLens Dataset")

@st.cache_data
def load_data():
    ratings = pd.read_csv('ml-latest-small/ratings.csv')
    movies  = pd.read_csv('ml-latest-small/movies.csv')
    df      = ratings.merge(movies, on='movieId')
    matrix  = df.pivot_table(index='userId', columns='title', values='rating')
    counts  = df.groupby('title')['rating'].count()
    return matrix, counts

st.info("⏳ Loading data, please wait...")
movie_matrix, movie_counts = load_data()
st.success("✅ Data loaded! Ready to recommend.")

def recommend(movie_name, min_ratings=50):
    movie_ratings = movie_matrix[movie_name]
    similar       = movie_matrix.corrwith(movie_ratings).dropna()
    similar_df    = pd.DataFrame(similar, columns=['Correlation'])
    similar_df    = similar_df.join(movie_counts.rename('NumRatings'))
    similar_df    = similar_df[similar_df['NumRatings'] > min_ratings]
    result        = similar_df.sort_values('Correlation', ascending=False)[1:11]
    return result

movie_list     = sorted(movie_matrix.columns.tolist())
selected_movie = st.selectbox("🔍 Select a movie you like:", movie_list)
min_ratings    = st.slider("Minimum ratings filter:", 10, 200, 50)

if st.button("🎯 Get Recommendations"):
    with st.spinner("Finding similar movies..."):
        result = recommend(selected_movie, min_ratings)

    if result.empty:
        st.warning("Not enough data. Try lowering the slider.")
    else:
        st.success(f"Top 10 movies similar to **{selected_movie}**")
        st.dataframe(result.style.format({'Correlation': '{:.2f}', 'NumRatings': '{:.0f}'}))

        fig, ax = plt.subplots(figsize=(10, 4))
        result['Correlation'].plot(kind='bar', ax=ax, color='steelblue')
        ax.set_title(f'Movies Similar to {selected_movie}')
        ax.set_ylabel('Correlation Score')
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        st.pyplot(fig)

st.markdown("---")
st.caption("Made with ❤️ using Python, Pandas & Streamlit")