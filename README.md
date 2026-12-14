# 🎬 CineRecommend – Movie Recommendation System with AI Chatbot

CineRecommend is an interactive movie recommendation web application built using Python and Streamlit. It uses **Content-Based Filtering** to recommend movies based on similarity between movie features.

The application also integrates the **Gemini AI API** to provide a conversational movie assistant, allowing users to ask movie-related questions and explore recommendations.

## ✨ Features

- **Movie Recommendations:** Get five movie recommendations based on your selected movie.
- **Content-Based Filtering:** Uses CountVectorizer and Cosine Similarity to calculate movie similarities.
- **Interactive Interface:** Simple and user-friendly interface developed using Streamlit.
- **Movie Posters:** Fetches movie posters dynamically using the TMDB API.
- **AI Movie Chatbot:** Integrated with Gemini API to answer movie-related questions.
- **Chat History:** Maintains previous messages during the Streamlit session.

## 🖥️ Application Screenshots

### 1. Movie Recommendations

![Movie Recommendations](screenshots/Home.png)
![Movie Recommendations](screenshots/Home 2.png)

### 2. AI Movie Chatbot

![Gemini AI Chatbot](screenshots/ChatBot.png)


## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Streamlit | Web application interface |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Scikit-learn | CountVectorizer and Cosine Similarity |
| Pickle | Saving and loading trained recommendation data |
| TMDB API | Fetching movie posters |
| Gemini API | AI-powered movie chatbot |
| Git & GitHub | Version control |

## ⚙️ How It Works

### 1. Movie Recommendation System

The application uses Content-Based Filtering.

1. Loads movie information from the TMDB 5000 Movies dataset.
2. Processes movie features to create a combined representation.
3. Uses **CountVectorizer** to convert text features into numerical vectors.
4. Calculates similarity between movies using **Cosine Similarity**.
5. Finds the five most similar movies based on the selected movie.
6. Fetches and displays movie posters using the TMDB API.

### 2. AI Movie Chatbot

The application integrates Google's Gemini API to provide a conversational movie assistant.

- Accepts movie-related questions from users.
- Generates natural-language responses.
- Maintains conversation history during the session.

## 📂 Project Structure

```text
CineRecommend/
│
├── app.py
│
├── model/
│   ├── movie_list.pkl
│   └── similarity.pkl
│
├── .streamlit/
│   └── secrets.toml.example
│
├── screenshots/
│   ├── home.png
│   ├── recommendations.png
│   └── chatbot.png
│
├── tmdb_5000_movies.csv
├── tmdb_5000_credits.csv
├── requirements.txt
├── .gitignore
├── .gitattributes
└── README.md
```

## 🚀 Installation and Setup

### Prerequisites

- Python 3.10 or compatible version
- Git
- Gemini API key
- TMDB API key

### Step 1: Clone the Repository

```bash
[git clone YOUR_GITHUB_REPOSITORY_URL](https://github.com/shampawar02/CineRecommend.git)
```

### Step 2: Navigate to the Project Directory

```bash
cd CineRecommend
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure API Keys

Create a file named `secrets.toml` inside the `.streamlit` directory.

```text
.streamlit/secrets.toml
```

Add your API keys:

```toml
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
TMDB_API_KEY = "YOUR_TMDB_API_KEY"
```

**Important:** Never upload your actual `secrets.toml` file or expose your API keys on GitHub.

You can obtain API keys from:

- [Google AI Studio – Gemini API](https://aistudio.google.com/)
- [The Movie Database – TMDB](https://www.themoviedb.org/)

### Step 6: Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 📊 Dataset

This project uses the TMDB 5000 Movie Dataset, which contains movie information and credits.

Dataset files:

- `tmdb_5000_movies.csv`
- `tmdb_5000_credits.csv`

## 🔮 Future Improvements

- Improve personalized movie recommendations.
- Add filters for genre, language, and release year.
- Improve chatbot context and recommendation capabilities.
- Add user ratings and feedback.
- Deploy the application online.

## 🙏 Acknowledgements

- [The Movie Database (TMDB)](https://www.themoviedb.org/) for movie data and posters.
- [Google Gemini](https://ai.google.dev/) for AI chatbot capabilities.
- [Streamlit](https://streamlit.io/) for the web application framework.
- [Scikit-learn](https://scikit-learn.org/) for machine learning utilities.

## 👨‍💻 Author

**Sham Pawar**

Artificial Intelligence and Data Science Student

---

⭐ If you find this project interesting, consider giving it a star on GitHub!
