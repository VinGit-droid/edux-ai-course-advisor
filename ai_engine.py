"""
EduX AI Engine

This module handles the AI-related operations of the EduX chatbot.
It loads the course catalogue, searches for relevant courses,
prepares the AI prompt and generates chatbot responses using Ollama.
"""

import json
import re
from pathlib import Path

import ollama


# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

"""
The model name must match the model downloaded through Ollama.
"""

MODEL_NAME = "qwen2.5:1.5b"

"""
Find the course database relative to this Python file.
This makes the application independent of the terminal's
current working directory.
"""

COURSE_FILE = Path(__file__).parent / "courses.json"


# --------------------------------------------------
# FUNCTION 1: LOAD COURSES
# --------------------------------------------------

def load_courses():
    '''
    Loads the EduX course catalogue from the JSON file.

    Returns:
        list: A list containing all available courses.

    Raises:
        FileNotFoundError: If courses.json does not exist.
        ValueError: If the JSON file contains invalid data.
    '''

    with open(COURSE_FILE, "r", encoding="utf-8") as file:
        courses = json.load(file)

    return courses


# --------------------------------------------------
# FUNCTION 2: SEARCH COURSES
# --------------------------------------------------

def search_courses(user_query, courses, limit=5):
    '''
    Finds courses that are relevant to the student's question.

    The function uses basic keyword matching.
    It compares the words in the question with course names,
    categories, descriptions and prerequisites.

    Args:
        user_query (str): Question entered by the student.
        courses (list): Complete course catalogue.
        limit (int): Maximum number of courses to return.

    Returns:
        list: Most relevant matching courses.
    '''

    # Convert the question into individual words.
    query_words = set(re.findall(r"\b[a-zA-Z0-9]+\b",
                                 user_query.lower()))

    # Ignore common words that do not help identify courses.
    stop_words = {
        "the", "is", "a", "an", "i", "want", "to", "learn",
        "what", "which", "can", "you", "me", "for", "and",
        "of", "in", "with", "how", "do", "does", "about",
        "please", "recommend", "course", "courses"
    }

    query_words = query_words - stop_words

    scored_courses = []

    for course in courses:

        # Combine searchable course information.
        course_text = " ".join([
            course["name"],
            course["category"],
            course["level"],
            course["description"],
            course["prerequisites"]
        ]).lower()

        course_words = set(
            re.findall(r"\b[a-zA-Z0-9]+\b", course_text)
        )

        # Count how many keywords match.
        score = len(query_words.intersection(course_words))

        if score > 0:
            scored_courses.append((score, course))

    # Sort courses by relevance, highest score first.
    scored_courses.sort(
        key=lambda item: item[0],
        reverse=True
    )

    # Return only the most relevant results.
    results = [
        course for score, course in scored_courses[:limit]
    ]

    # If no keywords match, provide a small selection
    # so the AI can still explain the available catalogue.
    if not results:
        results = courses[:limit]

    return results


# --------------------------------------------------
# FUNCTION 3: FORMAT COURSE INFORMATION
# --------------------------------------------------

def format_course_context(courses):
    '''
    Converts selected course records into readable text.

    This information will be supplied to the AI model
    as context for answering the student's question.

    Args:
        courses (list): Relevant courses retrieved from JSON.

    Returns:
        str: Formatted course information.
    '''

    if not courses:
        return "No matching courses were found."

    formatted_courses = []

    for course in courses:

        details = f"""
        Course ID: {course['course_id']}
        Course Name: {course['name']}
        Category: {course['category']}
        Level: {course['level']}
        Duration: {course['duration']}
        Prerequisites: {course['prerequisites']}
        Description: {course['description']}
        """

        formatted_courses.append(details)

    return "\n".join(formatted_courses)


# --------------------------------------------------
# FUNCTION 4: GENERATE AI RESPONSE
# --------------------------------------------------

def generate_response(user_query, chat_history, courses):
    '''
    Generates a response to the student's question using Ollama.

    The function retrieves relevant course information,
    combines it with the conversation history and sends
    everything to the local language model.

    Args:
        user_query (str): Current student question.
        chat_history (list): Previous conversation messages.
        courses (list): Complete course catalogue.

    Returns:
        str: AI-generated chatbot response.
    '''

    # Retrieve courses related to the current question.
    relevant_courses = search_courses(
        user_query,
        courses
    )

    # Convert the retrieved records into readable text.
    course_context = format_course_context(
        relevant_courses
    )

    # Instructions that define the chatbot's behaviour.
    system_prompt = f"""
    You are EduX, an AI Course Advisor for an online
    educational learning platform.

    Your responsibilities are:

    1. Help students discover available courses.
    2. Recommend courses based on their interests and experience.
    3. Compare courses using their actual details.
    4. Suggest suitable learning paths.
    5. Answer questions about course prerequisites and duration.

    IMPORTANT RULES:

    - Use the supplied course information as your source.
    - Do not invent course names, prices, durations or prerequisites.
    - If information is unavailable, clearly say so.
    - Give beginner-friendly explanations.
    - Make recommendations based on the student's background.
    - Do not claim that a student is enrolled in a course.
    - If a question is unrelated to EduX or its courses,
      politely explain your area of assistance.

    AVAILABLE COURSE INFORMATION:

    {course_context}
    """

    # Start with the system instructions.
    messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    # Add the recent conversation for contextual understanding.
    messages.extend(chat_history[-8:])

    # Add the current question.
    messages.append({
        "role": "user",
        "content": user_query
    })

    # Send the request to the local Ollama model.
    response = ollama.chat(
        model=MODEL_NAME,
        messages=messages,
        options={
            "temperature": 0.3
        }
    )

    # Extract and return the generated text.
    return response["message"]["content"].strip()