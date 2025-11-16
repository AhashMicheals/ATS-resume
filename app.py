from flask import Flask, render_template, request, jsonify, send_file
import os
import json
from datetime import datetime
from werkzeug.utils import secure_filename
import shutil
from dotenv import load_dotenv

from resume_parser import ResumeParser
from ats_model import ATSModel
from email_service import EmailService

load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SESSION_SECRET', os.urandom(24))
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['SHORTLISTED_FOLDER'] = 'shortlisted_resumes'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024
app.config['ALLOWED_EXTENSIONS'] = {'pdf', 'docx'}

parser = ResumeParser()
ats_model = ATSModel()
email_service = EmailService()

CANDIDATES_DB = 'data/candidates.json'

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

def load_candidates():
    """Load candidates database"""
    if os.path.exists(CANDIDATES_DB):
        with open(CANDIDATES_DB, 'r') as f:
            return json.load(f)
    return []

def save_candidate(candidate_data):
    """Save candidate to database"""
    candidates = load_candidates()
    candidates.append(candidate_data)
    os.makedirs('data', exist_ok=True)
    with open(CANDIDATES_DB, 'w') as f:
        json.dump(candidates, f, indent=2)

@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@app.route('/analyze')
def analyze_page():
    """Resume analysis page"""
    return render_template('analyze.html')

@app.route('/admin')
def admin_page():
    """Admin dashboard page"""
    candidates = load_candidates()
    shortlisted = [c for c in candidates if c['status'] == 'shortlisted']
    return render_template('admin.html', candidates=shortlisted)

@app.route('/api/upload', methods=['POST'])
def upload_resume():
    """Handle resume upload and analysis"""
    
    if 'resume' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
    
    file = request.files['resume']
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': 'Invalid file type. Only PDF and DOCX files are allowed (legacy .doc format is not supported)'}), 400
    
    try:
        filename = secure_filename(file.filename)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        unique_filename = f"{timestamp}_{filename}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
        
        file.save(filepath)
        
        file_extension = filename.rsplit('.', 1)[1].lower()
        resume_text = parser.parse_resume(filepath, file_extension)
        
        email = parser.extract_email(resume_text)
        phone = parser.extract_phone(resume_text)
        name = parser.extract_name(resume_text)
        
        score_breakdown = ats_model.calculate_ats_score(resume_text)
        total_score = score_breakdown['total_score']
        
        status = 'shortlisted' if total_score >= 50 else 'rejected'
        
        candidate_data = {
            'id': timestamp,
            'name': name,
            'email': email,
            'phone': phone,
            'filename': filename,
            'score': total_score,
            'breakdown': score_breakdown,
            'status': status,
            'timestamp': datetime.now().isoformat(),
            'resume_path': filepath
        }
        
        email_sent = False
        email_message = ""
        
        if status == 'shortlisted':
            shortlisted_path = os.path.join(app.config['SHORTLISTED_FOLDER'], unique_filename)
            shutil.copy2(filepath, shortlisted_path)
            candidate_data['shortlisted_path'] = shortlisted_path
            
            if email:
                email_result = email_service.send_interview_invitation(email, name, round(total_score))
                email_sent = email_result['success']
                email_message = email_result['message']
        
        save_candidate(candidate_data)
        
        suggestions = ats_model.get_suggestions(score_breakdown)
        
        return jsonify({
            'success': True,
            'name': name,
            'email': email,
            'phone': phone,
            'score': total_score,
            'breakdown': score_breakdown,
            'status': status,
            'suggestions': suggestions,
            'email_sent': email_sent,
            'email_message': email_message
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/candidates')
def get_candidates():
    """Get all candidates"""
    candidates = load_candidates()
    return jsonify(candidates)

@app.route('/api/candidates/shortlisted')
def get_shortlisted():
    """Get shortlisted candidates"""
    candidates = load_candidates()
    shortlisted = [c for c in candidates if c['status'] == 'shortlisted']
    return jsonify(shortlisted)

@app.route('/api/download/<candidate_id>')
def download_resume(candidate_id):
    """Download candidate resume"""
    candidates = load_candidates()
    candidate = next((c for c in candidates if c['id'] == candidate_id), None)
    
    if not candidate:
        return jsonify({'error': 'Candidate not found'}), 404
    
    if 'shortlisted_path' in candidate and os.path.exists(candidate['shortlisted_path']):
        return send_file(candidate['shortlisted_path'], as_attachment=True)
    elif 'resume_path' in candidate and os.path.exists(candidate['resume_path']):
        return send_file(candidate['resume_path'], as_attachment=True)
    else:
        return jsonify({'error': 'Resume file not found'}), 404

@app.route('/api/stats')
def get_stats():
    """Get statistics"""
    candidates = load_candidates()
    total = len(candidates)
    shortlisted = len([c for c in candidates if c['status'] == 'shortlisted'])
    rejected = len([c for c in candidates if c['status'] == 'rejected'])
    
    avg_score = sum(c['score'] for c in candidates) / total if total > 0 else 0
    
    return jsonify({
        'total': total,
        'shortlisted': shortlisted,
        'rejected': rejected,
        'avg_score': round(avg_score, 2)
    })

if __name__ == '__main__':
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    os.makedirs(app.config['SHORTLISTED_FOLDER'], exist_ok=True)
    os.makedirs('data', exist_ok=True)
    
    app.run(host='0.0.0.0', port=5000, debug=True)
