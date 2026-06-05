import os,sys
import google.generativeai as gemini

# variables 


def generate_response(message):
    gemini.configure(api_key="AIzaSyCGqVRDdhLelETOjXNznNKvOdf5qyey_lI")
    model = gemini.GenerativeModel('gemini-2.5-flash')
    
    
    try:
        
        response = model.generate_content(message)
        return response.text
    except Exception as e:
        return f"Erreur: {str(e)}"


