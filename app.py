from flask import Flask, request, jsonify
from resume_gen import generate_resume
from coverletter import generate_covlet
app = Flask(__name__)

@app.route("/resume", methods=["GET", "POST"])
def resume():
    data = request.get_json()
    name = data.get("name", "")
    email = data.get("email","")
    skills = data.get("skills", "")
    experience = data.get("experience","" )
   
    if not data:
        return jsonify({"error": "No JSON data received"}), 400
    
    result1 = generate_resume(name,email,skills,experience)
    return result1

@app.route("/cvletter", methods=["GET", "POST"])
def cover_letter():
    data = request.get_json()
    name = data.get("name","")
    job_desc = data.get("job_desc","")
    comp_det = data.get("comp_det","")
    hr_name = data.get("hr_name", "")
    referals = data.get("referals","")

    if not data:
        return jsonify({"error": "No JSON data received"}), 400
    
    result2 = generate_covlet(name,job_desc, comp_det, hr_name, referals)
    return result2

if __name__ == "__main__":
    app.run(debug=True)