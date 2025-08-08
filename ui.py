import streamlit as st
import requests
import google.generativeai as genai

# Correct API Key Configuration
genai.configure(api_key="AIzaSyDkqHB0LjhtZaiF_uTqQZnFeKPoCmwPCNA")
model = genai.GenerativeModel(model_name="gemini-2.0-flash")

st.title("🤖 Edutech Learning Platform")

# Add "Chat Tutor" to sidebar
selection = st.sidebar.selectbox("Choose the page", ["Submit Learning Data", "Recommendation", "Feedback", "Chat Tutor"])

if selection == "Submit Learning Data":
    st.header("Submit Learning Form")
    with st.form("submit form"):
        user_id = st.number_input("User Id", min_value=1, step=1)
        topic = st.selectbox("Topics", ["Algebra", "Trigonometry", "Statistics", "Calculus", "Limits", "Functions", "Derivatives", "Geometry", "Linear Equations"])
        time_spent = st.slider("Time Spent", 1, 100)
        quiz_score = st.slider("Quiz Score", 0, 100)
        preference = st.selectbox("Preference", ['Visual', 'Text', 'Audio', 'Interactive'])
        feedback = st.text_area("Feedback")
        rating = st.slider("Rating", 1, 5)
        submit = st.form_submit_button("Submit")
        
        if submit:
            datas = {
                "user_id": user_id,
                "topic": topic,
                "time_spent": time_spent,
                "quiz_score": quiz_score,
                "preference": preference,
                "feedback": feedback,
                "rating": rating
            }
            res = requests.post("http://127.0.0.1:8000/submit", json=datas)
            st.success(res.json()["Message"])

elif selection == "Feedback":
    st.header("Feedback Sentiment Analysis")
    feedback = st.text_area("Feedback")
    if st.button("Submit Feedback"):
        res = requests.post("http://127.0.0.1:8000/feedback", json={"feedback":feedback})
        st.write(res.json()["Feedback"])

elif selection == "Chat Tutor":
    st.header("AI Tutor ChatBot")
    prmt = st.text_input("Ask Your Doubts:")
    chat = model.start_chat(history=[])
    if st.button("Clear The Doubt"):
        res = chat.send_message(prmt)
        st.write("Tutor Response:")
        st.write(res.text)

elif selection == "Recommendation":
    user_id = st.number_input("Enter the User Id", min_value=1, step=1)
    if st.button("Recommend"):
        res = requests.get(f"http://127.0.0.1:8000/get_recomend/{user_id}")
        response = res.json()
        st.write("Recommended Topics:")
        st.write(response["recomand"])
