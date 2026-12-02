# Digital Library Access and Management App

A full-stack web application designed to help university students easily access, search, and manage digital library resources.

## Features
- **Authentication:** Secure JWT login and Bcrypt password hashing.
- **Role-Based Access Control:** Separate views for Students and Library Administrators.
- **Unified Search:** Search across library resources with visual Open Access/Library badges.
- **Resource Management:** Save and organize resources into personalized collections.
- **Analytics Dashboard:** Interactive admin dashboard (using Recharts) to track student usage.
- **Email Notifications:** Automated SMTP emails for new registrations.

## Technology Stack
- **Frontend:** React.js, Axios, Recharts, React Router
- **Backend:** Python, Flask, Flask-SQLAlchemy, Flask-Mail, PyJWT
- **Database:** SQLite

## How to Run Locally
1. Clone the repo.
2. **Backend:** Navigate to `/backend`, create a virtual environment, install `requirements.txt`, and run `python run.py`.
3. **Frontend:** Navigate to `/frontend`, run `npm install`, then `npm start`.
