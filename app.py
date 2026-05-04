import json
from flask import Flask, render_template, request, jsonify
import os

app = Flask(__name__)

# Load companies data
def load_companies():
    filepath = os.path.join(os.path.dirname(__file__), 'companies.json')
    if not os.path.exists(filepath):
        return []
    with open(filepath, 'r') as f:
        return json.load(f)

COMPANIES = load_companies()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/recommend', methods=['POST'])
def recommend():
    data = request.json
    if not data:
        return jsonify({"error": "No data provided"}), 400
    
    user_skills = data.get('skills', [])
    # Normalize skills to lowercase
    user_skills = [s.strip().lower() for s in user_skills if s.strip()]
    
    try:
        user_experience = float(data.get('experience', 0))
    except ValueError:
        user_experience = 0.0

    recommended = {
        "Small": [],
        "Mid": [],
        "MNC": []
    }

    for company in COMPANIES:
        # Check experience eligibility
        if company['min_experience_years'] <= user_experience <= company['max_experience_years']:
            
            # Check skill match - we will recommend if they match at least one required skill
            # Or if user provided no skills, show all matching experience
            company_skills = set([s.lower() for s in company['required_skills']])
            user_skills_set = set(user_skills)
            
            if not user_skills or len(company_skills.intersection(user_skills_set)) > 0:
                # Add to recommendation list
                company_type = company['type']
                if company_type in recommended:
                    recommended[company_type].append(company)
                    
    return jsonify({"recommendations": recommended})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
