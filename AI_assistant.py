import os
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load API key from .env (local) or Streamlit Secrets (cloud deployment)
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY") or st.secrets.get("GEMINI_API_KEY")

# --- Page Configuration (UI/UX) ---
st.set_page_config(page_title="AI Study Buddy", page_icon="📚", layout="centered")
st.title("📚 AI Study Buddy")
st.caption("Personalized study plans & active-recall quizzes powered by Prompt Engineering")

if not api_key:
    st.error("Missing GEMINI_API_KEY. Add it to your .env file to start.")
    st.stop()

client = genai.Client(api_key=api_key)

# --- Sidebar Controls ---
with st.sidebar:
    st.header("⚙️ Study Settings")
    level = st.selectbox(
        "Education Level",
        ["High School", "Undergraduate ", "Graduate / Exam Prep"],
        index=1,
    )
    mode = st.radio(
        "What do you need?",
        ["Personalized Study Plan", "Practice Quiz"],
    )
    time_or_count = st.slider(
        "Hours available (Plan) / Number of questions (Quiz)",
        min_value=2,
        max_value=10,
        value=4,
    )
    show_prompts = st.checkbox("🔍 Show Engineered Prompts (Demo Mode)", value=False)

# --- Main User Input ---
topic = st.text_area(
    "Enter your topic, syllabus bullet points, or pasted lecture notes:",
    placeholder="e.g., Binary Search Trees: insertion, deletion, time complexity, and tree traversal...",
    height=130,
)

# --- Prompt Engineering Patterns ---
def build_prompts(user_topic: str, student_level: str, selected_mode: str, param: int):
    # PATTERN 1: PERSONA PATTERN (System Instruction)
    # Establishes role, pedagogical tone, and audience calibration.
    system_persona = (
        f"You are an expert, encouraging academic tutor specializing in teaching {student_level} students. "
        "Your goal is to prevent passive rereading by breaking complex material into structured, actionable "
        "active-recall steps. Adapt vocabulary and rigor strictly to the student's level. "
        "Use clean Markdown formatting with clear headings and bullet points."
    )

    # PATTERN 2: FEW-SHOT PATTERN (User Prompt with Concrete Examples)
    # Anchors the output structure, conciseness, and formatting reliability.
    if selected_mode == "Personalized Study Plan":
        user_prompt = f"""Create a focused {param}-hour study plan for the topic provided below. Follow the exact structure shown in the example.

### Example Input:
Topic: HTTP & REST APIs | Hours: 2

### Example Output:
#### 🎯 Core Learning Objectives
- Differentiate stateful vs. stateless communication.
- Map CRUD operations to HTTP methods (GET, POST, PUT, DELETE).

#### ⏱️ Time-Blocked Schedule
- **Block 1 (45 min) — Concept Mapping:** Diagram the request-response lifecycle and status code families (2xx, 4xx, 5xx).
- **Block 2 (45 min) — Hands-On Trace:** Inspect real API headers and JSON payloads using curl or browser DevTools.
- **Block 3 (30 min) — Active Recall Check:** Close notes and write out all idempotent HTTP methods from memory.

#### ⚠️ Common Pitfall to Watch
- Confusing `401 Unauthorized` (unauthenticated) with `403 Forbidden` (authenticated, but lacking permissions).

---
### Actual Task:
Topic: {user_topic} | Hours: {param}
Output:"""

    else:  # Practice Quiz
        user_prompt = f"""Generate a {param}-question active-recall quiz on the topic provided below. Mix conceptual and applied questions, and place all answers at the bottom. Follow the exact format shown in the example.

### Example Input:
Topic: Big-O Notation | Questions: 2

### Example Output:
**Q1 (Conceptual):** Why do we drop constant factors when expressing asymptotic time complexity in Big-O notation?
- A) Constants are always equal to 1 in modern CPUs
- B) Big-O describes growth rate as input size $n \\to \\infty$, where dominant terms outweigh constants
- C) Constants only affect space complexity

**Q2 (Applied):** What is the worst-case time complexity of searching for an element in an unsorted array of size $n$?
- A) $O(1)$
- B) $O(\\log n)$
- C) $O(n)$

---
#### ✅ Answer Key & Explanations
1. **B** — As $n$ grows arbitrarily large, the highest-order term dictates scalability.
2. **C** — Without ordering, you may have to inspect every element up to the end of the array.

---
### Actual Task:
Topic: {user_topic} | Questions: {param}
Output:"""

    return system_persona, user_prompt

# --- Generate Output ---
if st.button("Generate Study Material", type="primary", use_container_width=True):
    if not topic.strip():
        st.warning("Please enter a topic or some notes first.")
    else:
        sys_prompt, final_prompt = build_prompts(topic, level, mode, time_or_count)

        if show_prompts:
            with st.expander("🛠️ Prompt Engineering Under the Hood", expanded=True):
                st.markdown("**1. Persona Pattern (System Instruction):**")
                st.code(sys_prompt, language="text")
                st.markdown("**2. Few-Shot Pattern (User Prompt):**")
                st.code(final_prompt, language="markdown")

        with st.spinner("Building your study guide..."):
            try:
                response = client.models.generate_content(
                    model="gemini-3.8-flash",
                    contents=final_prompt,
                    config=types.GenerateContentConfig(
                        system_instruction=sys_prompt,
                        temperature=0.4,
                    ),
                )
                st.divider()
                st.markdown(response.text)
            except Exception as e:
                st.error(f"API Error: {e}")