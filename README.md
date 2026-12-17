# URLSentra

A Machine Learning-Based Phishing URL Detection System

URLSentra is a web-based application that uses machine learning to identify potentially phishing URLs. It allows users to submit URLs, view detection results, and review their URL-check history.

## 1. System Architecture

URLSentra consists of four main components:

- **Frontend:** Next.js application for the user interface.
- **Backend:** Django REST Framework API for processing requests.
- **Authentication and Database:** Supabase for user authentication and data storage.
- **Machine Learning:** Random Forest model for phishing URL detection.

## 2. Technologies Used

### Frontend
- Next.js 16.4.6
- React 19.3.0
- TypeScript
- Tailwind CSS
- Supabase JavaScript Client
- Lucide React

### Backend
- Python
- Django 6.1.4
- Django REST Framework 3.18.3
- django-cors-headers
- Supabase Python Client

### Machine Learning and Data Processing
- Scikit-learn
- Pandas
- NumPy
- Joblib

## 3. Machine Learning Model

The application uses a Random Forest classifier trained on a combined phishing URL dataset.

### Dataset
- Total unique URLs in the cleaned combined dataset: 361,070- Phishing URLs: 151,290
- Legitimate URLs: 209,780
- Data sources: PhiUSIIL and Wangchuk_2026

### Data Splitting

A registered-domain-grouped splitting strategy was used to reduce the risk of URLs from the same registered domain appearing in different datasets.

| Dataset | Records |
|---|---:|
| Training | 288,680 |
| Validation | 36,085 |
| Testing | 36,085 |
| Total | 360,850 |

The split datasets contain 360,850 records. The remaining 220 records from the cleaned combined dataset were not included in these splits.

### Model Evaluation

The selected Random Forest model was evaluated using the held-out test dataset.

| Metric | Result |
|---|---:|
| Accuracy | 80.85% |
| Phishing Precision | 69.53% |
| Phishing Recall | 96.57% |
| Phishing F1-score | 80.85% |
| ROC-AUC | 96.88% |

The Random Forest classification threshold was selected using the validation dataset to maximize the phishing F1-score.

- Selected threshold: 0.31
- Model: `ml_model/random_forest_v7_registered_domain_grouped.joblib`
- Threshold configuration: `data/processed/model_thresholds_v7.json`
- Feature extraction: `ml_model/url_features_v5_compatible.py`

**Label interpretation:**
- Label 0: Phishing
- Label 1: Legitimate

Model predictions are based on learned patterns and should not be treated as a guarantee that a website is safe or malicious.

## 4. Main Application Features

- User registration and login.
- Password recovery.
- URL submission and phishing detection.
- Detection results and prediction confidence.
- URL-check history.
- Safe websites and threats monitoring.
- User profile management.
- User feedback and contact pages.

## 5. API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/auth/register/` | User registration |
| POST | `/api/auth/login/` | User login |
| POST | `/api/auth/forgot-password/` | Password recovery |
| POST | `/api/detector/check/` | Check a submitted URL |

## 6. Project Structure

```text
URLSentra/
├── accounts/
├── config/
├── detector/
│   └── services/
├── frontend/
│   ├── app/
│   ├── components/
│   └── lib/
├── ml_model/
│   ├── random_forest_v7_registered_domain_grouped.joblib
│   └── url_features_v5_compatible.py
├── data/
│   └── processed/
│       └── model_thresholds_v7.json
├── manage.py
├── requirements.txt
└── README.md
```

## 7. Local Installation and Setup

### Prerequisites
- Python
- Node.js and npm
- A Supabase project

### Backend Setup

From the project root, run:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Create a `.env` file in the project root:

```env
DJANGO_SECRET_KEY=your_django_secret_key
DJANGO_DEBUG=True
SUPABASE_URL=your_supabase_project_url
SUPABASE_ANON_KEY=your_supabase_anon_key
SUPABASE_SECRET_KEY=your_supabase_secret_key
```

Run the backend:

```powershell
python manage.py migrate
python manage.py runserver
```

Backend address: `http://127.0.0.1:8000`

### Frontend Setup

Open another terminal:

```powershell
cd frontend
npm install
```

Create a `.env.local` file inside the frontend folder:

```env
NEXT_PUBLIC_SUPABASE_URL=your_supabase_project_url
NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY=your_supabase_publishable_key
NEXT_PUBLIC_API_URL=http://127.0.0.1:8000
```

If your frontend uses `NEXT_PUBLIC_SUPABASE_ANON_KEY` instead, configure the variable required by your frontend code.

Start the frontend:

```powershell
npm run dev
```

Frontend address: `http://localhost:3000`

**Security:** Never commit `.env` or `.env.local` files or expose Supabase secret keys.

## 8. Limitations and Future Improvements

- Improve model generalization across different URL sources.
- Evaluate performance using additional independent datasets.
- Continue improving URL feature extraction and detection accuracy.
- Enhance monitoring and reporting capabilities.

## 9. Author

**Assumpta Nyirambarushimana**

GitHub: https://github.com/Assumptakv/URLSentra
