import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
from dotenv import load_dotenv

load_dotenv()

class EmailService:
    def __init__(self):
        self.email_host = os.getenv('EMAIL_HOST', 'smtp.gmail.com')
        self.email_port = int(os.getenv('EMAIL_PORT', 587))
        self.email_user = os.getenv('EMAIL_USER', 'ahashmicheals@gmail.com')
        self.email_password = os.getenv('EMAIL_PASSWORD', 'zghu pxwj jdwt wghs')
    
    def send_interview_invitation(self, recipient_email, candidate_name, score):
        """Send interview invitation email to shortlisted candidate"""
        
        if not self.email_user or not self.email_password:
            return {
                'success': False,
                'message': 'Email credentials not configured. Please set EMAIL_USER and EMAIL_PASSWORD in .env file'
            }
        
        try:
            message = MIMEMultipart('alternative')
            message['Subject'] = 'Congratulations! You are Shortlisted for Interview'
            message['From'] = self.email_user
            message['To'] = recipient_email
            
            html_content = f"""
            <html>
                <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
                    <div style="max-width: 600px; margin: 0 auto; padding: 20px; background-color: #f9f9f9;">
                        <div style="background-color: #4CAF50; color: white; padding: 20px; text-align: center; border-radius: 5px 5px 0 0;">
                            <h1 style="margin: 0;">Congratulations!</h1>
                        </div>
                        <div style="background-color: white; padding: 30px; border-radius: 0 0 5px 5px;">
                            <p>Dear {candidate_name},</p>
                            
                            <p>We are pleased to inform you that your resume has been successfully shortlisted!</p>
                            
                            <div style="background-color: #e8f5e9; padding: 15px; border-left: 4px solid #4CAF50; margin: 20px 0;">
                                <p style="margin: 0;"><strong>Your ATS Score: {score}%</strong></p>
                            </div>
                            
                            <p>Your qualifications and experience align well with our requirements. We would like to invite you for the next stage of our recruitment process.</p>
                            
                            <p><strong>Next Steps:</strong></p>
                            <ul>
                                <li>Our HR team will contact you within 2-3 business days</li>
                                <li>Please keep your phone and email accessible</li>
                                <li>Prepare for a technical interview round</li>
                            </ul>
                            
                            <p>We look forward to speaking with you soon!</p>
                            
                            <p style="margin-top: 30px;">
                                Best regards,<br>
                                <strong>Recruitment Team</strong><br>
                                HR Department
                            </p>
                        </div>
                        <div style="text-align: center; padding: 15px; color: #666; font-size: 12px;">
                            <p>This is an automated message. Please do not reply to this email.</p>
                        </div>
                    </div>
                </body>
            </html>
            """
            
            part = MIMEText(html_content, 'html')
            message.attach(part)
            
            with smtplib.SMTP(self.email_host, self.email_port) as server:
                server.starttls()
                server.login(self.email_user, self.email_password)
                server.send_message(message)
            
            return {
                'success': True,
                'message': f'Interview invitation sent successfully to {recipient_email}'
            }
            
        except Exception as e:
            return {
                'success': False,
                'message': f'Failed to send email: {str(e)}'
            }
