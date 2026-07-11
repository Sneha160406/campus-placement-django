import pickle
import numpy as np
from django.shortcuts import render, redirect
from django.conf import settings
import os


def load_models():
    model_path  = settings.MODEL_PATH
    model1_path = settings.MODEL1_PATH
    model  = None
    model1 = None
    if os.path.exists(model_path):
        with open(model_path, 'rb') as f:
            model = pickle.load(f)
    if os.path.exists(model1_path):
        with open(model1_path, 'rb') as f:
            model1 = pickle.load(f)
    return model, model1


SKILLS_LIST = [
    "HTML", "CSS", "JavaScript", "TypeScript", "Python", "Java", "C", "C++", "C#",
    "SQL", "MySQL", "PostgreSQL", "MongoDB", "React", "Node.js", "Django", "Flask",
    "Spring Boot", "PHP", "Ruby", "Swift", "Kotlin", "R", "MATLAB",
    "Machine Learning", "Deep Learning", "Data Science", "NLP",
    "Tableau", "Power BI", "Excel", "Git", "Linux",
    "AWS", "Azure", "GCP", "Docker", "Kubernetes",
    "Figma", "Flutter", "Android", "iOS", "Networking", "Cybersecurity",
]


def home(request):
    return render(request, 'predictor/home.html')


def about(request):
    return render(request, 'predictor/about.html')


def predict(request):
    return render(request, 'predictor/index.html', {'skills_list': SKILLS_LIST})


def result(request):
    if request.method == 'POST':
        try:
            cgpa           = float(request.POST.get('cgpa', 0))
            major_projects = int(request.POST.get('major_projects', 0))
            workshops      = int(request.POST.get('workshops', 0))
            mini_projects  = int(request.POST.get('mini_projects', 0))
            communication  = float(request.POST.get('communication', 0))
            internship     = 1 if request.POST.get('internship') == 'Yes' else 0
            hackathon      = 1 if request.POST.get('hackathon') == 'Yes' else 0
            twelfth        = float(request.POST.get('twelfth', 0))
            tenth          = float(request.POST.get('tenth', 0))
            backlogs       = int(request.POST.get('backlogs', 0))

            # Skills: count of selected technologies, clamped to 1-10
            selected_skills = request.POST.getlist('skills')
            skills_rating   = min(max(len(selected_skills), 1), 10)

            # Both models use the SAME 11 features in this exact order:
            # CGPA, Major Projects, Workshops/Certifications, Mini Projects, Skills,
            # Communication Skill Rating, Internship, Hackathon,
            # 12th Percentage, 10th Percentage, backlogs
            features = np.array([[
                cgpa, major_projects, workshops, mini_projects,
                skills_rating, communication, internship, hackathon,
                twelfth, tenth, backlogs
            ]])

            model, model1 = load_models()

            placement_result = "Model not loaded"
            salary_result    = "N/A"
            placement_prob   = 0
            is_placed        = False

            if model is not None:
                prediction = model.predict(features)[0]
                is_placed  = (prediction == 1 or str(prediction).strip().lower() == "placed")
                placement_result = "Placed ✓" if is_placed else "Not Placed ✗"

                try:
                    prob = model.predict_proba(features)[0]
                    placement_prob = round(max(prob) * 100, 1)
                except Exception:
                    placement_prob = 100 if is_placed else 0

                if model1 is not None and is_placed:
                    salary = int(model1.predict(features)[0])
                    salary_result = f"₹{salary:,} per annum"
                elif not is_placed:
                    salary_result = "Not Applicable"

            context = {
                'cgpa': cgpa,
                'major_projects': major_projects,
                'workshops': workshops,
                'mini_projects': mini_projects,
                'skills_rating': skills_rating,
                'selected_skills': ', '.join(selected_skills) if selected_skills else '—',
                'communication': communication,
                'internship': 'Yes' if internship else 'No',
                'hackathon': 'Yes' if hackathon else 'No',
                'twelfth': twelfth,
                'tenth': tenth,
                'backlogs': backlogs,
                'placement_result': placement_result,
                'placement_prob': placement_prob,
                'salary_result': salary_result,
                'is_placed': is_placed,
            }

            return render(request, 'predictor/out.html', context)

        except Exception as e:
            return render(request, 'predictor/index.html', {
                'error': str(e),
                'skills_list': SKILLS_LIST,
            })

    return redirect('predict')
