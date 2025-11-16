# ATS Resume Analyzer

An AI-powered resume analyzer that helps candidates check if their resumes are ATS-friendly. The system automatically scores resumes, shortlists qualified candidates, and sends email invitations for interviews.

## Features

- **Resume Upload**: Upload resumes in PDF or DOCX format with drag-and-drop support
- **AI-Powered Scoring**: Get comprehensive ATS scores (0-100%) based on:
  - Technical and soft skills (30 points)
  - Education qualifications (20 points)
  - Work experience (25 points)
  - Resume format and structure (15 points)
  - AI model prediction (10 points)
- **Automatic Shortlisting**: Candidates scoring ≥ 50% are automatically shortlisted
- **Email Notifications**: Shortlisted candidates receive automated interview invitations via SMTP
- **Admin Dashboard**: View and manage shortlisted candidates, download resumes
- **Improvement Suggestions**: Rejected candidates get actionable feedback

## Setup Instructions

### 1. Email Configuration (Required for Email Notifications)

To enable automated email invitations, you need to configure Gmail SMTP credentials:

1. **Get a Gmail App Password**:
   - Go to your Google Account settings
   - Enable 2-factor authentication if not already enabled
   - Go to Security > 2-Step Verification > App passwords
   - Generate a new app password for "Mail"
   - Copy the 16-character password

2. **Set Environment Secrets**:
   - Click on the "Secrets" tab in your Replit project
   - Add the following secrets:
     - `EMAIL_USER`: Your Gmail address (e.g., your-email@gmail.com)
     - `EMAIL_PASSWORD`: The 16-character app password you generated

### 2. Running the Application

The application starts automatically. Simply visit the web preview to access:
- **Home Page**: Overview of features
- **Analyze Resume**: Upload and analyze your resume
- **Admin Dashboard**: View shortlisted candidates (HR access)

## How It Works

1. **Upload**: Candidate uploads their resume (PDF or DOCX)
2. **Analysis**: AI model extracts information and calculates ATS score
3. **Classification**:
   - **Score ≥ 50%**: Shortlisted + Email invitation sent
   - **Score < 50%**: Rejected + Improvement suggestions provided
4. **Admin Access**: HR team can view shortlisted candidates and download resumes

## Scoring Breakdown

- **Keywords & Skills (30 pts)**: Technical skills, soft skills, industry keywords
- **Education (20 pts)**: Degrees, certifications, academic background
- **Experience (25 pts)**: Work history, years of experience, achievements
- **Format (15 pts)**: Resume structure, sections, organization
- **AI Prediction (10 pts)**: Machine learning model assessment

## Technical Stack

- **Backend**: Flask (Python)
- **AI/ML**: scikit-learn (Random Forest Classifier)
- **Resume Parsing**: PyMuPDF (PDF), python-docx (DOCX)
- **Email**: SMTP (Gmail)
- **Frontend**: HTML5, CSS3, JavaScript
- **Database**: JSON file storage

## File Structure

```
├── app.py                 # Main Flask application
├── resume_parser.py       # PDF/DOCX text extraction
├── ats_model.py          # AI scoring model
├── email_service.py      # SMTP email service
├── templates/            # HTML templates
├── static/               # CSS and JavaScript
├── uploads/              # Temporary resume storage
├── shortlisted_resumes/  # Shortlisted candidate resumes
└── data/                 # Database and ML model
```

## Usage Notes

- Maximum file size: 16MB
- Supported formats: PDF, DOCX (legacy .doc format not supported)
- Email notifications require proper SMTP credentials
- Admin dashboard auto-refreshes every 30 seconds

## Security

- Secrets are stored as environment variables (not in code)
- File uploads are validated and sanitized
- SMTP credentials use app-specific passwords
- Resume files are stored securely in designated folders

## Future Enhancements

- Train ML model on larger dataset
- Add advanced NLP for experience extraction
- Implement bulk resume export (CSV/PDF)
- Create detailed analytics dashboard
- Add resume improvement suggestions with keyword recommendations
- Support for multiple job positions with custom scoring criteria
