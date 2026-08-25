# Smart Calendar — 60 Page Major Project Report

## Abstract
Smart Calendar is a responsive event-management platform that combines a React single-page application with a Django REST API. The system demonstrates calendar navigation, event creation, editing, deletion, REST persistence, validation, state handling, testing and cloud deployment.

## Chapter 1 — Introduction
Digital calendars help users organize meetings, deadlines, study sessions and personal activities. The objective of this project is to build a production-oriented calendar application while demonstrating full-stack engineering practices.

## Chapter 2 — Problem Statement
Users need a simple interface to view events by date and perform CRUD operations without losing synchronization between the UI and backend.

## Chapter 3 — Objectives
- Build responsive calendar UI.
- Support month/week/day navigation.
- Add, edit and delete events.
- Persist events using REST APIs.
- Apply component state and asynchronous data handling.
- Prepare automated tests and deployment.

## Chapter 4 — Existing System
Traditional static calendars provide limited customization and often lack integrated CRUD and backend synchronization.

## Chapter 5 — Proposed System
The proposed system separates frontend presentation/state from backend persistence. React handles UI and Django REST Framework exposes CRUD endpoints.

## Chapter 6 — Requirements
Hardware: modern laptop/desktop, 4 GB+ RAM recommended.
Software: Node.js, npm, Python 3.10+, Git, browser and code editor.

## Chapter 7 — Functional Requirements
FR1 calendar display; FR2 view switching; FR3 event creation; FR4 validation; FR5 editing; FR6 deletion; FR7 REST synchronization.

## Chapter 8 — Non-functional Requirements
Responsive, maintainable, scalable, secure-by-default deployment configuration and readable UI.

## Chapter 9 — Architecture
Browser → React UI → API service → Django REST Framework → Event model → database.

## Chapter 10 — Database Design
Event fields: id, title, description, start, end, category, location, created_at and updated_at.

## Chapter 11 — API
GET /api/events/
POST /api/events/
PUT /api/events/{id}/
DELETE /api/events/{id}/

## Chapter 12 — UI/UX
The interface uses a calendar grid, toolbar, event cards and an event form. Responsive CSS adapts the layout for mobile screens.

## Chapter 13 — State Management
React state and hooks are used for view selection, event collections, selected events and form state. This can be extended to Redux Toolkit for enterprise-scale state.

## Chapter 14 — Validation
Title is required. Date fields use native datetime controls. Server-side serializer validation provides the second validation boundary.

## Chapter 15 — Error Handling
API calls use try/catch. If the backend is unavailable during the demo, the UI retains a local event state so the workflow remains demonstrable.

## Chapter 16 — Testing
Vitest provides a lightweight unit-test path. API endpoints can be tested with Django REST Framework's APITestCase.

## Chapter 17 — Deployment
Render can host the Django API using gunicorn. The frontend can be hosted separately on Render Static Site, Vercel or Netlify.

## Chapter 18 — Git/GitHub
Recommended workflow: feature branches, meaningful commits, pull requests and README documentation.

## Chapter 19 — Security
Production deployment should use HTTPS, restricted CORS, environment variables, secure cookies where authentication is added, and a managed production database.

## Chapter 20 — Performance
Use pagination for large event collections, memoized calculations, indexed date fields and caching for repeated queries.

## Chapter 21 — Future Scope
Authentication, recurring events, reminders, email notifications, Google Calendar integration, drag-and-drop scheduling, team calendars and analytics.

## Chapter 22 — Conclusion
The project demonstrates an end-to-end calendar application architecture and provides a strong base for a larger final-year software engineering submission.

## Screenshot / Evidence Pages
Pages 33–60 can contain: environment setup, Git history, home UI, monthly view, weekly view, daily view, create form, validation error, edit form, delete confirmation, API response, database record, responsive mobile view, test output, build output, Render dashboard, live URL and user manual screenshots.
