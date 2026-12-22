from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from html.parser import HTMLParser
import sqlite3
import os
import random

app = Flask(__name__)

app.secret_key = "CyberLab_Local_Training_Secret_Key_2026"

DATABASE = os.path.join(app.root_path, "cyberlab.db")


# -----------------------------------------
# MODULE CONFIGURATION
# -----------------------------------------

MODULES = {
    "introduction": "Introduction to Cybersecurity",
    "reconnaissance": "Reconnaissance",
    "sql-injection": "SQL Injection",
    "xss": "Cross-Site Scripting (XSS)",
    "authentication": "Authentication",
    "security-misconfigurations": "Security Misconfigurations"
}

PASS_PERCENTAGE = 70


# -----------------------------------------
# FINAL QUIZ QUESTIONS
# -----------------------------------------

QUIZ_QUESTIONS = [

    {
        "id": "q1",
        "module": "introduction",
        "type": "single",
        "question": "What does the CIA Triad represent in cybersecurity?",
        "options": [
            "Confidentiality, Integrity and Availability",
            "Control, Inspection and Authentication",
            "Cybersecurity, Internet and Access",
            "Confidentiality, Inspection and Authorization"
        ],
        "answer": [0],
        "explanation": "The CIA Triad represents Confidentiality, Integrity and Availability."
    },

    {
        "id": "q2",
        "module": "introduction",
        "type": "true_false",
        "question": "A vulnerability is a weakness that can be exploited by a threat.",
        "options": ["True", "False"],
        "answer": [0],
        "explanation": "A vulnerability is a weakness that may be exploited by a threat."
    },

    {
        "id": "q3",
        "module": "reconnaissance",
        "type": "single",
        "question": "Which file can reveal directories that a website owner does not want search engine crawlers to access?",
        "options": [
            "robots.txt",
            "index.html",
            "style.css",
            "config.py"
        ],
        "answer": [0],
        "explanation": "The robots.txt file contains instructions for search engine crawlers."
    },

    {
        "id": "q4",
        "module": "reconnaissance",
        "type": "multi",
        "question": "Which activities are commonly part of web reconnaissance? Select all correct answers.",
        "options": [
            "Inspecting HTTP response headers",
            "Viewing HTML source code",
            "Extracting website links",
            "Deleting the website database"
        ],
        "answer": [0, 1, 2],
        "explanation": "Inspecting headers, source code and website links are reconnaissance activities."
    },

    {
        "id": "q5",
        "module": "sql-injection",
        "type": "single",
        "question": "What is the main purpose of a parameterized SQL query?",
        "options": [
            "To prevent SQL injection",
            "To increase website loading time",
            "To display database passwords",
            "To disable database authentication"
        ],
        "answer": [0],
        "explanation": "Parameterized queries separate SQL instructions from user-supplied input."
    },

    {
        "id": "q6",
        "module": "xss",
        "type": "single",
        "question": "What does Cross-Site Scripting (XSS) allow an attacker to inject into a vulnerable webpage?",
        "options": [
            "Malicious client-side scripts",
            "Physical hardware components",
            "Database backup files",
            "Network cables"
        ],
        "answer": [0],
        "explanation": "XSS involves injecting malicious client-side scripts into web content."
    },

    {
        "id": "q7",
        "module": "xss",
        "type": "true_false",
        "question": "Using innerHTML with untrusted user input can create an XSS vulnerability.",
        "options": ["True", "False"],
        "answer": [0],
        "explanation": "Inserting untrusted content through innerHTML can cause injected HTML or scripts to be interpreted."
    },

    {
        "id": "q8",
        "module": "authentication",
        "type": "multi",
        "question": "Which practices help improve account security? Select all correct answers.",
        "options": [
            "Using strong, unique passwords",
            "Implementing account lockout protections",
            "Using multi-factor authentication",
            "Sharing passwords with other users"
        ],
        "answer": [0, 1, 2],
        "explanation": "Strong unique passwords, account protection and multi-factor authentication improve account security."
    },

    {
        "id": "q9",
        "module": "authentication",
        "type": "single",
        "question": "What is the primary purpose of session management?",
        "options": [
            "To manage a user's authenticated interaction with an application",
            "To automatically delete user accounts",
            "To expose private user information",
            "To remove all website security controls"
        ],
        "answer": [0],
        "explanation": "Session management maintains and controls a user's authenticated interaction with an application."
    },

    {
        "id": "q10",
        "module": "security-misconfigurations",
        "type": "single",
        "question": "Which of the following is an example of a security misconfiguration?",
        "options": [
            "Leaving default administrator credentials unchanged",
            "Using strong unique passwords",
            "Enabling appropriate security headers",
            "Restricting access to sensitive files"
        ],
        "answer": [0],
        "explanation": "Leaving default credentials unchanged can allow unauthorized access."
    }

]


# -----------------------------------------
# DATABASE SETUP
# -----------------------------------------

def initialize_database():

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            password TEXT NOT NULL
        )
    """)

    cursor.execute(
        "SELECT * FROM employees WHERE username = ?",
        ("admin",)
    )

    if cursor.fetchone() is None:

        cursor.execute("""
            INSERT INTO employees (username, password)
            VALUES (?, ?)
        """, ("admin", "CyberLab@123"))

    connection.commit()
    connection.close()


initialize_database()


# -----------------------------------------
# MODULE PROGRESS HELPERS
# Retained for compatibility with existing pages
# -----------------------------------------

def get_completed_modules():

    return session.get("completed_modules", [])


def mark_module_completed(module_id):

    if module_id not in MODULES:
        return False

    completed = get_completed_modules()

    if module_id not in completed:
        completed.append(module_id)

    session["completed_modules"] = completed
    session.modified = True

    return True


def get_pending_modules():

    completed = get_completed_modules()

    return {
        module_id: module_name
        for module_id, module_name in MODULES.items()
        if module_id not in completed
    }


def all_modules_completed():

    return len(get_pending_modules()) == 0


# -----------------------------------------
# HOME PAGE
# -----------------------------------------

@app.route('/')
def home():
    return render_template('index.html')


# -----------------------------------------
# LEARNING HUB
# -----------------------------------------

@app.route('/learn')
def learn():
    return render_template('learn.html')


# -----------------------------------------
# THEORY MODULES
# -----------------------------------------

@app.route('/learn/introduction')
def introduction():
    return render_template('modules/introduction.html')


@app.route('/learn/reconnaissance')
def reconnaissance():
    return render_template('modules/reconnaissance.html')


@app.route('/learn/sql-injection')
def sql_injection():
    return render_template('modules/sql_injection.html')


@app.route('/learn/xss')
def xss():
    return render_template('modules/xss.html')


@app.route('/learn/authentication')
def authentication():
    return render_template('modules/authentication.html')


@app.route('/learn/security-misconfigurations')
def security_misconfigurations():
    return render_template('modules/security_misconfigurations.html')


# -----------------------------------------
# EXISTING INTRODUCTION QUIZ
# -----------------------------------------

@app.route('/quiz/introduction')
def introduction_quiz():
    return render_template('quizzes/introduction.html')


# -----------------------------------------
# MODULE COMPLETION API
# Retained for existing labs
# -----------------------------------------

@app.route('/api/complete-module', methods=['POST'])
def complete_module():

    data = request.get_json(silent=True) or {}

    module_id = data.get("module")

    if not module_id or module_id not in MODULES:

        return jsonify({
            "success": False,
            "message": "Invalid module."
        }), 400

    mark_module_completed(module_id)

    return jsonify({
        "success": True,
        "message": MODULES[module_id] + " completed successfully!",
        "completed_modules": get_completed_modules(),
        "pending_modules": get_pending_modules(),
        "all_completed": all_modules_completed()
    })


# -----------------------------------------
# MODULE PROGRESS PAGE
# Retained for compatibility
# -----------------------------------------

@app.route('/progress')
def progress():

    completed = get_completed_modules()
    pending = get_pending_modules()

    return render_template(
        'progress.html',
        modules=MODULES,
        completed=completed,
        pending=pending,
        completed_count=len(completed),
        total_modules=len(MODULES)
    )


# -----------------------------------------
# FINAL CYBERLAB QUIZ
# -----------------------------------------

@app.route('/quiz')
def final_quiz():

    questions = []

    for question in QUIZ_QUESTIONS:

        shuffled_options = list(enumerate(question["options"]))
        random.shuffle(shuffled_options)

        questions.append({
            "id": question["id"],
            "module": question["module"],
            "type": question["type"],
            "question": question["question"],
            "options": [
                {
                    "original_index": original_index,
                    "text": option
                }
                for original_index, option in shuffled_options
            ]
        })

    session["quiz_questions"] = [
        question["id"] for question in questions
    ]

    session["quiz_option_orders"] = {
        question["id"]: [
            option["original_index"] for option in question["options"]
        ]
        for question in questions
    }

    return render_template(
        'quizzes/final_quiz.html',
        questions=questions
    )


# -----------------------------------------
# SUBMIT FINAL QUIZ
# -----------------------------------------

@app.route('/submit-quiz', methods=['POST'])
def submit_quiz():

    saved_question_ids = session.get("quiz_questions", [])

    if not saved_question_ids:
        return redirect(url_for('final_quiz'))

    score = 0
    review = []

    for question_id in saved_question_ids:

        question = next(
            (q for q in QUIZ_QUESTIONS if q["id"] == question_id),
            None
        )

        if question is None:
            continue

        selected = request.form.getlist(question_id)

        try:
            selected = sorted(int(value) for value in selected)
        except (ValueError, TypeError):
            selected = []

        correct = sorted(question["answer"])

        is_correct = selected == correct

        if is_correct:
            score += 1

        review.append({
            "question": question["question"],
            "type": question["type"],
            "is_correct": is_correct,
            "explanation": question["explanation"],
            "selected_text": [
                question["options"][index]
                for index in selected
                if 0 <= index < len(question["options"])
            ],
            "correct_text": [
                question["options"][index]
                for index in correct
            ]
        })

    total = len(saved_question_ids)

    percentage = round((score / total) * 100) if total else 0

    passed = percentage >= PASS_PERCENTAGE

    session["quiz_result"] = {
        "score": score,
        "total": total,
        "percentage": percentage,
        "passed": passed,
        "review": review
    }

    session.pop("quiz_questions", None)
    session.pop("quiz_option_orders", None)

    return redirect(url_for('scorecard'))


# -----------------------------------------
# FINAL QUIZ SCORECARD
# -----------------------------------------

@app.route('/scorecard')
def scorecard():

    result = session.get("quiz_result")

    if not result:
        return redirect(url_for('final_quiz'))

    # Certificate eligibility depends only on passing the final quiz.
    eligible = result["passed"]

    return render_template(
        'quizzes/scorecard.html',
        result=result,
        eligible=eligible,
        pass_percentage=PASS_PERCENTAGE
    )


# -----------------------------------------
# CYBERLAB COMPLETION CELEBRATION
# -----------------------------------------

@app.route('/completion')
def completion():

    result = session.get("quiz_result")

    if not result:
        return redirect(url_for('final_quiz'))

    # Passing the final quiz unlocks the celebration.
    eligible = result["passed"]

    return render_template(
        'completion.html',
        eligible=eligible,
        result=result
    )


# -----------------------------------------
# CERTIFICATE PAGE
# -----------------------------------------

@app.route('/certificate')
def certificate():

    result = session.get("quiz_result")

    if not result:
        return redirect(url_for('final_quiz'))

    # Only students who pass the final assessment can access the certificate.
    if not result["passed"]:
        return redirect(url_for('completion'))

    return render_template(
        'certificate.html',
        result=result
    )


# -----------------------------------------
# RESET LEARNING PROGRESS
# -----------------------------------------

@app.route('/reset-progress', methods=['POST'])
def reset_progress():

    session.pop("completed_modules", None)
    session.pop("quiz_result", None)
    session.pop("quiz_questions", None)
    session.pop("quiz_option_orders", None)

    return redirect(url_for('home'))


# -----------------------------------------
# PRACTICE LABS
# -----------------------------------------

@app.route('/labs')
def labs():
    return render_template('labs.html')


@app.route('/labs/reconnaissance')
def reconnaissance_lab():
    return render_template('labs/reconnaissance.html')


@app.route('/labs/sql-injection')
def sql_injection_lab():
    return render_template('labs/sql_injection.html')


@app.route('/labs/xss')
def xss_lab():
    return render_template('labs/xss.html')


@app.route('/labs/authentication')
def authentication_lab():
    return render_template('labs/authentication.html')


@app.route('/labs/security-misconfigurations')
def security_misconfigurations_lab():
    return render_template('labs/security_misconfigurations.html')


# -----------------------------------------
# DEMO WEBSITES
# -----------------------------------------

@app.route('/demo-site')
def demo_site():
    return render_template('demo_site.html')


@app.route('/sql-demo')
def sql_demo():
    return render_template('labs/sql_demo.html')


@app.route('/xss-demo')
def xss_demo():
    return render_template('labs/xss_demo.html')


# -----------------------------------------
# AUTHENTICATION DEMO WEBSITE
# -----------------------------------------

@app.route('/auth-demo')
def auth_demo():
    return render_template('labs/auth_demo.html')


# -----------------------------------------
# SQL INJECTION LOGIN API
# -----------------------------------------

@app.route('/api/sql-login', methods=['POST'])
def sql_login():

    data = request.get_json(silent=True) or {}

    username = data.get('username', '')
    password = data.get('password', '')

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    # INTENTIONALLY VULNERABLE QUERY:
    # Used only in this isolated training simulation.

    query = (
        "SELECT * FROM employees "
        f"WHERE username = '{username}' "
        f"AND password = '{password}'"
    )

    try:

        cursor.execute(query)
        result = cursor.fetchone()

        if result:

            if username == "admin" and password == "CyberLab@123":

                response = {
                    "status": "success",
                    "type": "normal",
                    "message": "LOGIN SUCCESSFUL! Welcome, Admin.",
                    "explanation": "The username and password matched the database records."
                }

            else:

                response = {
                    "status": "success",
                    "type": "sql_injection",
                    "message": "SQL INJECTION SUCCESSFUL! Authentication was bypassed.",
                    "explanation": "The injected SQL condition changed the login query and allowed access without the correct password."
                }

        else:

            response = {
                "status": "failed",
                "type": "incorrect",
                "message": "LOGIN FAILED! Invalid username or password.",
                "explanation": "The supplied credentials did not match the database records."
            }

    except sqlite3.Error:

        response = {
            "status": "error",
            "type": "error",
            "message": "SQL ERROR",
            "explanation": "The database could not process the supplied input."
        }

    finally:

        connection.close()

    response["query"] = query

    return jsonify(response)


# -----------------------------------------
# ROBOTS.TXT
# -----------------------------------------

@app.route('/robots.txt')
def robots():

    return (
        "User-agent: *\n"
        "Disallow: /admin-demo\n"
        "Disallow: /private-demo\n"
        "Allow: /\n",
        200,
        {'Content-Type': 'text/plain'}
    )


# -----------------------------------------
# HTML LINK EXTRACTOR
# -----------------------------------------

class LinkExtractor(HTMLParser):

    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):

        if tag == 'a':

            for attr, value in attrs:

                if attr == 'href':
                    self.links.append(value)


# -----------------------------------------
# LOCAL DEMO WEBSITE CLIENT
# -----------------------------------------

def get_demo_client():

    client = app.test_client()

    response = client.get('/demo-site')

    html = response.get_data(as_text=True)

    return client, response, html


# -----------------------------------------
# RECONNAISSANCE TERMINAL API
# -----------------------------------------

@app.route('/api/terminal', methods=['POST'])
def terminal():

    data = request.get_json(silent=True) or {}

    command = data.get('command', '').strip()

    client, response, html = get_demo_client()

    if command == 'curl -I http://127.0.0.1:5000/demo-site':

        headers = dict(response.headers)

        output = '\n'.join(
            f'{key}: {value}'
            for key, value in headers.items()
        )

        return jsonify({
            'output': output,
            'explanation': 'These are the HTTP response headers returned by the local demo website.'
        })

    elif command == 'curl http://127.0.0.1:5000/demo-site':

        return jsonify({
            'output': html,
            'explanation': 'This is the HTML source code of the local demo website.'
        })

    elif command == """curl http://127.0.0.1:5000/demo-site | grep -o 'href="[^"]*"'""":

        extractor = LinkExtractor()
        extractor.feed(html)

        output = '\n'.join(
            f'href="{link}"'
            for link in extractor.links
        )

        return jsonify({
            'output': output or 'No links found.',
            'explanation': 'This command extracts hyperlink destinations from the HTML source.'
        })

    elif command == 'curl http://127.0.0.1:5000/robots.txt':

        robots_response = client.get('/robots.txt')

        return jsonify({
            'output': robots_response.get_data(as_text=True),
            'explanation': 'This file contains instructions for search engine crawlers.'
        })

    else:

        return jsonify({
            'error': 'Command not recognised. Only predefined CyberLab training commands are allowed.'
        }), 400


# -----------------------------------------
# OLD RECONNAISSANCE API
# -----------------------------------------

@app.route('/api/recon/<task>')
def recon_api(task):

    client, response, html = get_demo_client()

    if task == 'headers':

        return jsonify({
            'result': dict(response.headers),
            'message': 'HTTP headers retrieved successfully.'
        })

    elif task == 'source':

        return jsonify({
            'result': html,
            'message': 'HTML source retrieved successfully.'
        })

    elif task == 'links':

        extractor = LinkExtractor()
        extractor.feed(html)

        return jsonify({
            'result': extractor.links,
            'message': 'Website links retrieved successfully.'
        })

    elif task == 'robots':

        robots_response = client.get('/robots.txt')

        return jsonify({
            'result': robots_response.get_data(as_text=True),
            'message': 'Robots.txt retrieved successfully.'
        })

    else:

        return jsonify({
            'error': 'Unknown reconnaissance task.'
        }), 404


# -----------------------------------------
# RUN APPLICATION
# -----------------------------------------

if __name__ == '__main__':

    app.run(debug=True)