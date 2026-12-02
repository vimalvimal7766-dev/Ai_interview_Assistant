import streamlit as st
from groq import Groq

st.set_page_config(page_title = "AI_Assistant")
st.title("AI ASSISTASNT")
st.caption("Created by Aadhithya K")

role = st.selectbox("Job Role",["Python Developer","Java Developer","Data Analyst","Full Stack Developer"])

key = st.secrets["Groq_API"]
client = Groq(api_key = key)

prompt = "Generate 5 Interview Questions For The Role of " + role

if st.button("Generate Response"):
  response = client.chat.completions.create(
    model = "openai/gpt-oss-120b",
    messages = [{"role" : "system",
                 "content" : "You're an 10 Years Expreienced Technical Interviewer"},
                {"role" : "user","content" : prompt}],
    temperature = 0.7)
  output = response.choices[0].message.content
  st.write(output)
