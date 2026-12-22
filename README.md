# 🛡️ CyberLab – Interactive Cybersecurity Learning & Practice Platform

CyberLab is an interactive, web-based cybersecurity learning platform developed using Python and Flask. It is designed to help beginners understand fundamental cybersecurity concepts through theoretical learning, practical simulations, interactive quizzes and assessments.

The platform provides a structured learning experience covering important cybersecurity topics while allowing users to explore simulated security scenarios in a controlled educational environment.

---

## 🎯 Project Objectives

- Provide an interactive platform for learning cybersecurity fundamentals.
- Help beginners understand common web security vulnerabilities.
- Combine theoretical concepts with practical demonstrations.
- Simulate common cybersecurity scenarios in a controlled environment.
- Evaluate learning through quizzes and assessments.
- Track learning progress and provide completion recognition.

## ✨ Key Features

- **Learning Modules:** Structured theoretical content covering essential cybersecurity topics.
- **Reconnaissance:** Learn the fundamentals of information gathering and reconnaissance.
- **SQL Injection:** Understand SQL injection vulnerabilities through interactive demonstrations.
- **Cross-Site Scripting (XSS):** Explore DOM-based, stored and other XSS concepts.
- **Authentication:** Learn about authentication mechanisms and related security weaknesses.
- **Security Misconfigurations:** Explore common configuration-related security issues.
- **Interactive Quizzes:** Test knowledge through topic-based assessments.
- **Progress Tracking:** Monitor learning progress through a scorecard.
- **Completion Certificate:** Receive a certificate after successfully completing the final assessment.

## 📚 Learning Modules

1. Introduction to Cybersecurity
2. Reconnaissance
3. SQL Injection
4. Cross-Site Scripting (XSS)
5. Authentication
6. Security Misconfigurations

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| HTML5 | Webpage structure |
| CSS3 | Styling and layout |
| JavaScript | Interactive functionality |
| SQLite | Database management |
| Visual Studio Code | Development environment |

## 🚀 Getting Started

Follow these steps to run CyberLab locally.

### Prerequisites

- Python 3 installed
- Visual Studio Code (recommended)
- Git

### Installation

**1. Clone the repository**

```bash
git clone https://github.com/shriyamorajkar02/CyberLab.git
```

**2. Navigate to the project directory**

```bash
cd CyberLab
```

**3. Create a virtual environment**

```bash
python -m venv venv
```

**4. Activate the virtual environment**

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

**5. Install Flask**

```bash
pip install flask
```

**6. Run the application**

```bash
python app.py
```

**7. Open the application**

Visit:

```text
http://127.0.0.1:5000
```

## 📁 Project Structure

```text
CyberLab/
│
├── app.py
├── cyberlab.db
├── README.md
├── .gitignore
│
├── docs/
│   └── CyberLab_Project_Report.pdf
│
└── templates/
    ├── certificate.html
    ├── completion.html
    ├── demo_site.html
    ├── index.html
    ├── labs.html
    ├── learn.html
    │
    ├── labs/
    │   ├── authentication.html
    │   ├── reconnaissance.html
    │   ├── security_misconfigurations.html
    │   ├── sql_demo.html
    │   ├── sql_injection.html
    │   ├── xss_demo.html
    │   └── xss.html
    │
    ├── modules/
    │   ├── introduction.html
    │   ├── reconnaissance.html
    │   ├── sql_injection.html
    │   ├── xss.html
    │   ├── authentication.html
    │   └── security_misconfigurations.html
    │
    └── quizzes/
        ├── introduction.html
        ├── final_quiz.html
        └── scorecard.html
```

## 📄 Project Documentation

For detailed information about the project's objectives, implementation, working, technologies and future scope, refer to the complete project report.

**[📥 View CyberLab Project Report (PDF)](docs/CyberLab_Project_Report.pdf)**

## 🔮 Future Scope

- Add more advanced cybersecurity learning modules.
- Introduce additional practical security challenges.
- Expand quiz categories and assessment options.
- Improve progress analytics and performance tracking.
- Introduce additional learning resources and demonstrations.

## 🔐 Disclaimer

CyberLab is developed strictly for educational purposes. Its demonstrations and simulated vulnerabilities are intended to help learners understand cybersecurity concepts in a controlled environment.

Users should practise cybersecurity techniques responsibly and only on systems they own or have explicit permission to test.

## 👩‍💻 Developer

**Shriya Morajkar**

GitHub: [@shriyamorajkar02](https://github.com/shriyamorajkar02)

---

*CyberLab – Learn. Explore. Practice. Secure.*
