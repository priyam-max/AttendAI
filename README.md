# Attend AI

**AI-Powered Classroom Attendance System** built with Python and Streamlit, combining **face recognition** and **voice recognition** for fast, automated attendance tracking.

## Live Demo

**[Launch Attend AI Live App](https://attend-ai-priya.streamlit.app)**

---

## Features

### Student Portal
- **Face ID Login & Registration**: Sign in using camera-based face recognition; new students can register their face profile and optional voice profile.
- **QR & Join-Code Enrollment**: Join classes instantly by scanning a teacher's QR code or opening the invite link (`?join-code=...`).
- **Attendance Dashboard**: View enrolled courses and track attended vs. total classes.

### Teacher Portal
- **Subject Management**: Create courses and share class invite links and QR codes (`Segno`).
- **Multi-Photo Face Attendance**: Upload or capture classroom photos to detect and mark multiple students present simultaneously using `dlib` 128-D face embeddings and a `scikit-learn` linear SVM classifier.
- **Voice Attendance**: Run speaker-verified roll call from classroom audio using `Resemblyzer` voice embeddings and `Librosa` audio segmentation.
- **Attendance Records**: Review session-by-session attendance summaries.

---

## Tech Stack

- **Frontend / Framework**: Python, Streamlit
- **Face Recognition**: `dlib`, `face_recognition_models`, `scikit-learn` (Linear SVC)
- **Voice Recognition**: `resemblyzer`, `librosa`
- **Database & Auth**: Supabase (PostgreSQL), `bcrypt`
- **Utilities**: `numpy`, `pandas`, `pillow`, `segno`

---

## Project Structure

```text
AttendAI/
├── app.py                     # Main Streamlit entry point & routing
├── assets/
│   └── logo.png               # Attend AI app logo
├── requirements.txt           # Python dependencies
└── src/
    ├── components/            # Header, footer, cards, and modals/dialogs
    ├── database/              # Supabase client config & DB helpers
    ├── pipelines/             # Face & voice recognition AI pipelines
    ├── screens/               # Home, Student, and Teacher screens
    └── ui/                    # Global layout & styling
```

---

## Run Locally

1. **Clone the repository**
   ```bash
   git clone https://github.com/priyam-max/AttendAI.git
   cd AttendAI
   ```

2. **Create a virtual environment & install dependencies**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Configure Supabase secrets**
   Create `.streamlit/secrets.toml`:
   ```toml
   SUPABASE_URL = "your-supabase-url"
   SUPABASE_KEY = "your-supabase-key"
   ```

4. **Start the app**
   ```bash
   streamlit run app.py
   ```

---

Created by **Priya**
