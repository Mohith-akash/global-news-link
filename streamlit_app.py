import streamlit as st

st.set_page_config(page_title="Global News Intelligence", page_icon="🌍", layout="wide")
# The dashboard fills the whole page.
st.markdown("""<style>
header[data-testid="stHeader"] { display: none; }
.stApp { background: #0a0e17; }
.block-container { padding: 0 !important; max-width: 100% !important; }
iframe { height: 100vh !important; display: block; }
</style>""", unsafe_allow_html=True)
st.components.v1.iframe("https://leossii-global-news-intelligence.static.hf.space/", height=900, scrolling=True)
