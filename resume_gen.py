from google import genai
from flask import jsonify
import os 
from dotenv import load_dotenv
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=API_KEY)

def generate_resume(name,email,skills,experience): 
 
    prompt = f""" 
    Create a resume using the given details .
    Align it properly
    
    Name:
    {name}
    Email:
    {email}
 
    Skills: 
    {skills} 
 
    Experience: 
    {experience} 
 
    Format: 
    Professional 
    """
    try:            
        response = client.models.generate_content(       
                model="gemini-2.5-flash",       
                contents=prompt
           )  
        return jsonify({
                "resume": response.text
            })
    except Exception as e:
        print("Invalid")
    return jsonify ({
       " error : Failed to generate resume "
    }),500
 
