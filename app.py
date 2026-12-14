import pickle
import streamlit as st
import requests
import time
from google import genai
from google.genai import types

st.set_page_config(
    page_title="CineRecommend",
    page_icon="🎬",
    layout="wide"
)

def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

        if data.get("poster_path"):
            return "https://image.tmdb.org/t/p/w500/" + data["poster_path"]
        else:
            return "https://via.placeholder.com/500x750?text=No+Poster"

    except requests.exceptions.RequestException as e:
        print("TMDB Error:", e)
        return "https://via.placeholder.com/500x750?text=No+Poster"
    

    
def recommend(movie):
    index = movies[movies['title'] == movie].index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
    recommended_movie_names = []
    recommended_movie_posters = []
    for i in distances[1:6]:
        # fetch the movie poster
        movie_id = movies.iloc[i[0]].movie_id
        recommended_movie_posters.append(fetch_poster(movie_id))
        recommended_movie_names.append(movies.iloc[i[0]].title)

    return recommended_movie_names,recommended_movie_posters


st.markdown("""
<h1 style='text-align:center; color:#E50914;'>
🎬 CineRecommend
</h1>

<h4 style='text-align:center; color:white;'>
Discover movies you'll love using Machine Learning
</h4>

<hr>
""", unsafe_allow_html=True)
movies = pickle.load(open('model/movie_list.pkl','rb'))
similarity = pickle.load(open('model/similarity.pkl','rb'))

movie_list = movies['title'].values
selected_movie = st.selectbox(
    "Type or select a movie from the dropdown",
    movie_list
)


if st.button("🎬 Show Recommendation"):

    with st.spinner("🎥 Finding the best movies for you..."):

        # Progress bar
        progress = st.progress(0)

        for i in range(100):
            time.sleep(0.01)      # Animation only
            progress.progress(i + 1)

        recommended_movie_names, recommended_movie_posters = recommend(selected_movie)

        progress.empty()

    st.success("✅ Recommendations Ready!")

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.text(recommended_movie_names[0])
        st.image(recommended_movie_posters[0])

    with col2:
        st.text(recommended_movie_names[1])
        st.image(recommended_movie_posters[1])

    with col3:
        st.text(recommended_movie_names[2])
        st.image(recommended_movie_posters[2])

    with col4:
        st.text(recommended_movie_names[3])
        st.image(recommended_movie_posters[3])

    with col5:
        st.text(recommended_movie_names[4])
        st.image(recommended_movie_posters[4])

st.markdown("---")


# ---------------- Chatbot Section (Gemini API) ----------------

st.markdown(
    "<h2 style='text-align:center;'>💬 Movie Chatbot</h2>",
    unsafe_allow_html=True
)

st.caption("Ask me anything about movies!")

GEMINI_API_KEY = st.secrets.get("GEMINI_API_KEY", "")

if not GEMINI_API_KEY:
    st.warning("Please configure your Gemini API key.")

else:
    client = genai.Client(
        api_key=GEMINI_API_KEY,
        http_options=types.HttpOptions(timeout=120000)
    )

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    # Display previous messages
    for role, message in st.session_state.chat_history:
        with st.chat_message(role):
            st.write(message)

    user_input = st.chat_input("Type your message...")

    if user_input:

        st.session_state.chat_history.append(
            ("user", user_input)
        )

        with st.chat_message("user"):
            st.write(user_input)

        # Prepare conversation context
        conversation = []

        for role, message in st.session_state.chat_history:
            conversation.append(
                f"{role}: {message}"
            )

        prompt = """
        You are CineRecommend, a friendly movie assistant.
        Answer questions about movies, actors, genres,
        recommendations and cinema.

        Conversation:
        """ + "\n".join(conversation)

        with st.chat_message("assistant"):

            try:
                with st.spinner("Thinking..."):

                    response = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=prompt
                    )

                    reply = response.text

                    if not reply:
                        reply = "I couldn't generate a response. Please try again."

                st.write(reply)

                st.session_state.chat_history.append(
                    ("assistant", reply)
                )

            except Exception as e:
                st.error(f"Gemini API Error: {str(e)}")

st.markdown(
"""
<div style='text-align:center;'>
Made with ❤️ by <b>Sham Pawar</b>
<br><br>
Movie data provided by TMDB
</div>
""",
unsafe_allow_html=True
)

