# LivePulse – Live Q&A and Polling System

## 1. Project Overview

LivePulse is a web-based Live Q&A and Polling System
developed using Python and Streamlit.

It allows event hosts to create events, participants
to submit questions and vote in polls, and administrators
to monitor platform activities.

## 2. Technologies Used

- Python
- Streamlit
- SQLite
- Pandas
- HTML
- CSS
- streamlit-autorefresh

## 3. Main Features

### Host Dashboard

- Create events
- Generate unique event codes
- Manage questions
- Create polls
- View event activities

### Participant Dashboard

- Join events using event codes
- Submit questions
- Upvote questions
- Participate in polls

### Live Results

- View questions and poll results
- Monitor live participation

### Admin Dashboard

- Admin authentication
- Platform statistics
- Event management
- Participant reports
- Question reports
- Voting analytics
- CSV report downloads

## 4. Project Structure

Live_QA_Polling_System/
│
├── app.py
├── database/
│ ├── db.py
│ └── live_qa.db
│
├── views/
│ ├── admin.py
│ ├── admin_auth.py
│ ├── host.py
│ ├── participant.py
│ └── results.py
│
├── utils/
├── assets/
│ └── style.css
│
├── requirements.txt
├── README.md
└── .gitignore

## 5. Installation

Clone the repository:

git clone YOUR_GITHUB_REPOSITORY_URL

Open the project folder:

cd Live_QA_Polling_System

Create a virtual environment:

python -m venv venv

Activate it on Windows:

venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

Configure your local Streamlit secrets.

Run the application:

streamlit run app.py

## 6. Project Objective

The objective of LivePulse is to provide an interactive
platform for real-time audience engagement through
questions, upvotes and polls.

## 7. Developed Using

Python | Streamlit | SQLite | Pandas
