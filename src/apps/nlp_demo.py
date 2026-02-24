import streamlit as st
import requests
import json

# App configuration
st.set_page_config(page_title="Telugu NLP Demo", page_icon="🐘")

st.title("🐘 Telugu NLP Interactive Demo")
st.markdown("""
This demo showcases the capabilities of our Telugu NLP project, including:
- **Sentiment Analysis**: Detect the mood of Telugu sentences.
- **POS Tagging**: Identify Part-of-Speech for each word.
- **Named Entity Recognition (NER)**: Extract persons, locations, and organizations.
""")

# Input section
text_input = st.text_area("Enter Telugu Text:", placeholder="ఉదాహరణ: హైదరాబాద్‌లో మోదీ గారు టాటా సంస్థ ప్రతినిధిని కలిశారు.")

# Settings
api_url = st.sidebar.text_input("API URL", value="http://localhost:8000/analyze")

if st.button("Analyze"):
    if not text_input:
        st.warning("Please enter some text.")
    else:
        try:
            with st.spinner("Analyzing..."):
                response = requests.post(api_url, json={"text": text_input})
                if response.status_code == 200:
                    data = response.json()
                    
                    # Display Sentiment
                    sentiment = data['sentiment']
                    st.subheader(f"Sentiment: {sentiment}")
                    if sentiment == "POSITIVE":
                        st.success("The sentiment is Positive!")
                    elif sentiment == "NEGATIVE":
                        st.error("The sentiment is Negative.")
                    else:
                        st.info("The sentiment is Neutral.")
                        
                    # Display Entities
                    if data['entities']:
                        st.subheader("Named Entities")
                        entities_df = [{"Entity": e['entity'], "Label": e['label']} for e in data['entities']]
                        st.table(entities_df)
                    else:
                        st.info("No named entities found.")
                        
                    # Display POS Tags
                    st.subheader("Part-of-Speech Tags")
                    pos_df = [{"Token": t['token'], "Tag": t['tag']} for t in data['pos_tags']]
                    st.dataframe(pos_df)
                    
                else:
                    st.error(f"API Error: {response.status_code}")
        except Exception as e:
            st.error(f"Error connecting to API: {e}. Make sure the FastAPI service is running.")

st.sidebar.markdown("---")
st.sidebar.info("Developed by Antigravity")
