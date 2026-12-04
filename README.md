# 📚 AI Study Buddy (CS4680 Project)

An AI-powered web application built with **Python**, **Streamlit**, and the **Google Gemini API** (`gemini-2.5-flash`) that turns dense course syllabi and lecture notes into personalized, active-recall study plans and practice quizzes.

## 🎯 Problem & Motivation
Students often waste study time passively rereading notes or struggling to structure complex material before exams. **AI Study Buddy** removes planning friction by transforming raw topics or syllabus outlines into time-blocked active-recall schedules and self-testing quizzes calibrated to the student's academic level.

## ✨ Core Features
- **Personalized Study Plans:** Generates core learning objectives, a time-blocked active-recall schedule based on available study hours, and common pitfalls to avoid.
- **Active-Recall Practice Quizzes:** Converts the exact same syllabus or topic into mixed conceptual and applied multiple-choice questions with a separated answer key and explanations.
- **Level Calibration:** Adapts rigor and terminology for High School, Undergraduate (CS / STEM), or Graduate / Exam Prep learners.
- **Demo Mode:** Optional toggle in the sidebar to inspect the engineered system and user prompts under the hood.

## 🛠️ Prompt Engineering Techniques
1. **Persona Pattern (System Instruction):** Assigns the model the role of an encouraging academic tutor tailored to the selected education level, enforcing structured Markdown and active-recall pedagogy rather than generic summaries.
2. **Few-Shot Pattern (User Prompt):** Provides concrete input-output formatting examples for both Study Plans and Practice Quizzes so the model consistently structures time blocks, question tags, LaTeX math notation, and separated answer keys.

## 🚀 Local Setup & Installation

**Clone the repository:**
   ```bash
   git clone [https://github.com/Shimpling/study-buddy-mvp.git](https://github.com/Shimpling/study-buddy-mvp.git)
   cd study-buddy-mvp
   ```

**Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # Mac/Linux:
   source venv/bin/activate
   ```

**Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

**Configure Your API key**
   ```bash
   //Create a .evn file in the root directory and add your key
   ```

**Run the application**
   ```bash
   streamlit run app.py
   ```