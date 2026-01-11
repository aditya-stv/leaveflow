import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime


def send_approval_email(to_email, student_name, leave, approve_token,
                        reject_token, role):
    """Send approval email with one-click approve/reject links"""

    # Gmail SMTP configuration
    smtp_server = "smtp.gmail.com"
    smtp_port = 587
    gmail_user = "adityanfsutc@gmail.com"
    gmail_password = "jpoj mhcg hoop ompk"

    # Get base URL from environment or use default
    base_url = os.getenv("BASE_URL", "https://leave-flow--adityanfsutc.replit.app")

    # Create message
    msg = MIMEMultipart('alternative')
    msg['From'] = gmail_user
    msg['To'] = to_email
    msg['Subject'] = f"Leave Approval Required - {student_name}"

    # Create approve and reject URLs
    approve_url = f"{base_url}/approve?token={approve_token}"
    reject_url = f"{base_url}/reject?token={reject_token}"

    # Role-specific content
    role_title = role.upper()
    if role == 'parent':
        greeting = f"Dear Parent,"
        context = f"Your child {student_name} has submitted a leave request that requires your approval."
    elif role == 'hod':
        greeting = f"Dear Head of Department,"
        context = f"Student {student_name} has a leave request that has been approved by their parent and now requires your approval."
    else:
        greeting = f"Dear Sir/Madam,"
        context = f"Student {student_name} has submitted a leave request that requires your approval."

    # HTML email content
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>Leave Approval Required</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                line-height: 1.6;
                color: #333;
                max-width: 600px;
                margin: 0 auto;
                padding: 20px;
            }}
            .container {{
                background-color: #f8f9fa;
                padding: 30px;
                border-radius: 10px;
                border: 1px solid #dee2e6;
            }}
            .header {{
                background-color: #007bff;
                color: white;
                padding: 20px;
                border-radius: 10px 10px 0 0;
                margin: -30px -30px 20px -30px;
                text-align: center;
            }}
            .leave-details {{
                background-color: white;
                padding: 20px;
                border-radius: 5px;
                margin: 20px 0;
                border-left: 4px solid #007bff;
            }}
            .buttons {{
                text-align: center;
                margin: 30px 0;
            }}
            .btn {{
                display: inline-block;
                padding: 15px 30px;
                margin: 0 10px;
                text-decoration: none;
                border-radius: 5px;
                font-weight: bold;
                font-size: 16px;
            }}
            .btn-approve {{
                background-color: #28a745;
                color: white;
            }}
            .btn-reject {{
                background-color: #dc3545;
                color: white;
            }}
            .btn:hover {{
                opacity: 0.8;
            }}
            .footer {{
                margin-top: 30px;
                padding-top: 20px;
                border-top: 1px solid #dee2e6;
                font-size: 14px;
                color: #666;
            }}
            .expiry-notice {{
                background-color: #fff3cd;
                border: 1px solid #ffeeba;
                color: #856404;
                padding: 10px;
                border-radius: 5px;
                margin: 20px 0;
                text-align: center;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>Leave Approval Required</h1>
                <p>Leave Application Management System</p>
            </div>
            
            <p>{greeting}</p>
            <p>{context}</p>
            
            <div class="leave-details">
                <h3>Leave Request Details:</h3>
                <p><strong>Student:</strong> {student_name}</p>
                <p><strong>Start Date:</strong> {leave.start_date.strftime('%B %d, %Y')}</p>
                <p><strong>End Date:</strong> {leave.end_date.strftime('%B %d, %Y')}</p>
                <p><strong>Duration:</strong> {(leave.end_date - leave.start_date).days + 1} day(s)</p>
                <p><strong>Reason:</strong> {leave.reason}</p>
                <p><strong>Submitted:</strong> {leave.created_at.strftime('%B %d, %Y at %I:%M %p')}</p>
            </div>
            
            <div class="expiry-notice">
                <strong>⏰ Important:</strong> These approval links will expire in 48 hours
            </div>
            
            <div class="buttons">
                <a href="{approve_url}" class="btn btn-approve">✅ APPROVE</a>
                <a href="{reject_url}" class="btn btn-reject">❌ REJECT</a>
            </div>
            
            <p>You can also log into the system dashboard to review and approve/reject this request:</p>
            <p><a href="{base_url}/login">{base_url}/login</a></p>
            
            <div class="footer">
                <p><strong>Note:</strong> This is an automated email. Please do not reply to this email.</p>
                <p>If you're having trouble with the links above, copy and paste them into your web browser.</p>
                <p><small>Leave Application Management System | Automated Notification</small></p>
            </div>
        </div>
    </body>
    </html>
    """

    # Plain text version
    text_content = f"""
    {greeting}
    
    {context}
    
    Leave Request Details:
    - Student: {student_name}
    - Start Date: {leave.start_date.strftime('%B %d, %Y')}
    - End Date: {leave.end_date.strftime('%B %d, %Y')}
    - Duration: {(leave.end_date - leave.start_date).days + 1} day(s)
    - Reason: {leave.reason}
    - Submitted: {leave.created_at.strftime('%B %d, %Y at %I:%M %p')}
    
    IMPORTANT: These approval links will expire in 48 hours
    
    To APPROVE this request, click: {approve_url}
    To REJECT this request, click: {reject_url}
    
    You can also log into the system dashboard at: {base_url}/login
    
    This is an automated email. Please do not reply to this email.
    Leave Application Management System | Automated Notification
    """

    # Create the message parts
    part1 = MIMEText(text_content, 'plain')
    part2 = MIMEText(html_content, 'html')

    msg.attach(part1)
    msg.attach(part2)

    try:
        # Connect to Gmail SMTP server
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()
        server.login(gmail_user, gmail_password)

        # Send email
        text = msg.as_string()
        server.sendmail(gmail_user, to_email, text)
        server.quit()

        print(f"Email sent successfully to {to_email}")
        return True

    except Exception as e:
        print(f"Failed to send email to {to_email}: {str(e)}")
        return False
