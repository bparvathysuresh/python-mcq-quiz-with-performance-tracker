# 🐍 Python MCQ Quiz with Performance Tracker

An interactive Python quiz web application built using Streamlit, featuring 100 multiple-choice questions across 10 Python topics, instant performance analysis, and individual contestant dashboards.

Developed during my Data Analytics internship, this project demonstrates Python programming, data handling, and interactive dashboard development.

## 📌 Project Overview

The application allows contestants to test their Python knowledge, review their answers, and track their performance across multiple quiz attempts.

Contestants can enter a username, customize their quiz, view their results, and revisit their individual performance dashboard using the same username.

## 📚 Topics Covered

The question bank contains 100 multiple-choice questions across 10 Python topics, with 10 questions per topic.

- Python Basics
- Operators
- Conditionals
- Loops
- Lists
- Tuples
- Sets
- Dictionaries
- Variables & Data Types
- String Functions

### Difficulty Distribution

| Difficulty | Number of Questions |
|---|---:|
| Easy | 41 |
| Medium | 31 |
| Hard | 28 |
| **Total** | **100** |

## ✨ Key Features

### Interactive Quiz
- Username-based guest participation.
- Select from all topics or choose a specific topic.
- Filter questions by difficulty: Easy, Medium, or Hard.
- Choose the number of questions.
- Shuffle questions for varied quiz attempts.

### Answer Validation
- Requires all questions to be answered before submission.
- Displays the numbers of unanswered questions.
- Prevents submission until all questions have been answered.

### Performance Analysis
- Automatic score and percentage calculation.
- Topic-wise performance breakdown.
- Difficulty-wise performance analysis.
- Identification of topics requiring improvement.
- Review of selected answers and correct answers.

### Individual Performance Dashboard
- View previous quiz attempts using the same username.
- Track total attempts, average score, best score, and latest score.
- View topic-wise and difficulty-wise performance.
- Track score trends across multiple attempts.

## 🛠️ Technologies Used

- **Python** – Quiz logic and application functionality.
- **Streamlit** – Interactive web interface and dashboards.
- **Pandas** – Organizing and displaying performance data.
- **JSON** – Storing quiz attempt history.
- **Random** – Question selection and shuffling.
- **Datetime** – Recording quiz attempt dates and times.

## 📂 Project Structure

```text
python-mcq-quiz-with-performance-tracker/
│
├── questions.py
├── streamlit_app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 🚀 How to Run the Application Locally

### 1. Clone the repository

```bash
git clone https://github.com/your-username/python-mcq-quiz-with-performance-tracker.git
```

### 2. Navigate to the project folder

```bash
cd python-mcq-quiz-with-performance-tracker
```

### 3. Install the required dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the Streamlit application

```bash
streamlit run streamlit_app.py
```

### 5. Open the application

Streamlit will start a local server and open the application in your browser.

The default local address is:

```text
http://localhost:8501
```

## 📊 Application Workflow

1. Enter a contestant username.
2. Select the quiz topic, difficulty, and number of questions.
3. Start the quiz and answer the MCQs.
4. Submit the quiz after answering all questions.
5. View the score, performance breakdown, and answer review.
6. Open the Performance Dashboard and enter the same username to view previous attempts.

## 💾 Data Storage

Quiz attempts are stored in a local JSON file named `results_history.json`.

- The file is automatically created when the first quiz attempt is saved.
- Each attempt stores the contestant username, score, date, topic-wise performance, and difficulty-wise performance.
- Results are retrieved by username to display individual dashboards.

The JSON file is excluded from the GitHub repository using `.gitignore` so that local contestant records are not uploaded.

## 💡 Skills Demonstrated

Python fundamentals · Lists and dictionaries · Functions · Loops · Conditional statements · File handling · JSON data handling · Randomization · Streamlit application development · Pandas · Data organization · Performance analysis

## 🔮 Future Enhancements

- Expand the question bank with SQL, Pandas, NumPy, and other data analytics topics.
- Add more detailed performance visualizations.
- Introduce database-backed storage for persistent result management.
- Deploy the application online for wider participation.

## 📝 Note

This application currently uses username-based guest access and does not include authentication or identity verification. Anyone who knows a contestant's username may be able to view their dashboard.

The current JSON storage is designed for local demonstration and is not intended for reliable multi-user public hosting.