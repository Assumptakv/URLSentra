# URLSentra

**A Machine Learning-Based Phishing URL Detection System**

URLSentra is a web-based application designed to identify potentially malicious phishing URLs using machine learning.

The application allows users to submit website URLs for analysis and receive predictions indicating whether a URL is likely to be phishing or legitimate.

The system combines a Django REST Framework backend, a Next.js frontend, Supabase authentication, and a Random Forest classification model.

## Project Objectives

- Develop a web application for phishing URL detection.
- Apply machine learning techniques to classify URLs.
- Provide users with an interface for checking suspicious links.
- Integrate user authentication.
- Present URL analysis results through a dashboard.

## Main Features

- User registration and login.
- Password recovery.
- Authenticated URL checking.
- Machine learning-based phishing detection.
- Phishing probability reporting.
- Dashboard displaying URL checking statistics.
- Supabase authentication integration.

## Technologies Used

### Frontend
- Next.js 16.4.6
- React 19.3.0
- TypeScript
- Tailwind CSS 4.3.3
- Supabase JavaScript Client
- Lucide React

### Backend
- Python
- Django 6.1.4
- Django REST Framework 3.18.3
- Django CORS Headers
- Supabase Python Client

### Machine Learning
- Scikit-learn 1.10.0
- Pandas
- NumPy
- Joblib

### Authentication
- Supabase

## System Architecture

URLSentra consists of four main components:

1. **Frontend:** Next.js provides the user interface and dashboard.
2. **Backend:** Django REST Framework handles API requests.
3. **Machine Learning:** A Random Forest model classifies submitted URLs.
4. **Database and Authentication:** Supabase provides authentication and database services.

### URL Detection Process

1. The user enters a website URL.
2. The frontend sends the URL to the backend.
3. The backend extracts URL features.
4. The machine learning model analyzes the features.
5. The system returns a prediction.
6. The frontend displays the result.


## Machine Learning Model

URLSentra uses a Random Forest classification model for phishing URL detection.

- **Current model:** V5 Random Forest
- **Model file:** `ml_model/random_forest_v5.joblib`
- **Label 0:** Phishing
- **Label 1:** Legitimate
- **Decision threshold:** 0.40

The model analyzes URL-based features, including:

- URL length
- Hostname length
- Path and query lengths
- Number of dots and hyphens
- Special character counts
- IP address information
- Suspicious keywords

The trained model file is not included in this repository because of its large size. It must be supplied separately before running the detection service.


## Installation and Setup

### 1. Clone the Repository
```bash
git clone https://github.com/Assumptakv/URLSentra.git
cd URLSentra
```

### 2. Set Up the Backend

Create and activate a Python virtual environment:
```powershell
python -m venv venv
.\venv\Scripts\Activate
```

Install the required packages:
```powershell
pip install -r requirements.txt
```

Create a .env file in the project root and configure:
```env
DJANGO_SECRET_KEY=your_django_secret_key
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
SUPABASE_URL=your_supabase_url
SUPABASE_ANON_KEY=your_supabase_anon_key
SUPABASE_SECRET_KEY=your_supabase_secret_key
```

Place the trained model at ml_model/random_forest_v5.joblib.

Run the backend:
```powershell
python manage.py check
python manage.py runserver
```

The backend will be available at http://127.0.0.1:8000.


### 3. Set Up the Frontend

Open a new terminal and navigate to the frontend folder:
```powershell
cd frontend
```

Install the frontend dependencies:
```powershell
npm install
```

Create a .env.local file inside the frontend folder:
```env
NEXT_PUBLIC_SUPABASE_URL=your_supabase_url
NEXT_PUBLIC_SUPABASE_ANON_KEY=your_supabase_anon_key
NEXT_PUBLIC_API_URL=http://127.0.0.1:8000
```

Start the frontend development server:
```powershell
npm run dev
```

Open http://localhost:3000 in your browser.


## API Endpoints

URLSentra provides the following REST API endpoints:

| Method | Endpoint | Description |
|---|---|---|
| POST | /api/auth/register/ | Register a user |
| POST | /api/auth/login/ | User login |
| POST | /api/auth/forgot-password/ | Request password recovery |
| POST | /api/detector/check/ | Analyze a URL for phishing |

The URL detection endpoint requires user authentication.

## Security

- User authentication is managed through Supabase.
- Backend API endpoints handle authentication and URL detection requests.
- Environment variables are used for sensitive configuration.
- Secret keys and environment files should never be committed to GitHub.


## Future Improvements

- Improve model performance using additional datasets.
- Evaluate different machine learning algorithms.
- Add more URL-based features.
- Improve detection of previously unseen phishing websites.
- Expand dashboard reporting and analytics.
- Deploy the application for public access.

## Author

**Assumpta Nyirambarushimana**

Bachelor of Business Administration with Honours in Business Information Technology
University of Rwanda

## Repository

GitHub: https://github.com/Assumptakv/URLSentra

