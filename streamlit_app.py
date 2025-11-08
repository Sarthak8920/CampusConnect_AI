import streamlit as st
from firebase_connect import fetch_college_data
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(page_title="GLBITM Info CampusConnect AI", layout="centered")
st.title("🎓 GLBITM College CampusConnect AI")
st.caption("Realtime Answers from Firestore (Firebase)")

@st.cache_resource
def load_data():
    return fetch_college_data()

data = load_data()

def find_best_answer(user_query):
    pages = list(data.keys())
    texts = list(data.values())

    # Direct name match (e.g., "chairman" == doc name)
    for page in pages:
        if page.lower() in user_query.lower():
            return f"📄 From **{page.capitalize()}** section:\n\n{data[page]}"

    # TF-IDF fallback if no direct match
    vectorizer = TfidfVectorizer(stop_words="english")
    vectors = vectorizer.fit_transform([user_query] + texts)
    scores = cosine_similarity(vectors[0:1], vectors[1:]).flatten()

    best_idx = scores.argmax()
    if scores[best_idx] < 0.1:
        return "I'm sorry, I couldn’t find relevant info in the college database."
    
    page = pages[best_idx]
    return f"📄 From **{page.capitalize()}** section:\n\n{data[page]}"

# Streamlit chat UI
if "messages" not in st.session_state:
    st.session_state.messages = []

user_input = st.chat_input("Ask about chairman, package, or facilities:")

if user_input:
    with st.spinner("Searching college data..."):
        response = find_best_answer(user_input)
        st.session_state.messages.append({"user": user_input, "bot": response})

for chat in st.session_state.messages:
    st.write(f"**You:** {chat['user']}")
    st.info(f"{chat['bot']}")
