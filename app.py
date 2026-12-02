import streamlit as st
from groq import Groq

st.set_page_config(page_title = "Aphrodite Ai")
st.title("Aphrodite Ai")
st.caption("created by vimal")

role = st.selectbox("Job Role",["Python Developer","Java Developer","Data Analyst","Full Stack Developer"])

key =st.secrets("Groq_Api")
client = Groq(api_key = key)

prompt = "Generate 5 Interview questions for the Role of " +role

if st.button("Generate response"):
   response = client.chat.complete.create(
     model ="openai/gpt-oss-20b",
     messages = [{"role" :"system",
                  "content" :"you're an 10 years Experienced Technical Interview"},
                 {"role" : "user","content": prompt}],
     temperature =0.7)
    output = response.choices[0].message.content
   st.write(output)
