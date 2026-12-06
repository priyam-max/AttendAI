# 🎓 Attend AI – Multimodal AI Classroom Attendance Platform

An intelligent, full-stack AI classroom attendance platform built with **Python** and **Streamlit** that automates student check-in and classroom roll call using **Face Recognition** and **Voice Recognition**. Attend AI provides separate Student and Teacher portals, QR/invite-code enrollment, cloud database persistence, and session-wise attendance analytics through an interactive web interface.

---

## 🚀 Live Demo

🔗 **Live Application:**
https://attend-ai-priya.streamlit.app

🔗 **GitHub Repository:**
https://github.com/priyam-max/AttendAI

---

## ✨ Features

### 🧑‍🎓 Student Portal
- **Face ID Login & Registration** using camera capture
- **New Profile Onboarding** with face embedding extraction and optional voice enrollment
- **Instant Course Enrollment** via join code or scanned QR link (`?join-code=...`)
- **Personal Attendance Dashboard** showing enrolled subjects and attended vs. total classes
- **Course Unenrollment** with real-time database updates

### 👩‍🏫 Teacher Portal
- **Secure Authentication** with `bcrypt` password hashing for teacher registration and login
- **Subject Management** to create courses and track enrolled students & total classes
- **QR & Link Sharing** to generate scannable QR codes and shareable join links for students
- **Multi-Photo Face Attendance** to upload or capture multiple classroom photos and mark all detected students present in one scan
- **Voice-Based Attendance** to process bulk classroom audio and identify speakers automatically
- **Attendance Records** with session-by-session summaries and present/total counts

### 🧠 AI & Biometric Pipelines
- **128-D Face Embeddings** extracted using `dlib` frontal face detector, 68-landmark shape predictor, and ResNet face recognition model
- **Linear SVM Classifier** (`Scikit-learn`) trained on enrolled student face embeddings with balanced class weights
- **Speaker Embeddings** generated using `Resemblyzer` (`VoiceEncoder`)
- **Audio Segmentation** at 16 kHz using `Librosa` (`top_db=30`) with cosine/dot-product similarity matching

### ☁️ Cloud Hosting & Persistence
- **Supabase (PostgreSQL)** for storing students, teachers, subjects, enrollments, embeddings, and attendance logs
- **Streamlit Community Cloud** deployment for live public access

---

## 🛠️ Tech Stack

### Frontend & UI
- Python
- Streamlit
- Custom CSS & HTML Components

### Face Recognition AI
- `dlib` (`dlib-bin`)
- `face_recognition_models`
- `scikit-learn` (Linear SVC)
- Pillow (PIL) & NumPy

### Voice Recognition AI
- `resemblyzer`
- `librosa`
- NumPy

### Database & Security
- Supabase (PostgreSQL)
- `bcrypt`

### Utilities & Deployment
- `segno` (QR Code Generation)
- `pandas`
- Streamlit Community Cloud

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    U[User: Student / Teacher] --> UI[Streamlit Web Interface]
    UI --> SP[Student Portal]
    UI --> TP[Teacher Portal]

    SP --> FP[Face Pipeline: dlib 128-D + Linear SVM]
    SP --> VP[Voice Pipeline: Resemblyzer + Librosa]
    TP --> FP
    TP --> VP
    TP --> QR[QR Share: Segno]

    FP --> DB[(Supabase PostgreSQL)]
    VP --> DB
    SP --> DB
    TP --> DB
```

---

## 📁 Project Structure

```text
AttendAI/
├── assets/
│   └── logo.png
├── src/
│   ├── components/
│   │   ├── dialog_add_photo.py
│   │   ├── dialog_attendance_results.py
│   │   ├── dialog_auto_enroll.py
│   │   ├── dialog_create_subject.py
│   │   ├── dialog_enroll.py
│   │   ├── dialog_share_subject.py
│   │   ├── dialog_voice_attendance.py
│   │   ├── footer.py
│   │   ├── header.py
│   │   └── subject_card.py
│   ├── database/
│   │   ├── config.py
│   │   └── db.py
│   ├── pipelines/
│   │   ├── face_pipeline.py
│   │   └── voice_pipeline.py
│   ├── screens/
│   │   ├── home_screen.py
│   │   ├── student_screen.py
│   │   └── teacher_screen.py
│   └── ui/
│       └── base_layout.py
├── app.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation & Setup

### Clone the Repository
```bash
git clone https://github.com/priyam-max/AttendAI.git
cd AttendAI
```

### Create Virtual Environment & Install Dependencies
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Configure Secrets
Create a `.streamlit/secrets.toml` file in the root directory:
```toml
SUPABASE_URL = "your_supabase_project_url"
SUPABASE_KEY = "your_supabase_anon_or_service_key"
```

### Run the Application
```bash
streamlit run app.py
```

Open:
```text
http://localhost:8501
```

---

## 🎯 Key Learnings

Through this project, I gained practical experience in:
- Multimodal AI Integration (Face & Voice Recognition)
- 128-D Feature Embeddings & SVM Classification (`dlib` + `Scikit-learn`)
- Audio Signal Processing & Speaker Verification (`Librosa` + `Resemblyzer`)
- Role-Based Authentication & `bcrypt` Password Hashing
- Cloud PostgreSQL Integration with Supabase
- QR Code Generation & Query-Parameter Auto-Enrollment
- Full-Stack Streamlit Deployment on Streamlit Community Cloud

---

## 🚀 Future Enhancements

- Live Classroom Video Stream Attendance
- Exportable CSV / PDF Attendance Reports
- Automated Low-Attendance Email Alerts
- Anti-Spoofing / Liveness Detection for Face ID
- Multi-Section & Semester Analytics Dashboard

---

## 👩‍💻 Author

- **Priya M**
- Electronics & Communication Engineering
- Bangalore Institute of Technology

---

## 📜 License

This project is developed for educational, learning, and portfolio purposes.
