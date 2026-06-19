from google import genai
import os 
from flask import jsonify
from dotenv import load_dotenv
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=API_KEY)

def generate_covlet(name,job_desc,comp_det,hr_name,referals): 
 
    prompt = f""" 
    Create a coverletter using the given details . Do Not add unwanted data to the given data. Align it properly. Also stick to the official format of a cover letter
    
    name:
    {name} 
    Job description:
    {job_desc}
    company details :
    {comp_det}
    hiring manager's name:
    {hr_name} 
    details of any personal referrals:
    {referals}
 
    Format: 
    Professional 
    """
    try:            
        response = client.models.generate_content(       
                model="gemini-2.5-flash",       
                contents=prompt
           )  
        return jsonify({
                "Cover letter": response.text
            })
    except Exception as e:
        print("Invalid")
    return jsonify ({
       " error : Failed to generate resume "
    }),500
 
