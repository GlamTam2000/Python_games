"""
Team Hackathon Website
======================
A simple Flask web application for teams to customize and extend.

To run: python app.py
Then visit: http://localhost:5000
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for
from datetime import datetime
import json
import os

app = Flask(__name__)

# ============================================
# DATA STORAGE (Teams can upgrade to a database!)
# ============================================
messages = []
team_members = [
    {"name": "Alice", "role": "Developer", "emoji": "👩‍💻"},
    {"name": "Bob", "role": "Designer", "emoji": "🎨"},
    {"name": "Charlie", "role": "Project Lead", "emoji": "🚀"},
]

# ============================================
# ROUTES - Add your own routes here!
# ============================================

@app.route('/')
def home():
    """Home page - customize the welcome message!"""
    return render_template('index.html',
                         team_name="Awesome Hackers",
                         team_members=team_members)

@app.route('/about')
def about():
    """About page - tell the world about your team!"""
    return render_template('about.html')

@app.route('/guestbook')
def guestbook():
    """Guestbook page - view all messages"""
    return render_template('guestbook.html', messages=messages)

@app.route('/guestbook/sign', methods=['POST'])
def sign_guestbook():
    """Add a new message to the guestbook"""
    name = request.form.get('name', 'Anonymous')
    message = request.form.get('message', '')

    if message:
        messages.append({
            'name': name,
            'message': message,
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        })

    return redirect(url_for('guestbook'))

@app.route('/api/team')
def api_team():
    """API endpoint - returns team data as JSON"""
    return jsonify({
        'team_name': 'Awesome Hackers',
        'members': team_members,
        'message_count': len(messages)
    })

@app.route('/api/messages')
def api_messages():
    """API endpoint - returns all guestbook messages"""
    return jsonify(messages)

@app.route('/game')
def game():
    """Simple game page - extend this!"""
    return render_template('game.html')

# ============================================
# CHALLENGE: Add more routes below!
# Ideas:
#   - /gallery - Photo gallery page
#   - /quiz - Interactive quiz
#   - /contact - Contact form
#   - /api/weather - Weather API integration
# ============================================


if __name__ == '__main__':
    print("🚀 Starting Hackathon Website...")
    print("📍 Visit: http://localhost:5000")
    print("💡 Press Ctrl+C to stop the server")
    app.run(debug=True, port=5000)
