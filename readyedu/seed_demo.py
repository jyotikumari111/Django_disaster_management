import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "readyedu.settings")

from django import setup

setup()

from learning.models import Module
from quizzes.models import Question, Quiz


modules_data = [
    {
        "title": "Emergency Basics 101",
        "summary": "Foundational steps to prepare campus teams for common emergencies.",
        "content": """1. Conduct campus-wide risk assessments.\n2. Establish communication trees for staff and students.\n3. Stock essential emergency supplies and update quarterly.""",
        "difficulty": "beginner",
        "estimated_minutes": 12,
        "featured": True,
    },
    {
        "title": "Campus Evacuation Playbook",
        "summary": "Guidelines to coordinate safe evacuation across academic buildings.",
        "content": """1. Map all evacuation routes and update signage annually.\n2. Assign floor wardens and conduct quarterly drills.\n3. Maintain accessibility plans for students with disabilities.""",
        "difficulty": "intermediate",
        "estimated_minutes": 15,
        "featured": True,
    },
    {
        "title": "Severe Weather Coordination",
        "summary": "Coordinate responses for storms, flooding, and extreme heat.",
        "content": """1. Partner with local meteorological services for alerts.\n2. Set up shelter-in-place protocols with supply caches.\n3. Train communications teams on multi-channel messaging.""",
        "difficulty": "beginner",
        "estimated_minutes": 10,
        "featured": False,
    },
]

for module_data in modules_data:
    Module.objects.get_or_create(title=module_data["title"], defaults=module_data)

quizzes_data = [
    {
        "title": "Emergency Basics Check",
        "module_title": "Emergency Basics 101",
        "description": "Quick check on essential emergency fundamentals.",
        "passing_score": 70,
        "questions": [
            {
                "prompt": "What is the first step when building a campus emergency plan?",
                "option_a": "Conduct a risk assessment to identify hazards.",
                "option_b": "Purchase emergency supplies immediately.",
                "option_c": "Send alerts to all students immediately.",
                "option_d": "Schedule a press conference.",
                "correct_option": "A",
            },
            {
                "prompt": "How often should emergency supply kits be reviewed?",
                "option_a": "Every five years",
                "option_b": "Quarterly",
                "option_c": "Only after an incident",
                "option_d": "Every other year",
                "correct_option": "B",
            },
        ],
    },
    {
        "title": "Evacuation Scenarios",
        "module_title": "Campus Evacuation Playbook",
        "description": "Test readiness for coordinated evacuations.",
        "passing_score": 75,
        "questions": [
            {
                "prompt": "Who should be appointed to coordinate building evacuations?",
                "option_a": "Campus president",
                "option_b": "Local fire department chief",
                "option_c": "Trained floor wardens",
                "option_d": "Student council",
                "correct_option": "C",
            },
            {
                "prompt": "What is critical to support students with disabilities during evacuations?",
                "option_a": "Dedicated social media updates",
                "option_b": "Accessibility plans with assigned helpers",
                "option_c": "Extra campus security officers",
                "option_d": "Closing all elevators",
                "correct_option": "B",
            },
        ],
    },
]

for quiz_data in quizzes_data:
    module = Module.objects.get(title=quiz_data["module_title"])
    quiz_defaults = {
        "module": module,
        "description": quiz_data["description"],
        "passing_score": quiz_data["passing_score"],
    }
    quiz, _ = Quiz.objects.get_or_create(title=quiz_data["title"], defaults=quiz_defaults)
    for question_data in quiz_data["questions"]:
        Question.objects.get_or_create(quiz=quiz, prompt=question_data["prompt"], defaults=question_data)

print("Demo modules and quizzes are ready!")
