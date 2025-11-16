# ATS Resume Analyzer

## Overview
An AI-powered ATS (Applicant Tracking System) Resume Analyzer that helps candidates check if their resumes are ATS-friendly. The system scores resumes from 0-100%, automatically shortlists qualified candidates, and sends email invitations for interviews.

## Project Status
- **Created**: October 28, 2025
- **Tech Stack**: Flask (Python), scikit-learn, PyMuPDF, python-docx
- **Current State**: Development ready

## Features
1. **Resume Upload**: Supports PDF and DOCX file formats with drag-and-drop functionality
2. **AI-Based Scoring**: Uses machine learning to calculate ATS compatibility (0-100%)
3. **Detailed Analysis**: Scores based on keywords, education, experience, format, and AI prediction
4. **Automatic Classification**: Shortlists candidates with score ≥ 50%
5. **Email Notifications**: Sends automated interview invitations via SMTP to shortlisted candidates
6. **Admin Dashboard**: View and manage shortlisted candidates, download resumes
7. **Real-time Feedback**: Provides improvement suggestions for rejected candidates

## Project Structure
```
/
├── app.py                  # Flask application (main backend)
├── resume_parser.py        # Resume text extraction (PDF/DOCX)
├── ats_model.py           # AI scoring model
├── email_service.py       # SMTP email service
├── templates/             # HTML templates
│   ├── base.html
│   ├── index.html         # Home page
│   ├── analyze.html       # Resume upload/analysis page
│   └── admin.html         # Admin dashboard
├── static/                # Static assets
│   ├── css/style.css      # Stylesheet
│   └── js/
│       ├── analyze.js     # Resume analysis logic
│       └── admin.js       # Admin dashboard logic
├── uploads/               # Temporary resume storage
├── shortlisted_resumes/   # Shortlisted candidate resumes
└── data/                  # Database and model files
```

## Configuration Required
The application requires SMTP email credentials to send interview invitations:
- `EMAIL_USER`: Gmail address for sending emails
- `EMAIL_PASSWORD`: Gmail app password (not regular password)

These should be configured as environment secrets.

## How It Works
1. Candidate uploads resume (PDF/DOCX)
2. System extracts text and analyzes content
3. AI model scores resume based on:
   - Technical and soft skills (30 points)
   - Education qualifications (20 points)
   - Work experience (25 points)
   - Resume format and structure (15 points)
   - AI model prediction (10 points)
4. If score ≥ 50%: Candidate is shortlisted and receives email
5. If score < 50%: Candidate receives improvement suggestions
6. Admin can view all shortlisted candidates and download resumes

## Recent Changes
- October 28, 2025: Initial project setup with complete frontend and backend implementation
- Implemented AI scoring model using Random Forest classifier
- Created responsive UI with score visualization
- Set up SMTP email integration for automated invitations
- Built admin dashboard for candidate management
