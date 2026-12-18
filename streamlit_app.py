import json
import random
from datetime import datetime
from pathlib import Path

import pandas as pd
import streamlit as st

from questions import QUESTIONS

st.set_page_config(
    page_title="Python MCQ Quiz",
    page_icon="🐍",
    layout="wide",
)

HISTORY_FILE = Path("results_history.json")
TOPICS = sorted({q["topic"] for q in QUESTIONS})
DIFFICULTIES = ["easy", "medium", "hard"]


def load_history():
    """Read saved attempts from JSON, safely handling a missing or invalid file."""
    try:
        with HISTORY_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
        return data if isinstance(data, list) else []
    except (FileNotFoundError, json.JSONDecodeError, OSError):
        return []


def save_attempt(attempt):
    """Save one contestant's attempt to the shared JSON history file."""
    history = load_history()
    history.append(attempt)
    temp_file = HISTORY_FILE.with_suffix(".tmp")
    with temp_file.open("w", encoding="utf-8") as file:
        json.dump(history, file, indent=2)
    temp_file.replace(HISTORY_FILE)


def make_quiz(topic, difficulty, count, shuffle):
    selected = QUESTIONS.copy()
    if topic != "All topics":
        selected = [q for q in selected if q["topic"] == topic]
    if difficulty != "All levels":
        selected = [q for q in selected if q["difficulty"] == difficulty]
    if shuffle:
        random.shuffle(selected)
    return selected[:count]


def calculate_results(questions, answers):
    correct_count = 0
    topic_stats = {}
    difficulty_stats = {}

    for index, question in enumerate(questions):
        selected = answers.get(str(index))
        selected_letter = selected[0] if selected else None
        is_correct = selected_letter == question["answer"]
        correct_count += int(is_correct)

        for stats, key in (
            (topic_stats, question["topic"]),
            (difficulty_stats, question["difficulty"]),
        ):
            stats.setdefault(key, {"correct": 0, "total": 0})
            stats[key]["total"] += 1
            if is_correct:
                stats[key]["correct"] += 1

    total = len(questions)
    percentage = round(correct_count / total * 100, 1) if total else 0
    return correct_count, total, percentage, topic_stats, difficulty_stats


def show_individual_dashboard():
    st.title("📊 Your Performance Dashboard")
    st.write("Enter the same username you used when taking the quiz.")
    username = st.text_input("Contestant username", key="dashboard_username").strip()

    if not username:
        st.info("Enter your username to view your results.")
        return

    history = [
        item for item in load_history()
        if str(item.get("username", "")).strip().casefold() == username.casefold()
    ]

    if not history:
        st.warning("No saved attempts found for this username.")
        return

    history_df = pd.DataFrame(history)
    history_df["score_percent"] = pd.to_numeric(
        history_df["score_percent"], errors="coerce"
    )
    history_df = history_df.dropna(subset=["score_percent"]).reset_index(drop=True)
    if history_df.empty:
        st.info("There are no valid score records for this username yet.")
        return

    st.subheader(f"Results for {username}")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Attempts", len(history_df))
    c2.metric("Average score", f"{history_df['score_percent'].mean():.1f}%")
    c3.metric("Best score", f"{history_df['score_percent'].max():.1f}%")
    c4.metric("Latest score", f"{history_df.iloc[-1]['score_percent']:.1f}%")

    # st.subheader("Your score trend")
    # trend = history_df.copy()
    # trend["Attempt"] = range(1, len(trend) + 1)
    # st.line_chart(trend.set_index("Attempt")["score_percent"])

    latest = history[-1]
    topic_breakdown = latest.get("topic_breakdown", {})
    if topic_breakdown:
        st.subheader("Latest attempt: topic-wise performance")
        rows = []
        for topic, stats in topic_breakdown.items():
            total = stats.get("total", 0)
            correct = stats.get("correct", 0)
            rows.append({
                "Topic": topic,
                "Correct": correct,
                "Total": total,
                "Score (%)": round(correct / total * 100, 1) if total else 0,
            })
        topic_df = pd.DataFrame(rows)
        st.bar_chart(topic_df.set_index("Topic")["Score (%)"])
        st.dataframe(topic_df, use_container_width=True, hide_index=True)

    difficulty_breakdown = latest.get("difficulty_breakdown", {})
    if difficulty_breakdown:
        st.subheader("Latest attempt: difficulty-wise performance")
        rows = []
        for level, stats in difficulty_breakdown.items():
            total = stats.get("total", 0)
            correct = stats.get("correct", 0)
            rows.append({
                "Difficulty": level.title(),
                "Correct": correct,
                "Total": total,
                "Score (%)": round(correct / total * 100, 1) if total else 0,
            })
        st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

    st.subheader("Your previous attempts")
    columns = [
        col for col in ["date", "score_percent", "correct", "total_questions"]
        if col in history_df.columns
    ]
    recent = history_df[columns].iloc[::-1].rename(columns={
        "date": "Date",
        "score_percent": "Score (%)",
        "correct": "Correct answers",
        "total_questions": "Total questions",
    })
    st.dataframe(recent, use_container_width=True, hide_index=True)


def show_quiz():
    st.title("🐍 Python MCQ Quiz")
    st.write("Enter a username, choose your quiz settings and test your Python knowledge.")

    username = st.text_input(
        "Choose a username",
        max_chars=30,
        key="contestant_username",
        placeholder="Example: python_fan123",
    ).strip()

    with st.sidebar:
        st.header("Quiz settings")
        topic = st.selectbox("Topic", ["All topics"] + TOPICS)
        difficulty = st.selectbox("Difficulty", ["All levels"] + DIFFICULTIES)
        shuffle = st.checkbox("Shuffle questions", value=True)

    available = [
        q for q in QUESTIONS
        if (topic == "All topics" or q["topic"] == topic)
        and (difficulty == "All levels" or q["difficulty"] == difficulty)
    ]
    if not available:
        st.warning("No questions match these settings.")
        return

    count = st.slider(
        "Number of questions",
        min_value=1,
        max_value=len(available),
        value=min(10, len(available)),
    )

    if st.button("Start / Reset quiz", type="primary"):
        if not username:
            st.error("Please enter a username before starting the quiz.")
        else:
            for key in list(st.session_state.keys()):
                if key.startswith("quiz_answer_"):
                    del st.session_state[key]
            st.session_state.quiz_username = username
            st.session_state.quiz_questions = make_quiz(topic, difficulty, count, shuffle)
            st.session_state.quiz_submitted = False
            st.session_state.quiz_answers = {}
            st.session_state.attempt_saved = False
            st.rerun()

    if "quiz_questions" not in st.session_state:
        st.info("Enter a username and click **Start / Reset quiz**.")
        return

    if username and username.casefold() != st.session_state.quiz_username.casefold():
        st.warning("Your username has changed. Reset the quiz to start under the new username.")

    questions = st.session_state.quiz_questions
    if not st.session_state.get("quiz_submitted", False):
        st.caption(f"Contestant: {st.session_state.quiz_username} · {len(questions)} questions")
        with st.form("quiz_form"):
            answers = {}
            for i, question in enumerate(questions):
                st.subheader(f"Question {i + 1}")
                st.write(question["question"])
                st.caption(f"{question['topic']} · {question['difficulty'].title()}")
                answers[str(i)] = st.radio(
                    "Select one answer",
                    question["options"],
                    index=None,
                    key=f"quiz_answer_{i}",
                    label_visibility="collapsed",
                )
                st.divider()
            submitted = st.form_submit_button("Submit quiz", type="primary")

        if submitted:
            missing = [i + 1 for i, answer in enumerate(answers.values()) if answer is None]
            if missing:
                st.error(
                    "Please answer every question before submitting. "
                    f"Unanswered question(s): {', '.join(map(str, missing))}."
                )
            else:
                st.session_state.quiz_answers = answers
                st.session_state.quiz_submitted = True
                st.rerun()

    if st.session_state.get("quiz_submitted", False):
        answers = st.session_state.quiz_answers
        correct, total, percentage, topic_stats, difficulty_stats = calculate_results(
            questions, answers
        )

        if not st.session_state.get("attempt_saved", False):
            weak_topics = [
                name for name, stats in topic_stats.items()
                if stats["total"] and stats["correct"] / stats["total"] * 100 < 60
            ]
            attempt = {
                "username": st.session_state.quiz_username,
                "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "score_percent": percentage,
                "total_questions": total,
                "correct": correct,
                "weak_topics": weak_topics,
                "topic_breakdown": topic_stats,
                "difficulty_breakdown": difficulty_stats,
            }
            save_attempt(attempt)
            st.session_state.attempt_saved = True

        st.header(f"Results for {st.session_state.quiz_username}")
        a, b, c = st.columns(3)
        a.metric("Score", f"{correct}/{total}")
        b.metric("Percentage", f"{percentage}%")
        c.metric("Questions answered", sum(answer is not None for answer in answers.values()))

        st.subheader("Topic-wise performance")
        topic_rows = []
        for name, stats in topic_stats.items():
            topic_rows.append({
                "Topic": name,
                "Correct": stats["correct"],
                "Total": stats["total"],
                "Score (%)": round(stats["correct"] / stats["total"] * 100, 1),
            })
        topic_df = pd.DataFrame(topic_rows)
        st.bar_chart(topic_df.set_index("Topic")["Score (%)"])
        st.dataframe(topic_df, use_container_width=True, hide_index=True)

        st.subheader("Difficulty-wise performance")
        difficulty_rows = []
        for name in DIFFICULTIES:
            if name in difficulty_stats:
                stats = difficulty_stats[name]
                difficulty_rows.append({
                    "Difficulty": name.title(),
                    "Correct": stats["correct"],
                    "Total": stats["total"],
                    "Score (%)": round(stats["correct"] / stats["total"] * 100, 1),
                })
        if difficulty_rows:
            st.dataframe(pd.DataFrame(difficulty_rows), use_container_width=True, hide_index=True)

        st.subheader("Answer review")
        for i, question in enumerate(questions):
            selected = answers.get(str(i))
            is_correct = selected and selected[0] == question["answer"]
            if is_correct:
                st.success(f"Question {i + 1} · Correct")
            else:
                st.error(f"Question {i + 1} · Incorrect")
            st.write(question["question"])
            st.write(f"Your answer: {selected or 'Not answered'}")
            correct_option = next(
                option for option in question["options"]
                if option.startswith(question["answer"] + ")")
            )
            st.write(f"Correct answer: {correct_option}")
            st.divider()

        st.info("Your results are saved under your username. Open the Performance Dashboard and enter the same username to view your history.")
        if st.button("Take another quiz"):
            for key in list(st.session_state.keys()):
                if key.startswith("quiz_answer_"):
                    del st.session_state[key]
            for key in ["quiz_questions", "quiz_submitted", "quiz_answers", "attempt_saved"]:
                st.session_state.pop(key, None)
            st.rerun()


with st.sidebar:
    st.divider()
    page = st.radio("Navigate", ["Take a quiz", "Performance dashboard"])

if page == "Take a quiz":
    show_quiz()
else:
    show_individual_dashboard()
