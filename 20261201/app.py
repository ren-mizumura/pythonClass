import streamlit as st
from PIL import Image

st.title('サプーアプリ')
st.caption('これはサプーの動画用のテストアプリです')
code = '''
import streamlit as st
 
st.title('サプーアプリ')
'''
st.code(code,language='python')

# 動画
st.video('https://www.youtube.com/watch?v=4nsTce1Oce8')