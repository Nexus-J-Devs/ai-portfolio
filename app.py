from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Portfolio data
portfolio_data = {
    'name': 'Joshua',
    'title': 'Full Stack Developer',
    'bio': 'Passionate about creating beautiful and functional web experiences.',
    'email': 'your.email@example.com',
    'phone': '+1 (555) 123-4567',
    'location': 'Your City, Country',
    'skills': [
        'Python', 'JavaScript', 'Flask', 'React', 'HTML/CSS',
        'SQL', 'Git', 'Docker', 'REST APIs', 'Web Design'
    ],
    'projects': [
        {
            'id': 1,
            'title': 'E-Commerce Platform',
            'description': 'A full-stack e-commerce solution built with Flask and React.',
            'technologies': ['Python', 'Flask', 'React', 'PostgreSQL'],
            'link': '#',
            'image': 'project1.jpg'
        },
        {
            'id': 2,
            'title': 'Task Management App',
            'description': 'A responsive task manager with real-time updates.',
            'technologies': ['JavaScript', 'HTML/CSS', 'Firebase'],
            'link': '#',
            'image': 'project2.jpg'
        },
        {
            'id': 3,
            'title': 'Blog Platform',
            'description': 'A content management system for publishing articles.',
            'technologies': ['Python', 'Django', 'SQLite'],
            'link': '#',
            'image': 'project3.jpg'
        }
    ],
    'experience': [
        {
            'company': 'Tech Company Inc.',
            'position': 'Senior Developer',
            'duration': '2022 - Present',
            'description': 'Led development of web applications and mentored junior developers.'
        },
        {
            'company': 'StartUp Co.',
            'position': 'Junior Developer',
            'duration': '2020 - 2022',
            'description': 'Developed features for web and mobile applications.'
        }
    ]
}

@app.route('/')
def home():
    return render_template('index.html', data=portfolio_data)

@app.route('/about')
def about():
    return render_template('about.html', data=portfolio_data)

@app.route('/projects')
def projects():
    return render_template('projects.html', data=portfolio_data)

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/api/contact', methods=['POST'])
def submit_contact():
    data = request.get_json()
    # Here you would typically save the message to a database or send an email
    # For now, we'll just return a success response
    name = data.get('name')
    email = data.get('email')
    message = data.get('message')
    
    print(f"Contact from {name} ({email}): {message}")
    
    return jsonify({'status': 'success', 'message': 'Thank you! Your message has been sent.'})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
