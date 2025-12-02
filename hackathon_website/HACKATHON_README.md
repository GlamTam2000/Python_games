# 🚀 Team Hackathon Website

Hi team! welcome to your Python challenge a customizable Python/Flask web application. 

for Your mission: extend and personalize this website, do your best!

## 🏃 Quick Start

```bash
# 1. Install dependencies
pip3 install -r requirements.txt

# 2. Run the server
python3 app.py

# 3. Open your browser
# Visit: http://localhost:5000
```

---

## 🎯 Hackathon Challenges

Complete as many challenges as you can! Each challenge has a difficulty rating.

### 🟢 Beginner Challenges (Start Here!)

| Challenge | Description | File to Edit |
|-----------|-------------|--------------|
| ✏️ Customize Team Name | Change "Awesome Hackers" to your team name | `app.py` |
| 👥 Add Team Members | Add your actual team members with roles | `app.py` |
| 🎨 Change Colors | Modify the CSS color scheme | `templates/base.html` |
| 📝 Write About Page | Tell your team's story | `templates/about.html` |
| 🔗 Add Nav Links | Add more navigation items | `templates/base.html` |

### 🟡 Intermediate Challenges

| Challenge | Description | Hints |
|-----------|-------------|-------|
| 📸 Gallery Page | Create a photo gallery page | Create `templates/gallery.html`, add route in `app.py` |
| ⏰ Countdown Timer | Add hackathon countdown on homepage | Use JavaScript Date() |
| 🎮 Game Difficulty | Add Easy/Medium/Hard modes to the game | Modify target count and speed |
| 💾 Persistent Storage | Save guestbook messages to a file | Use Python's `json` module |
| 🔔 Notifications | Show toast notifications on actions | Add CSS + JavaScript |

### 🔴 Advanced Challenges

| Challenge | Description | Hints |
|-----------|-------------|-------|
| 🗄️ Database | Replace in-memory storage with SQLite | Use `sqlite3` or `flask-sqlalchemy` |
| 👤 User Auth | Add login/registration system | Sessions, password hashing |
| 🏆 Leaderboard | Server-side game high scores | New API endpoint + database |
| 🔄 Real-time | Live guestbook updates | JavaScript polling or WebSockets |
| 📱 PWA | Make it installable as an app | Service worker + manifest.json |
| 🌐 API Integration | Add weather, quotes, or other APIs | Use `requests` library |

### 🌟 Bonus Challenges

- [ ] Add dark mode toggle
- [ ] Create a quiz page
- [ ] Add emoji reactions to guestbook
- [ ] Implement search functionality
- [ ] Add page transitions/animations
- [ ] Create a contact form that sends emails
- [ ] Add social media sharing buttons
- [ ] Implement multi-language support

---

## 📁 Project Structure

```
hackathon_website/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── templates/
│   ├── base.html         # Base template (nav, footer, styles)
│   ├── index.html        # Homepage
│   ├── about.html        # About page
│   ├── guestbook.html    # Guestbook page
│   └── game.html         # Mini-game page
└── static/               # Static files (images, CSS, JS)
```

---

## 🔧 Useful Code Snippets

### Adding a New Page

1. Create a new template (e.g., `templates/contact.html`):
```html
{% extends "base.html" %}
{% block title %}Contact Us{% endblock %}
{% block content %}
<div class="card">
    <h1>Contact Us</h1>
    <!-- Your content here -->
</div>
{% endblock %}
```

2. Add a route in `app.py`:
```python
@app.route('/contact')
def contact():
    return render_template('contact.html')
```

3. Add navigation link in `base.html`:
```html
<li><a href="/contact">Contact</a></li>
```

### Adding an API Endpoint

```python
@app.route('/api/example')
def api_example():
    data = {
        'message': 'Hello from the API!',
        'timestamp': datetime.now().isoformat()
    }
    return jsonify(data)
```

### Handling Form Data

```python
@app.route('/submit', methods=['POST'])
def submit():
    name = request.form.get('name')
    email = request.form.get('email')
    # Process the data...
    return redirect(url_for('success'))
```

### Adding JavaScript Functionality

```javascript
// Fetch data from API
fetch('/api/team')
    .then(response => response.json())
    .then(data => {
        console.log(data);
        // Update the page with data
    });
```

---

## 🛠️ Tips for Success

1. **Start Simple** - Get basic features working before adding complexity
2. **Test Often** - Refresh your browser after each change
3. **Read Errors** - Flask error messages are helpful!
4. **Use Browser DevTools** - F12 opens developer tools
5. **Collaborate** - Split challenges among team members
6. **Have Fun!** - It's a hackathon! 🎉

---

## 🐛 Troubleshooting

**Server won't start?**
- Check Python is installed: `python3 --version`
- Check Flask is installed: `pip3 install flask`
- Make sure you're in the right directory

**Changes not showing?**
- Hard refresh: Ctrl+Shift+R (Cmd+Shift+R on Mac)
- Check the terminal for errors
- Make sure `debug=True` is set in `app.py`

**Template errors?**
- Check your Jinja2 syntax: `{{ variable }}` and `{% tag %}`
- Make sure base.html is not broken

---

## 📚 Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [Jinja2 Templates](https://jinja.palletsprojects.com/)
- [MDN Web Docs](https://developer.mozilla.org/)
- [CSS Tricks](https://css-tricks.com/)

---

Good luck and happy hacking! 🚀✨
