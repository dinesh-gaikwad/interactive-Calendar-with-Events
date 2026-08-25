# Smart Calendar — Major Project

A 60-page-ready major project specification and implementation starter built with **React + Django REST Framework**, designed for Render deployment.

## Features
- Monthly, weekly and daily calendar views
- Event CRUD
- Reactive-style form validation in React
- Search/filter
- REST API with Django
- SQLite development database
- Event state management with React Context + hooks
- Responsive Material-inspired UI
- Testing setup
- Render deployment configuration
- Git/GitHub-ready repository structure

## Run locally

### Backend
```bash
cd backend
python -m venv venv
# Windows: venv\Scripts\activate
# Linux/macOS: source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

Frontend: http://localhost:5173  
Backend: http://127.0.0.1:8000/api/events/

## Deployment
The project includes `render.yaml`. Push the repository to GitHub and connect it to Render.

## Suggested Git commands
```bash
git init
git add .
git commit -m "Initial major calendar project"
git branch -M main
git remote add origin YOUR_GITHUB_REPOSITORY_URL
git push -u origin main
```

## 60-page report structure
1. Introduction
2. Problem Statement
3. Objectives
4. Existing System
5. Proposed System
6. Feasibility Study
7. Requirements
8. Functional Requirements
9. Non-functional Requirements
10. Technology Stack
11. System Architecture
12. Database Design
13. API Design
14. UI/UX Design
15. Authentication Extension
16. Calendar Module
17. Event CRUD
18. State Management
19. Validation
20. Error Handling
21. Responsive Design
22. Testing Strategy
23. Unit Testing
24. API Testing
25. Integration Testing
26. E2E Testing
27. Security
28. Performance
29. Deployment
30. Render Configuration
31. Git/GitHub Workflow
32. Screenshots
33. Test Cases
34. Results
35. Limitations
36. Future Scope
37. Conclusion
38. References
39–60. Detailed module screenshots, API examples, test evidence, deployment evidence and user manual.
