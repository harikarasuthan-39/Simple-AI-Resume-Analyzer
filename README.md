# 📄 AI Resume Analyzer

A simple Streamlit web app that uses AI (through the OpenRouter API) to analyze a PDF resume and give feedback: a score out of 100, skills found, strengths, areas to improve, suggestions, suitable job roles, and missing/recommended skills.

Built as an internship / student project. The code is intentionally kept simple and easy to read.

---

## 🧰 Tech Stack

- **Python**
- **Streamlit** – web interface
- **PyPDF2** – extracting text from PDF resumes
- **OpenRouter API** – AI analysis (called directly with `requests`, no SDK)
- **python-dotenv** – loading the API key safely from a `.env` file

---

## 📁 Project Structure

```
ai-resume-analyzer/
│
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── .env.example         # Example env file (safe to commit, no real key)
├── .gitignore           # Files ignored by Git (includes .env)
└── README.md            # This file
```

---

## 🚀 Step 1: Install Requirements

Make sure you have **Python 3.9+** installed. Then, from inside the project folder, run:

```bash
pip install -r requirements.txt
```

(Optional but recommended: use a virtual environment first)

```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # macOS / Linux
pip install -r requirements.txt
```

---

## 🔑 Step 2: Create Your `.env` File

1. Get a free API key from [https://openrouter.ai/keys](https://openrouter.ai/keys)
2. In the project folder, create a new file named exactly `.env`
3. Add this single line to it, replacing the placeholder with your real key:

```
OPENROUTER_API_KEY=your_key_here
```

**Important:**
- Never share this file or upload it to GitHub.
- The `.gitignore` file already excludes `.env` for you.
- The app will never display your key anywhere on screen.

---

## ▶️ Step 3: Run the Application

From the project folder, run:

```bash
streamlit run app.py
```

This will open the app automatically in your browser (usually at `http://localhost:8501`).

---

## 🧪 Step 4: Test the Application

1. Open the app in your browser.
2. Upload a PDF resume using the upload box.
3. Click **Analyze Resume**.
4. Wait for the loading spinner — the AI is reading and analyzing your resume.
5. Check the results:
   - Resume Score
   - Skills Found
   - Strengths
   - Areas to Improve
   - Suggestions
   - Suitable Job Roles
   - Missing/Recommended Skills

**Things to test on purpose (to check error handling):**
- Click "Analyze Resume" without uploading a file → should show a warning.
- Upload a non-resume PDF or a scanned image PDF with no real text → should show an error about no readable text.
- Temporarily rename/remove your `.env` file → should show a missing API key error.

---

## 🤖 About the AI Model

This project uses the OpenRouter API directly (`https://openrouter.ai/api/v1/chat/completions`) with the `requests` library — no OpenAI SDK involved.

The model used is set in `app.py`:

```python
MODEL_NAME = "openrouter/free"
```

`openrouter/free` is OpenRouter's **Free Models Router** — it automatically picks a currently-free model for each request instead of pointing at one specific model. This matters because individual `:free` model slugs (e.g. `z-ai/glm-4.5-air:free`) can get moved to paid-only at any time, which causes a 404 error like:

```
"This model is unavailable for free. The paid version is available now - use this slug instead: z-ai/glm-4.5-air"
```

Using the router avoids that. If you'd rather pin a specific free model instead:

1. Go to [https://openrouter.ai/models](https://openrouter.ai/models)
2. Filter by **Price: Free**
3. Copy the model's ID (for example `meta-llama/llama-3.3-70b-instruct:free`)
4. Paste it into the `MODEL_NAME` variable in `app.py`

No other code changes are needed either way.

---

## 🛡️ Security Notes

- The API key is **never** hardcoded in `app.py`. It is loaded from `.env` using `python-dotenv`.
- `.env` is listed in `.gitignore`, so it will not be uploaded to GitHub.
- The app never prints or displays the API key anywhere in the UI.
- Error messages shown to the user are generic and do not leak sensitive details (like the raw API key or full server responses).

---

## ☁️ Step 5: Upload This Project to GitHub Safely

1. Make sure your `.env` file exists locally but is **not** tracked by Git (it's already in `.gitignore`).
2. Initialize Git in the project folder:

```bash
git init
git add .
git commit -m "Initial commit - AI Resume Analyzer"
```

3. Double-check `.env` is NOT included in the commit:

```bash
git status
```

You should **not** see `.env` listed. If it somehow appears, run:

```bash
git rm --cached .env
```

4. Create a new empty repository on GitHub (do not initialize it with a README).
5. Connect and push your local project:

```bash
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/ai-resume-analyzer.git
git push -u origin main
```

6. On GitHub, confirm that only these files are visible: `app.py`, `requirements.txt`, `.env.example`, `.gitignore`, `README.md`. Your real `.env` file (with your actual API key) should never appear.

---

## 🧠 How It Works (Simple Explanation)

1. **Upload:** The user uploads a PDF resume through the Streamlit file uploader.
2. **Extract:** `PyPDF2` reads through every page of the PDF and pulls out the plain text.
3. **Prompt:** The extracted resume text is placed inside a prompt that asks the AI to return a structured JSON analysis (score, skills, strengths, etc.).
4. **API Call:** The app sends this prompt to OpenRouter's chat completions endpoint using a normal `POST` request with `requests`, including the API key in the `Authorization` header.
5. **Response:** OpenRouter returns the AI's reply. The app parses that reply as JSON.
6. **Display:** Each part of the JSON (score, skills, strengths, etc.) is displayed in its own clean card/section on the page.

That's it — no database, no login system, no complicated frameworks. Just: upload → extract → ask AI → show results.

---

## 📌 Notes for Improvement (Optional Ideas)

- Support `.docx` resumes in addition to PDF.
- Let the user pick the AI model from a dropdown in the UI.
- Add a "Download analysis as PDF/Text" button.
- Compare multiple resumes side by side.

These are optional — not required for the core project to work.
