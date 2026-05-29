# 🎬 Movie Recommendation System

A machine learning web app that recommends movies based on user preferences using **Collaborative Filtering**.

Built with Python, Pandas, and Streamlit — deployed as a live interactive web application.



---

## 📌 What This Project Does

- Takes a movie you like as input
- Finds other users who rated that movie similarly
- Recommends 10 movies those users also enjoyed
- Displays results as a table and bar chart

---

## 🧠 How It Works (Collaborative Filtering)

Collaborative Filtering is a technique used by Netflix, Amazon, and Spotify.

The idea is simple:
- Build a **User-Movie Matrix** (610 users × 9719 movies)
- Find **correlation** between movies based on user ratings
- Recommend movies with the **highest correlation score**

No genre or movie metadata is used — the model learns purely from user behavior.

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python | Core programming language |
| Pandas | Data manipulation and matrix creation |
| NumPy | Mathematical computations |
| Matplotlib | Data visualization |
| Streamlit | Web app deployment |
| MovieLens 100K | Dataset (100,836 ratings) |

---

## 📁 Project Structure
Movie-Recommendation-System/
│
├── app.py                  # Main Streamlit web app
├── README.md               # Project documentation
├── requirements.txt        # Python dependencies
└── ml-latest-small/
├── ratings.csv         # User ratings data
├── movies.csv          # Movie titles and genres
└── ...
---




## 📊 Dataset

- **Source:** [MovieLens](https://grouplens.org/datasets/movielens/)
- **Size:** 100,836 ratings
- **Users:** 610
- **Movies:** 9,719
- **Rating Scale:** 0.5 to 5.0

---

## 📈 Results

The model successfully identifies movies with similar audience profiles:

**Input:** Toy Story (1995)
**Output:**
| Movie | Correlation |
|-------|------------|
| Toy Story 2 (1999) | 0.70 |
| Incredibles, The (2004) | 0.64 |
| Finding Nemo (2003) | 0.62 |
| Aladdin (1992) | 0.61 |

---

## 🔮 Future Improvements

- Add SVD (Matrix Factorization) for better accuracy
- Add user-based filtering (recommend based on similar users)
- Include movie posters using TMDB API
- Add genre-based filtering option
