import streamlit as st
import requests


API_URL = "http://127.0.0.1:8000"

st.title("User Registration App")



with st.form("user_form", clear_on_submit=True):
   name = st.text_input("Enter Name")
   age = st.text_input("Enter Age")
   city = st.text_input("Enter City")

   submit = st.form_submit_button("Submit")
   
   if submit:
      data = {
         "name": name,
         "age": age,
         "city": city
      }
      
      response = requests.post(f"{API_URL}/add_user", json=data )
      if name and age and city:
         st.success("User added Successfully!")
         
if st.button("Show Users"):
   response = requests.get(f"{API_URL}/users")
   
   if response.status_code == 200:
      st.write(response.json())