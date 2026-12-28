## User Stories

### Student
- As a student, I want to enter a college-related question so that I can quickly find the information I need.
- As a student, I want to receive answers from approved college FAQs so that I can trust the information.
- As a student, I want to see a helpful message when an answer is unavailable so that I know to contact the college office.

### Office Staff
- As an office staff member, I want students to find answers to common questions themselves so that repeated enquiries are reduced.

## Acceptance Criteria

1. Students can enter and submit questions.
2. The application uses the Gemini API to identify relevant approved FAQs.
3. Answers must come only from the approved FAQ dataset.
4. Unsupported answers must not be invented.
5. If no relevant FAQ is found, a fallback message must appear.
6. Answers should be displayed within 10 seconds.