# Design

## Technology

- Python and Flask
- HTML and CSS
- Gemini API
- Markdown FAQ dataset
- No database

## Flow

1. Student enters a college-related question.
2. Flask receives and validates the question.
3. Gemini identifies the relevant FAQ.
4. The application checks the approved FAQ information.
5. If information is available, display the answer with its source.
6. If information is unavailable, display a fallback message.
7. The application aims to respond within 10 seconds.

## Files

| File | One job |
|------|---------|
| app.py | Handles Flask routes |
| service.py | Decides what to reply |
| faq.py | Reads approved FAQ information |
| ai.py | Calls Gemini API |
| limiter.py | Controls AI request limits |
| data/faq.md | Stores approved FAQs |
| templates/index.html | Displays the web page |
| static/style.css | Colours and layout |
| tests/ | Automatic tests |

## Routes

| Route | Method | Gives |
|-------|--------|-------|
| / | GET, POST | The web page |
| /api/ask | POST | JSON: ok, answer, source, mode |
| /health | GET | JSON: status |

## Decisions

- Flask is simple and lightweight.
- No database is required.
- Gemini identifies relevant FAQs.
- Answers must come only from approved FAQ information.
- Unsupported answers must not be invented.
- API keys are stored in environment variables.
- Responses should appear within 10 seconds.

## AI Failure

- Show relevant approved FAQ text if already identified.
- Otherwise display a helpful temporary error message.
- Avoid unnecessary AI calls when limits are reached.

## Fallback Message

"I do not know the answer. Please contact the college office."

## Build Route

Python and Flask.

Approved by: Shanmugapriya M
Date: 30/12/2026