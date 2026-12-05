import streamlit as st
from groq import Groq
st.set_page_config (page_title = "AI-Interview-Assistant")
st.title("AI INTERVIEW ASSISTANT")
st.caption("created by Saiswathy.R")
role = st.selectbox("job role",["python developer","java analyst","full stack developer"])
difficulty = st.selectbox("Difficulty",["Beginner", "Intermediate", "Advanced"])
with st.sidebar:
    st.title("My Portfolio")
    with st.expander("Tab 1 - My Profile", expanded=False):
        st.write("Name: Saiswathy.R")
        st.write("Year: 3rd Year")
        st.write("College: Sethu Institute of Technology")
        st.write("*Self Introduction:*")
        st.write("I am a third-year B.Tech Artificial Intelligence ""and Data Science student interested in Python, ""Artificial Intelligence and Machine Learning. ""I enjoy developing innovative projects and ""improving my technical skills.")
    with st.expander("Tab 2 - Project Description", expanded=False):
        st.write("*AI Interview Assistant*")
        st.write("This project is an AI-powered interview assistant ""developed using Python, Streamlit and Groq API. ""It generates technical interview questions based ""on the selected job role and difficulty level.")
key = st.secrets["GROQ_API_KEY"]
client = Groq(api_key = key)
model_choice = st.radio( "Select AI Model", ["OpenAI GPT-OSS 120B","OpenAI GPT-OSS 20B","Qwen 3.8 27B"])
model_options = {"OpenAI GPT-OSS 120B": "openai/gpt-oss-120b","OpenAI GPT-OSS 20B": "openai/gpt-oss-20b","Qwen 3.8 27B": "qwen/qwen3.8-27b"}
selected_model = model_options[model_choice]
prompt = (f"Generate 5 technical interview questions for the role of {role}. "f"The difficulty level should be {difficulty}. "f"Arrange the questions according to the selected difficulty level.")
if st.button("Generate Response"):
    with st.spinner("Generating interview questions... Please wait"):
        response = client.chat.completions.create(
            model=selected_model,
            messages=[{"role": "system","content": "You are a 10 years experienced Technical interviewer"},{"role": "user","content": prompt}],
            temperature=0.7
        )
        output = response.choices[0].message.content
        st.subheader("Generated Interview Questions")
        st.write(output)
