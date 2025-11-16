import re
import pickle
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
import numpy as np

class ATSModel:
    def __init__(self):
        self.model = None
        self.vectorizer = None
        self.load_or_train_model()
        
        # ATS Keywords and Skills Database
        self.tech_skills = [
            'python', 'java', 'javascript', 'c++', 'c#', 'ruby', 'php', 'swift', 'kotlin',
            'html', 'css', 'react', 'angular', 'vue', 'node.js', 'django', 'flask', 'spring',
            'sql', 'mysql', 'postgresql', 'mongodb', 'oracle', 'nosql', 'database',
            'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'jenkins', 'git', 'ci/cd',
            'machine learning', 'deep learning', 'ai', 'data science', 'nlp', 'tensorflow',
            'pytorch', 'scikit-learn', 'pandas', 'numpy', 'data analysis', 'statistics',
            'agile', 'scrum', 'devops', 'rest api', 'microservices', 'testing', 'selenium'
        ]
        
        self.soft_skills = [
            'leadership', 'communication', 'teamwork', 'problem solving', 'analytical',
            'creative', 'adaptable', 'organized', 'detail-oriented', 'collaborative',
            'project management', 'time management', 'critical thinking', 'interpersonal'
        ]
        
        self.education_keywords = [
            'bachelor', 'master', 'phd', 'mba', 'b.tech', 'm.tech', 'b.e', 'm.e',
            'degree', 'university', 'college', 'graduate', 'undergraduate', 'diploma',
            'engineering', 'computer science', 'information technology', 'bca', 'mca'
        ]
        
        self.experience_keywords = [
            'experience', 'worked', 'developed', 'managed', 'led', 'created', 'built',
            'designed', 'implemented', 'achieved', 'improved', 'optimized', 'delivered',
            'years', 'months', 'project', 'role', 'position', 'responsibility'
        ]
    
    def load_or_train_model(self):
        """Load existing model or train a simple one"""
        model_path = 'data/ats_model.pkl'
        vectorizer_path = 'data/vectorizer.pkl'
        
        if os.path.exists(model_path) and os.path.exists(vectorizer_path):
            with open(model_path, 'rb') as f:
                self.model = pickle.load(f)
            with open(vectorizer_path, 'rb') as f:
                self.vectorizer = pickle.load(f)
        else:
            self.vectorizer = TfidfVectorizer(max_features=100, stop_words='english')
            self.model = RandomForestClassifier(n_estimators=50, random_state=42)
            
            sample_resumes = [
                "python developer with 5 years experience in django and flask. bachelor degree in computer science.",
                "senior software engineer java spring boot microservices aws docker kubernetes 7 years experience",
                "data scientist machine learning python tensorflow deep learning phd statistics",
                "fresh graduate bachelor computer science knows java python html css",
                "experienced project manager agile scrum leadership mba 10 years",
                "web developer react javascript node.js 3 years experience bachelor degree",
                "devops engineer aws jenkins docker ci/cd automation 6 years",
                "recent graduate learning programming",
                "know microsoft office",
                "high school student"
            ]
            
            labels = [1, 1, 1, 0, 1, 1, 1, 0, 0, 0]
            
            X = self.vectorizer.fit_transform(sample_resumes)
            self.model.fit(X, labels)
            
            os.makedirs('data', exist_ok=True)
            with open(model_path, 'wb') as f:
                pickle.dump(self.model, f)
            with open(vectorizer_path, 'wb') as f:
                pickle.dump(self.vectorizer, f)
    
    def calculate_ats_score(self, resume_text):
        """Calculate comprehensive ATS score"""
        text_lower = resume_text.lower()
        
        # 1. Keyword Analysis (30 points)
        tech_skill_count = sum(1 for skill in self.tech_skills if skill in text_lower)
        soft_skill_count = sum(1 for skill in self.soft_skills if skill in text_lower)
        keyword_score = min(30, (tech_skill_count * 3) + (soft_skill_count * 1.5))
        
        # 2. Education Detection (20 points)
        education_count = sum(1 for keyword in self.education_keywords if keyword in text_lower)
        education_score = min(20, education_count * 5)
        
        # 3. Experience Detection (25 points)
        experience_count = sum(1 for keyword in self.experience_keywords if keyword in text_lower)
        year_matches = re.findall(r'\b(\d+)\s*(?:\+)?\s*(?:year|yr)', text_lower)
        years = max([int(y) for y in year_matches], default=0)
        experience_score = min(25, (experience_count * 2) + (years * 3))
        
        # 4. Format and Structure (15 points)
        format_score = 0
        if len(resume_text) > 200:
            format_score += 5
        if re.search(r'experience|work history|employment', text_lower):
            format_score += 5
        if re.search(r'education|qualification|academic', text_lower):
            format_score += 5
        
        # 5. AI Model Prediction (10 points)
        try:
            X = self.vectorizer.transform([text_lower])
            prediction_proba = self.model.predict_proba(X)[0][1]
            ai_score = prediction_proba * 10
        except:
            ai_score = 5
        
        # Total Score
        total_score = keyword_score + education_score + experience_score + format_score + ai_score
        
        # Detailed breakdown
        breakdown = {
            'keyword_score': round(keyword_score, 2),
            'education_score': round(education_score, 2),
            'experience_score': round(experience_score, 2),
            'format_score': round(format_score, 2),
            'ai_score': round(ai_score, 2),
            'total_score': round(total_score, 2),
            'tech_skills_found': tech_skill_count,
            'soft_skills_found': soft_skill_count,
            'years_experience': years
        }
        
        return breakdown
    
    def get_suggestions(self, score_breakdown):
        """Provide improvement suggestions"""
        suggestions = []
        
        if score_breakdown['keyword_score'] < 15:
            suggestions.append("Add more relevant technical skills and industry-specific keywords")
        
        if score_breakdown['education_score'] < 10:
            suggestions.append("Clearly mention your educational qualifications and degrees")
        
        if score_breakdown['experience_score'] < 12:
            suggestions.append("Include detailed work experience with action verbs and achievements")
        
        if score_breakdown['format_score'] < 10:
            suggestions.append("Organize your resume with clear sections (Experience, Education, Skills)")
        
        if not suggestions:
            suggestions.append("Your resume looks good! Minor refinements can push your score higher.")
        
        return suggestions
