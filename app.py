"""Interfaith Ethics and Moral Coexistence university survey."""

from pathlib import Path
from datetime import datetime, timedelta

import pandas as pd
import streamlit as st

try:
    import plotly.express as px
except ImportError:
    px = None


st.set_page_config(
    page_title="Interfaith Ethics & Moral Coexistence",
    page_icon="🤝",
    layout="wide",
)

CSV_PATH = Path(__file__).with_name("survey_responses.csv")
ADMIN_PASSCODE = "12345"

TEAM_MEMBERS = [
    "Abdul Wasay (Team Leader)",
    "Abdur Rafay Khan",
    "Mohib Abbasi",
    "Abdul Ahad",
    "Humna Fatima",
]

QUESTIONS = [
    {
        "english": "Do you believe people from all religious backgrounds deserve equal respect?",
        "urdu": "کیا آپ سمجھتے ہیں کہ تمام مذاہب سے تعلق رکھنے والے لوگ برابر احترام کے حقدار ہیں؟",
        "options": [
            ("Strongly agree", "مکمل متفق"),
            ("Agree", "متفق"),
            ("Neutral", "غیر جانبدار"),
            ("Disagree", "غیر متفق"),
            ("Strongly disagree", "مکمل غیر متفق"),
        ],
    },
    {
        "english": "Have you ever witnessed religious discrimination in your surroundings?",
        "urdu": "کیا آپ نے کبھی اپنے ماحول میں مذہبی امتیاز دیکھا ہے؟",
        "options": [("Yes", "ہاں"), ("No", "نہیں"), ("Prefer not to say", "نہیں بتانا چاہتے")],
    },
    {
        "english": "Should universities teach students about religious diversity and tolerance?",
        "urdu": "کیا جامعات کو طلبہ کو مذہبی تنوع اور رواداری کے بارے میں پڑھانا چاہیے؟",
        "options": [
            ("Strongly agree", "مکمل متفق"),
            ("Agree", "متفق"),
            ("Neutral", "غیر جانبدار"),
            ("Disagree", "غیر متفق"),
            ("Strongly disagree", "مکمل غیر متفق"),
        ],
    },
    {
        "english": "Can people from different religious backgrounds work together peacefully?",
        "urdu": "کیا مختلف مذاہب سے تعلق رکھنے والے لوگ پرامن طریقے سے ایک ساتھ کام کر سکتے ہیں؟",
        "options": [("Yes", "ہاں"), ("No", "نہیں"), ("Not sure", "یقین نہیں")],
    },
    {
        "english": "Can social media increase religious misunderstandings?",
        "urdu": "کیا سوشل میڈیا مذہبی غلط فہمیوں کو بڑھا سکتا ہے؟",
        "options": [
            ("Strongly agree", "مکمل متفق"),
            ("Agree", "متفق"),
            ("Neutral", "غیر جانبدار"),
            ("Disagree", "غیر متفق"),
            ("Strongly disagree", "مکمل غیر متفق"),
        ],
    },
    {
        "english": "Should workplaces provide equal opportunities regardless of religion?",
        "urdu": "کیا کام کی جگہوں پر مذہب سے قطع نظر مساوی مواقع فراہم کیے جانے چاہئیں؟",
        "options": [
            ("Strongly agree", "مکمل متفق"),
            ("Agree", "متفق"),
            ("Neutral", "غیر جانبدار"),
            ("Disagree", "غیر متفق"),
            ("Strongly disagree", "مکمل غیر متفق"),
        ],
    },
    {
        "english": "Can religious awareness help reduce discrimination?",
        "urdu": "کیا مذہبی آگاہی امتیاز کو کم کرنے میں مدد دے سکتی ہے؟",
        "options": [("Yes", "ہاں"), ("No", "نہیں"), ("Not sure", "یقین نہیں")],
    },
    {
        "english": "Should universities organize interfaith awareness activities?",
        "urdu": "کیا جامعات کو بین المذاہب آگاہی کی سرگرمیاں منعقد کرنی چاہئیں؟",
        "options": [("Yes", "ہاں"), ("No", "نہیں"), ("Not sure", "یقین نہیں")],
    },
    {
        "english": "Should laws protect the religious rights of all citizens?",
        "urdu": "کیا قوانین کو تمام شہریوں کے مذہبی حقوق کا تحفظ کرنا چاہیے؟",
        "options": [("Yes", "ہاں"), ("No", "نہیں"), ("Not sure", "یقین نہیں")],
    },
    {
        "english": "Can mutual respect improve relationships between communities?",
        "urdu": "کیا باہمی احترام مختلف کمیونٹیز کے درمیان تعلقات کو بہتر بنا سکتا ہے؟",
        "options": [("Yes", "ہاں"), ("No", "نہیں"), ("Not sure", "یقین نہیں")],
    },
    {
        "english": "Can cultural differences sometimes lead to misunderstandings?",
        "urdu": "کیا ثقافتی اختلافات بعض اوقات غلط فہمیوں کا باعث بن سکتے ہیں؟",
        "options": [("Yes", "ہاں"), ("No", "نہیں"), ("Sometimes", "بعض اوقات")],
    },
    {
        "english": "What is the best way to promote interfaith harmony?",
        "urdu": "بین المذاہب ہم آہنگی کو فروغ دینے کا بہترین طریقہ کیا ہے؟",
        "options": [
            ("Education", "تعلیم"),
            ("Equal rights", "مساوی حقوق"),
            ("Dialogue", "مکالمہ / بات چیت"),
            ("Responsible social media", "سوشل میڈیا کا ذمہ دارانہ استعمال"),
            ("All of these", "یہ سب"),
        ],
    },
]

COLUMNS = [
    "Submitted At",
    "Survey Conducted By",
    "Student ID / Roll No.",
    "Department / Program",
    "Semester",
] + [f"Q{i}" for i in range(1, 13)]


def question_label(question, mode):
    if mode == "English Only":
        return question["english"]
    if mode == "Urdu Only":
        return question["urdu"]
    return f'{question["english"]}\n\n{question["urdu"]}'


def option_label(option, mode):
    english, urdu = option
    if mode == "English Only":
        return english
    if mode == "Urdu Only":
        return urdu
    return f"{english} — {urdu}"


def ensure_csv():
    if not CSV_PATH.exists():
        pd.DataFrame(columns=COLUMNS).to_csv(CSV_PATH, index=False)


def load_csv():
    ensure_csv()
    data = pd.read_csv(CSV_PATH, dtype={"Student ID / Roll No.": str})
    for column in COLUMNS:
        if column not in data.columns:
            data[column] = ""
    return data[COLUMNS]


def save_csv(data):
    data.reindex(columns=COLUMNS).to_csv(CSV_PATH, index=False)


def sample_responses():
    answers = [
        ["Strongly agree", "Yes", "Strongly agree", "Yes", "Agree", "Strongly agree", "Yes", "Yes", "Yes", "Yes", "Sometimes", "All of these"],
        ["Agree", "No", "Agree", "Yes", "Neutral", "Agree", "Yes", "Not sure", "Yes", "Yes", "Yes", "Dialogue"],
        ["Strongly agree", "Prefer not to say", "Strongly agree", "Yes", "Agree", "Agree", "Yes", "Yes", "Yes", "Yes", "Sometimes", "Education"],
        ["Neutral", "Yes", "Agree", "Not sure", "Agree", "Strongly agree", "Not sure", "Yes", "Yes", "Yes", "No", "Equal rights"],
        ["Agree", "No", "Strongly agree", "Yes", "Strongly agree", "Agree", "Yes", "Yes", "Yes", "Yes", "Sometimes", "All of these"],
        ["Strongly agree", "Yes", "Agree", "Yes", "Disagree", "Agree", "Yes", "Not sure", "Yes", "Yes", "Sometimes", "Responsible social media"],
        ["Agree", "Prefer not to say", "Strongly agree", "Yes", "Neutral", "Strongly agree", "Yes", "Yes", "Yes", "Yes", "Yes", "All of these"],
        ["Strongly agree", "No", "Agree", "Yes", "Agree", "Agree", "Yes", "Yes", "Not sure", "Yes", "Sometimes", "Dialogue"],
        ["Agree", "Yes", "Agree", "Not sure", "Agree", "Strongly agree", "Yes", "Yes", "Yes", "Yes", "Sometimes", "Education"],
        ["Strongly agree", "No", "Strongly agree", "Yes", "Agree", "Agree", "Yes", "Yes", "Yes", "Yes", "Sometimes", "All of these"],
    ]
    rows = []
    for index, row_answers in enumerate(answers):
        response = {
            "Submitted At": (datetime.now() - timedelta(days=9 - index)).strftime("%Y-%m-%d %H:%M:%S"),
            "Survey Conducted By": TEAM_MEMBERS[index % len(TEAM_MEMBERS)],
            "Student ID / Roll No.": f"DEMO-{index + 1:03d}",
            "Department / Program": ["Social Sciences", "Computer Science", "Business Studies"][index % 3],
            "Semester": str((index % 8) + 1),
        }
        response.update({f"Q{i + 1}": answer for i, answer in enumerate(row_answers)})
        rows.append(response)
    return pd.DataFrame(rows, columns=COLUMNS)


def active_data():
    if st.session_state.get("demo_mode", False):
        if "demo_data" not in st.session_state:
            st.session_state.demo_data = sample_responses()
        return st.session_state.demo_data.copy()
    return load_csv()


def save_active_data(data):
    clean_data = data.reindex(columns=COLUMNS).copy()
    if st.session_state.get("demo_mode", False):
        st.session_state.demo_data = clean_data
    else:
        save_csv(clean_data)


ensure_csv()

st.markdown(
    """
    <style>
    .block-container {padding-top: 1.8rem; padding-bottom: 2rem;}
    [data-testid="stMetric"] {
      background: #f5f8fb; border: 1px solid #e6edf3; padding: 14px 16px;
      border-radius: 12px;
    }
    .urdu {direction: rtl; text-align: right; font-size: 1.08rem; line-height: 1.8;}
    .team-card {background:#f5f8fb;border-radius:12px;padding:12px 16px;margin:8px 0;}
    </style>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.title("Survey Project")
    st.caption("University Research Team")
    language_mode = st.selectbox(
        "Language view / زبان",
        ["Both (English + Urdu)", "English Only", "Urdu Only"],
        index=0,
    )
    st.session_state.language_mode = language_mode

    st.subheader("Team Members")
    for member in TEAM_MEMBERS:
        st.markdown(f"- {member}")

    st.divider()
    if st.button("Demo Mode (Load Sample Data)", use_container_width=True):
        st.session_state.demo_mode = True
        st.session_state.demo_data = sample_responses()
        st.rerun()
    if st.session_state.get("demo_mode", False):
        st.info("Demo mode is active. Changes stay in this session and do not alter the CSV.")
        if st.button("Switch to Real Data", use_container_width=True):
            st.session_state.demo_mode = False
            st.rerun()
    else:
        st.caption("Real survey responses are stored locally in survey_responses.csv.")

    csv_download = active_data().to_csv(index=False).encode("utf-8-sig")
    st.download_button(
        "Download Current Data (CSV)",
        data=csv_download,
        file_name="survey_responses_demo.csv" if st.session_state.get("demo_mode", False) else "survey_responses.csv",
        mime="text/csv",
        use_container_width=True,
    )

st.title("INTERFAITH ETHICS AND MORAL COEXISTENCE")
st.markdown(
    "A university survey exploring respect, religious diversity, and peaceful coexistence."
)
if st.session_state.get("demo_mode", False):
    st.warning("Demo data is being shown. Your real CSV is unchanged.")

survey_tab, analysis_tab, manage_tab = st.tabs(
    ["Take Survey", "Analysis & Charts", "Edit & Manage Data"]
)

with survey_tab:
    st.header("Take Survey")
    st.caption("Please answer all 12 questions. Your responses are saved locally.")
    with st.form("survey_form"):
        st.subheader("Respondent Information")
        respondent_col1, respondent_col2 = st.columns(2)
        with respondent_col1:
            team_member = st.selectbox(
                "Survey Conducted By (Team Member) — optional",
                ["Not specified"] + TEAM_MEMBERS,
            )
            student_id = st.text_input("Student ID / Roll No. (Optional)")
            department = st.text_input("Department / Program *")
        with respondent_col2:
            semester = st.selectbox(
                "Semester *",
                ["Select semester"] + [f"Semester {i}" for i in range(1, 13)],
            )
            st.caption("* Required fields")

        st.subheader("Survey Questions")
        answered_count = sum(
            st.session_state.get(f"survey_q{i}") is not None for i in range(1, 13)
        )
        st.progress(answered_count / len(QUESTIONS), text=f"Survey progress: {answered_count}/12")
        answers = {}
        for index, question in enumerate(QUESTIONS, start=1):
            with st.container(border=True):
                st.markdown(f"**Q{index}. {question_label(question, language_mode)}**")
                selected = st.radio(
                    f"Your response for Q{index}",
                    options=[None] + question["options"],
                    format_func=lambda value, mode=language_mode: (
                        "Select an answer" if value is None else option_label(value, mode)
                    ),
                    index=0,
                    key=f"survey_q{index}",
                    label_visibility="collapsed",
                )
                answers[f"Q{index}"] = selected

        submitted = st.form_submit_button("Submit Survey", type="primary", use_container_width=True)
        if submitted:
            missing_questions = [f"Q{i}" for i, answer in enumerate(answers.values(), start=1) if answer is None]
            if not department.strip() or semester == "Select semester":
                st.error("Please complete the required Department / Program and Semester fields.")
            elif missing_questions:
                st.error("Please answer every question before submitting.")
            else:
                response = {
                    "Submitted At": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "Survey Conducted By": "" if team_member == "Not specified" else team_member,
                    "Student ID / Roll No.": student_id.strip(),
                    "Department / Program": department.strip(),
                    "Semester": semester,
                }
                response.update({key: value[0] for key, value in answers.items()})
                current = active_data()
                updated = pd.concat([current, pd.DataFrame([response])], ignore_index=True)
                save_active_data(updated)
                st.success("Thank you! Your response has been saved successfully.")

with analysis_tab:
    st.header("Analysis & Charts")
    data = active_data()
    if data.empty:
        st.info("No survey responses yet. Submit a response or load sample data in the sidebar.")
    else:
        total_responses = len(data)
        harmony = data["Q12"].dropna().astype(str)
        top_harmony = harmony.value_counts().index[0] if not harmony.empty else "—"
        equal_respect = data["Q1"].dropna().astype(str)
        respect_pct = (
            100 * equal_respect.isin(["Strongly agree", "Agree"]).sum() / len(equal_respect)
            if len(equal_respect)
            else 0
        )
        metric_cols = st.columns(3)
        metric_cols[0].metric("Total Responses", f"{total_responses:,}")
        metric_cols[1].metric("Top Harmony Action (Q12)", top_harmony)
        metric_cols[2].metric("Agree on Equal Respect (Q1)", f"{respect_pct:.1f}%")

        question_options = [f"Q{i}: {question['english']}" for i, question in enumerate(QUESTIONS, start=1)]
        selected_question = st.selectbox("Choose a question to analyze", question_options)
        question_number = int(selected_question.split(":", 1)[0][1:])
        question_col = f"Q{question_number}"
        st.markdown(f"**{question_label(QUESTIONS[question_number - 1], language_mode)}**")
        counts = data[question_col].dropna().astype(str).value_counts().rename_axis("Response").reset_index(name="Count")
        if not counts.empty:
            chart_col1, chart_col2 = st.columns(2)
            if px is not None:
                pie = px.pie(counts, names="Response", values="Count", hole=0.35, title="Response Distribution")
                chart_col1.plotly_chart(pie, use_container_width=True)
                bar = px.bar(counts, x="Response", y="Count", text="Count", title="Responses by Option")
                chart_col2.plotly_chart(bar, use_container_width=True)
            else:
                chart_col1.subheader("Response Distribution")
                chart_col1.bar_chart(counts.set_index("Response")["Count"])
                chart_col2.subheader("Responses by Option")
                chart_col2.bar_chart(counts.set_index("Response")["Count"])

        trend_col, team_col = st.columns(2)
        trend_col.subheader("Responses Over Time")
        dates = pd.to_datetime(data["Submitted At"], errors="coerce").dt.date
        trend = dates.value_counts().sort_index()
        if not trend.empty:
            trend_col.line_chart(trend)
        else:
            trend_col.info("No valid submission dates are available.")

        team_col.subheader("Responses by Team Member")
        team_counts = data["Survey Conducted By"].replace("", "Not specified").value_counts()
        if not team_counts.empty:
            team_col.bar_chart(team_counts)

with manage_tab:
    st.header("Edit & Manage Data")
    st.caption("Administrative access is protected by a simple demo passcode. Hint: 51")
    passcode = st.text_input("Admin passcode", type="password", key="admin_passcode")
    if passcode == ADMIN_PASSCODE:
        st.success("Admin access granted.")
        data = active_data()
        edited_data = st.data_editor(
            data,
            num_rows="dynamic",
            use_container_width=True,
            hide_index=True,
            key="response_editor",
        )
        save_col, reset_col = st.columns(2)
        if save_col.button("Save Table Changes", type="primary"):
            save_active_data(edited_data)
            st.success("Changes saved.")

        if reset_col.button("Reset Real CSV", disabled=st.session_state.get("demo_mode", False)):
            st.session_state.confirm_reset_csv = True
        if st.session_state.get("demo_mode", False):
            st.caption("CSV reset is disabled while demo mode is active.")
        if st.session_state.get("confirm_reset_csv", False):
            st.warning("This permanently removes all real survey responses from the local CSV.")
            confirm_col, cancel_col = st.columns(2)
            if confirm_col.button("Confirm CSV Reset", type="primary"):
                save_csv(pd.DataFrame(columns=COLUMNS))
                st.session_state.confirm_reset_csv = False
                st.success("The real response CSV has been reset.")
                st.rerun()
            if cancel_col.button("Cancel Reset"):
                st.session_state.confirm_reset_csv = False
                st.rerun()
    elif passcode:
        st.error("Incorrect passcode.")
