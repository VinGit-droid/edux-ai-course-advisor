# EduX - AI Course Advisor Chatbot

An AI-powered chatbot prototype for EduX, an online
educational learning platform.

The chatbot helps students discover courses, receive
personalized recommendations, compare courses and
generate learning paths using Artificial Intelligence.

## 1. Project Overview

EduX AI Course Advisor is a Python-based chatbot that
uses a Large Language Model (LLM) to assist students
in selecting suitable educational courses.

The application retrieves relevant information from
a sample course catalogue and uses an AI model to
generate conversational responses.

The prototype supports:
- Course discovery
- Personalized recommendations
- Course comparison
- Learning path generation
- Multi-turn conversations

## 2. Project Objectives

- Demonstrate the integration of an AI language model
  into an educational application.
- Assist students in identifying suitable courses.
- Provide course-related information through
  conversational interaction.
- Demonstrate AI-assisted educational guidance.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Chatbot interface |
| Ollama | Local AI model execution |
| OpenAI API | Optional hosted AI integration |
| JSON | Course information storage |
| GitHub | Source code management |

## 4. System Architecture

The application follows a simple retrieval-based
architecture.

Student Question
       |
       v
Streamlit Chat Interface
       |
       v
Python Application
       |
       v
Course Retrieval
       |
       v
JSON Course Database
       |
       v
AI Engine
       |
       v
Ollama / OpenAI API
       |
       v
Generated Chatbot Response

## 5. How It Works

1. The student enters a question through the chatbot.
2. The application searches the course catalogue
   for relevant information.
3. Relevant course details are supplied to the AI.
4. The AI generates an appropriate response.
5. The response is displayed in the chat interface.

## 6. Application Screenshots

### Chatbot Home Screen

![EduX Chatbot Home](screenshots/home.png)

### Course Recommendations

![Course Recommendations](screenshots/recommendation.png)

### Course Comparison

![Course Comparison](screenshots/course_comparison.png)

### Personalized Learning Path

![Learning Path](screenshots/learning_path.png)

## 7. Sample Questions

- Which courses are available for beginners?
- I want to learn Artificial Intelligence.
  Where should I start?
- Compare Python for Beginners and
  Advanced Python Programming.
- Suggest a learning path for data science.
- What are the prerequisites for Machine Learning?

## 8. Installation and Execution

### Prerequisites

- Python 3.10 or later
- Ollama
- A downloaded Ollama model

### Step 1: Download the Repository

Clone the repository or download it as a ZIP file.

### Step 2: Install Python Dependencies

Open a terminal inside the project folder.

Run:

pip install -r requirements.txt

### Step 3: Download the AI Model

Run:

ollama pull qwen2.5:1.5b

### Step 4: Start the Application

Run:

streamlit run app.py

The application will open in your web browser.

### Optional: OpenAI API

The application also supports OpenAI API integration.

Set the following environment variables:

AI_PROVIDER=openai
OPENAI_API_KEY=your-api-key

OpenAI API usage requires an API key and may
incur usage charges.

## 9. Project Limitations

- Uses a sample course catalogue rather than
  a production educational database.
- Course retrieval uses basic keyword matching.
- Recommendations depend on the available
  course information.
- Does not support student authentication
  or actual course enrollment.
- AI responses may require verification.

## 10. Future Enhancements

- Integration with a live educational platform.
- Advanced semantic search and RAG.
- Student profiles and learning preferences.
- Course enrollment integration.
- Multilingual chatbot support.
- Improved recommendation algorithms.

## 11. Conclusion

The EduX AI Course Advisor demonstrates how
Artificial Intelligence can be integrated into
an online educational platform.

It provides a simple conversational interface
through which learners can explore educational
opportunities and receive course guidance.

The prototype demonstrates the practical use
of language models in improving student
interaction with digital learning platforms.