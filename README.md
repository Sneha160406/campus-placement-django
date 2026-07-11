# PlacePro — Campus Placement Prediction (Django)

A professional Django web app for predicting campus placement and salary using pre-trained ML models.

---

## 📁 Project Structure

```
campus_placement/
├── campus_placement/        # Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── predictor/               # Main app
│   ├── templates/predictor/ # HTML templates
│   │   ├── base.html
│   │   ├── home.html
│   │   ├── index.html       # Prediction form
│   │   ├── out.html         # Results page
│   │   └── about.html
│   ├── views.py
│   ├── urls.py
│   └── apps.py
├── model.pkl                # ← Place your Flask model here
├── model1.pkl               # ← Place your Flask model1 here
├── manage.py
└── requirements.txt
```

---

## 🚀 Setup Instructions

### 1. Copy your models
Place your existing `model.pkl` and `model1.pkl` files (from your Flask project) in the root of this Django project folder (same level as `manage.py`).

### 2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate        # Linux/Mac
venv\Scripts\activate           # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run migrations
```bash
python manage.py migrate
```

### 5. Run the development server
```bash
python manage.py runserver
```

### 6. Open in browser
```
http://127.0.0.1:8000/
```

---

## 🔗 URL Routes

| URL | Page |
|-----|------|
| `/` | Home page |
| `/predict/` | Prediction form |
| `/result/` | Results (POST only) |
| `/about/` | About the tool |

---

## 🧠 Model Input Features (order matters)

The models expect inputs in this exact order:
1. CGPA
2. Major Projects
3. Workshops / Certifications
4. Mini Projects
5. Skills Rating (1–10)
6. Communication Rating (1.0–5.0)
7. Internship (1 = Yes, 0 = No)
8. Hackathon (1 = Yes, 0 = No)
9. 12th Percentage
10. 10th Percentage
11. Backlogs

---

## ⚙️ Production Deployment

For production, update `settings.py`:
```python
DEBUG = False
SECRET_KEY = 'your-real-secret-key'
ALLOWED_HOSTS = ['yourdomain.com']
```

Then collect static files:
```bash
python manage.py collectstatic
```
