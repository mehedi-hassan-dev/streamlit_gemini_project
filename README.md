# 🤖 AI Note Assistant – Summary, Audio & Quiz Generator

An AI-powered learning assistant built with **Python, Streamlit, and Google Gemini**. Upload up to three images of your study notes and automatically generate Bangla summaries, audio explanations, and topic-based quizzes with correct answers.

---

## 🌐 Live Application

**Try the application here:**

👉 [AI Note Assistant – Live Demo](https://my--first--project.streamlit.app/)

---

## 📌 Project Overview

AI Note Assistant is designed to make learning easier and more interactive.

Users can upload up to **3 images of their study notes**. The application uses Google Gemini to understand the uploaded content and performs three main tasks:

1. **Note Summary Generation:** Generates a concise Bangla summary of the uploaded notes (up to 100 words).
2. **Audio Generation:** Converts the generated Bangla summary into speech so users can listen to their notes.
3. **Quiz Generation:** Creates 3 topic-based quiz questions with correct answers according to the selected difficulty level.

The application provides all these features through a simple and interactive Streamlit web interface.

---

## ✨ Key Features

- 📷 Upload up to 3 images of study notes.
- 🖼️ Supports JPG, JPEG, and PNG image formats.
- 📝 AI-powered note summarization in Bangla.
- 🔊 Converts generated summaries into Bangla audio.
- 🧠 Generates 3 quizzes based on uploaded notes.
- 🎯 Three quiz difficulty levels:
  - Easy
  - Medium
  - Hard
- ✅ Provides correct answers for generated quizzes.
- ⚡ Interactive and user-friendly Streamlit interface.
- ☁️ Deployed using Streamlit Community Cloud.

---

## 🔄 How It Works

The application follows a simple three-step workflow:

### Step 1: Note Summary Generation

Upload up to three images of your study notes. Google Gemini analyzes the images and generates a structured Bangla summary with Markdown formatting.

### Step 2: Audio Generation

The generated summary is converted into Bangla speech using Google Text-to-Speech (gTTS). Users can listen to the generated audio directly from the application.

### Step 3: Quiz Generation

Google Gemini generates three quiz questions based on the uploaded notes. Users can select their preferred difficulty level:

- Easy
- Medium
- Hard

Each generated quiz includes its correct answer.

---

## 🖥️ Application Screenshots

Screenshots of the application interface will be added here.

### 1. Main Application Interface
<img width="1866" height="1010" alt="Screenshot From 2026-12-11 00-30-31" src="https://github.com/user-attachments/assets/b3f33239-a16a-47df-9149-a5fbdbbf983b" />

### 2. Generated Note Summary and Audio
<img width="1866" height="1010" alt="Screenshot From 2026-12-11 00-34-02" src="https://github.com/user-attachments/assets/7b6d58dc-458c-41da-9415-40bfd8227958" />

### 3. AI-Generated Quiz
<img width="1866" height="1010" alt="Screenshot From 2026-12-11 01-19-24" src="https://github.com/user-attachments/assets/af4213e4-0841-4471-a24e-5a2820ef6774" />

---

## 🛠️ Technology Stack

| Technology        | Purpose                                                 |
| ----------------- | ------------------------------------------------------- |
| Python            | Main programming language                               |
| Streamlit         | Web application and user interface                      |
| Google Gemini API | Image understanding, summarization, and quiz generation |
| Google Gen AI SDK | Communication with Gemini models                        |
| gTTS              | Bangla text-to-speech conversion                        |
| Pillow (PIL)      | Image loading and processing                            |
| python-dotenv     | Environment variable management                         |

---

## 📂 Project Structure

```text
Streamlit-Gemini-Project/
│
├── app.py
├── api_calling.py
├── working_image.py
├── working_with_audio.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

### File Description

| File / Folder           | Description                                                                    |
| ----------------------- | ------------------------------------------------------------------------------ |
| `app.py`                | Main Streamlit application                                                     |
| `api_calling.py`        | Gemini API integration, note generation, audio generation, and quiz generation |
| `working_image.py`      | Image upload and Gemini image-processing practice                              |
| `working_with_audio.py` | Standalone text-to-speech practice                                             |
| `requirements.txt`      | Project dependencies                                                           |
| `.env`                  | Stores the Gemini API key locally                                              |
| `.gitignore`            | Specifies files excluded from Git                                              |
| `README.md`             | Project documentation                                                          |

---

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone <https://github.com/mehedi-hassan-dev/streamlit_gemini_project>
```

Navigate to the project directory:

```bash
cd <mehedi-hassan@mehedi-laptop:~$ cd first-project>
```

### 2. Create a Virtual Environment

Create a Python virtual environment:

```bash
python3 -m venv project1venv
```

Activate the environment on Ubuntu/Linux:

```bash
source project1venv/bin/activate
```

### 3. Install Dependencies

Upgrade pip:

```bash
pip install --upgrade pip
```

Install the required packages:

```bash
pip install -r requirements.txt
```

### 4. Configure Gemini API Key

Create a `.env` file in the project root directory.

Add your Google Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Get your API key from:

👉 [Google AI Studio](https://aistudio.google.com/)

**Important:** Never share your API key or commit your `.env` file to GitHub.

### 5. Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

Open the local application in your browser:

```text
http://localhost:8501
```

---

## 📖 How to Use

1. Open the [Live Application](https://my--first--project.streamlit.app/).
2. Upload up to three images of your study notes.
3. Select your preferred quiz difficulty (Easy, Medium, or Hard).
4. Click the **Click the button to initiate AI** button.
5. Wait for the AI-generated note summary.
6. Listen to the generated Bangla audio.
7. Review the generated quiz questions and correct answers.

---

## 🔐 Environment Variables

The project uses environment variables to securely manage API credentials.

| Variable         | Description                          |
| ---------------- | ------------------------------------ |
| `GEMINI_API_KEY` | Google Gemini API authentication key |

For local development, the project uses `python-dotenv` to load credentials from the `.env` file.

For Streamlit Community Cloud deployment, configure the API key through the application's **Secrets** settings.

---

## ☁️ Deployment

The application is deployed using **Streamlit Community Cloud**.

- **Platform:** Streamlit Community Cloud
- **Application:** [AI Note Assistant](https://my--first--project.streamlit.app/)
- **Entry Point:** `app.py`
- **Dependencies:** `requirements.txt`

---

## 🚀 Future Improvements

Some planned improvements for this project include:

- [ ] Support PDF document uploads.
- [ ] Allow users to download generated summaries.
- [ ] Add audio download functionality.
- [ ] Allow users to customize the number of quiz questions.
- [ ] Add more quiz question types.
- [ ] Improve API error handling and input validation.
- [ ] Add quiz evaluation and scoring functionality.

---

## 👨‍💻 Author

**Mehedi Hassan**

- GitHub: [mehedi-hassan-dev](https://github.com/mehedi-hassan-dev)

---
