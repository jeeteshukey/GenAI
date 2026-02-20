import streamlit as st
import pandas as pd
import numpy as np

# Displaying Text Context
st.title(" My First Streamlit App")
st.write("Hello Duniya")
st.text("Let's Start")

#Creating charts using Pandas and Numpy
df=pd.DataFrame(np.random.randn(10,2),columns=['A','B'])
st.line_chart(df)
st.bar_chart(df)

#Sidebar, Image, Video
st.sidebar.title("Navigation")
st.image("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcS1fWaoLfFtT-_KF5jPJ4sehcBZYjrh-fbkXw&s",
         caption="Mountains")
st.video("https://youtu.be/NTgrvJy9MUw?si=9MK8tGd9lNpyqLkQ")

#File Upload
upload_file=st.file_uploader("Upload a CSV File ", type='csv')

if upload_file:
    df=pd.read_csv(upload_file)
    st.dataframe(df)

#Taking User Input
name=st.text_input("Enter Name : ")
if st.button("Welcome"):
    st.success(f"Hello, {name}")

#Test and Markdown Formatting
st.header("This is a Header")
st.subheader("This is a SubHeader")

st.markdown("**Bold**,*Italic*,'Code,[Link](https://streamlit.io)")
st.code("for i in range(5): print(i)", language="python")

st.text_input(" What is your name ?")
st.text_area("Write something....")
st.number_input("Pick a Number ",min_value=0, max_value=100)
st.slider("Choose a Range",0,100)
st.selectbox("Select a fruit", ["Apple","Banana","Orange"])
st.multiselect("CHoose Toppings", ["Cheese","Tomato","Olives"])
st.radio("Pick One", ["Option A","Option B"])
st.checkbox("I agree to the terms")

import matplotlib.pyplot as plt 

fig,ax = plt.subplots()
ax.plot([1,2,3],[1,4,9])

st.pyplot(fig)