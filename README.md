# AI Resume Analyzer

An AI-powered Resume Analyzer built with **Python**, **Streamlit**, and the **OpenAI API**. The application analyzes resumes, compares them with job descriptions, and provides intelligent feedback to help users improve their resumes.

## Features

- 📄 Upload resumes in PDF format
- 🤖 AI-powered resume analysis
- 🎯 Compare resumes with job descriptions
- 💡 Personalized improvement suggestions
- ⚡ Interactive Streamlit interface

## Technologies Used

- Python
- Streamlit
- OpenAI API
- PyPDF / PyPDF2
- python-dotenv

## Project Structure

```
AI Resume Analyzer/
│── main.py
│── README.md
│── requirements.txt
│── .gitignore
│── .streamlit/
```

## Installation

1. Clone the repository:

```bash
git clone <repository-url>
```

2. Navigate to the project:

```bash
cd AI-Resume-Analyzer
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the project root and add your OpenAI API key:

```
OPENAI_API_KEY=your_api_key_here
```

5. Run the application:

```bash
streamlit run main.py
```

## Output

The application analyzes uploaded resumes, compares them with job descriptions, and provides AI-generated feedback and suggestions for improvement.

## Author

**Rewa Sharma**