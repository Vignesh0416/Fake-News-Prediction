import streamlit as st
import joblib
model = joblib.load(r"C:\Users\Vignesh16\OneDrive\文档\ML\Linear_Regression\Project\model.pkl")
vector = joblib.load(r"C:\Users\Vignesh16\OneDrive\文档\ML\Linear_Regression\Project\tfidf.pkl")
st.title('👩‍💻 Fake News Detection 🕵️‍♀️')
st.write('Enter the News and Check is it Real or Fake')
news=st.text_input('Enter the News')
if st.button('Predict'):
    if news.strip()=='':
        st.warning('Please Enter News to Predict')
    else:
        convert=vector.transform([news])
        pred=model.predict(convert)
        Result = "Real News👌" if pred == 0 else "Fake News 😒"
        st.success(f"Final News: {Result}")