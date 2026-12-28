# System Design

## 1. Introduction
The College FAQ Helper is a web application that helps students find answers to common college-related questions using an approved FAQ dataset.

## 2. Main Components

### Frontend
- Allows students to enter questions.
- Displays answers and related FAQ sections.
- Shows a fallback message when no relevant answer is found.

### Backend
- Receives questions from students.
- Uses the Gemini API to understand the question and identify the relevant FAQ.
- Retrieves the matching answer from the approved FAQ dataset.
- Returns the original FAQ answer to the frontend.
- Directs students to the college office when no suitable answer is found.

### FAQ Dataset
- Stores college-approved questions and answers.
- Acts as the only source of information for student answers.
- Can be updated with approved college information.

## 3. Working Process
1. Student opens the application.
2. Student enters a question.
3. Backend receives the question.
4. Gemini API helps identify the relevant FAQ.
5. Backend retrieves the matching answer from the approved FAQ dataset.
6. The original FAQ answer is displayed to the student.
7. If no suitable FAQ is found, the application asks the student to contact the college office.

## 4. Safety and Accuracy
- Answers must come only from the approved FAQ dataset.
- Gemini must not create or add unsupported college information.
- The application must not guess answers.
- If no relevant FAQ exists, it must show a fallback message.

## 5. Conclusion
The system combines Flask, the Gemini API and an approved FAQ dataset to help students find reliable college information quickly.