import streamlit as st
import google.generativeai as genai
import os
import time


genai.configure(api_key="My-Api-Key")
model = genai.GenerativeModel('gemini-2.5-flash')
st.header("First Chatbot")

    
usermsg=st.chat_input("Provide any Prompt")
print(usermsg)
if(usermsg):
            
            
            
    reponse=model.generate_content(usermsg)
    print(reponse.text)

                
            
    with st.chat_message("user") as human:
        st.write(usermsg)



    with st.chat_message("assistant") as ai:
        st.write(reponse.text)


        
        time.sleep(5)
            
         


else:
    ...

