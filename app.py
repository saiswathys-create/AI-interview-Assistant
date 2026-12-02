import streamlit as st
from groq import Groq
st.set_page_config(page_title="AI_Interview_Assist")
st.title("AI INTERVIEW ASSISTANT")
st.caption("created by Saiswathy")
role=st.selectbox("job role",
                  ["Python developer","Java Developer","Data Analyst","full stack developer"])
key = st.secrets["GROQ_API_KEY"].strip()
import hashlib

st.write(
    "Key fingerprint:",
    hashlib.sha256(key.encode()).hexdigest()[:10]
)
st.write("API key loaded:", bool(key))
st.write("API key length:", len(key))
client=Groq(api_key=key)
prompt="Generate 5 interview questions for the role of"+role
if st.button("Generate Response"):
    response=client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[{"role":"system","content":"You are a 20 experienced technical interviewer"},
    {"role": "user","content":prompt}],
    temperature=0.7)
    output=response.choices[0].message.content
    st.write(output)
