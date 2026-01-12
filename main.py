# main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
import os
from datetime import date
from dotenv import load_dotenv
from litellm import completion
import json

# ------------------ ENV ------------------
load_dotenv()

# DEBUG: confirm API key
print("GROQ KEY PRESENT:", bool(os.getenv("GROQ_API_KEY")))

app = FastAPI()

# ------------------ CORS ------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ------------------ MODELS ------------------
class DayPlan(BaseModel):
    day: int
    topics: List[str]
    tasks: List[str]
    estimated_hours: float
    notes: str | None = None

class PlanRequest(BaseModel):
    goal: str
    days: int = 10
    hours_per_day: float = 3.0

class PlanResponse(BaseModel):
    overview: str
    plan: List[DayPlan]

class ProfileRequest(BaseModel):
    description: str

class ProfileResponse(BaseModel):
    background_level: str
    skills: List[str]
    interests: List[str]
    learning_style: str
    recommendations: str

# ------------------ HELPERS ------------------
def safe_json_loads(text: str):
    if not text or not text.strip():
        raise ValueError("Empty response from LLM")

    text = text.strip()

    # Remove markdown fences if present
    if text.startswith("```"):
        text = text.replace("```", "")
        text = text.replace("json", "", 1).strip()

    return json.loads(text)

def call_llm(prompt: str):
    """
    HARDENED Groq call:
    - system role
    - max_tokens
    - temperature
    - strict empty checks
    """

    response = completion(
        model="groq/llama-3.1-8b-instant",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a strict JSON generator. "
                    "Return ONLY valid JSON. "
                    "Do not add explanations, markdown, or text."
                ),
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
        max_tokens=1200,
        temperature=0.2,
        api_key=os.getenv("GROQ_API_KEY"),
    )

    if not response or not response.choices:
        raise ValueError("No response from LLM")

    content = response.choices[0].message.content

    if not content or not content.strip():
        raise ValueError("Empty content returned from LLM")

    print("\n🔹 RAW LLM RESPONSE 🔹\n", content)
    return content

def simple_calendar_scheduler(start_date, days, hours_per_day, modules):
    if not modules:
        modules = ["General Study"]
    schedule = []
    for i in range(days):
        schedule.append(
            {
                "day": i + 1,
                "module": modules[i % len(modules)],
                "hours": hours_per_day,
                "date": start_date,
            }
        )
    return schedule

# ------------------ ROUTES ------------------
@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "provider": "groq",
        "model": "llama-3.1-8b-instant",
    }

@app.post("/plan", response_model=PlanResponse)
def create_plan(request: PlanRequest):
    try:
        # -------- Step 1: Goal Parser --------
        goal_prompt = f"""
Return a JSON object with:
- skills_to_learn (array)
- prerequisites (array)
- difficulty ("beginner" | "intermediate" | "advanced")
- focus_areas (array)
- estimated_complexity (1-10)

Study Goal:
{request.goal}
"""

        goal_text = call_llm(goal_prompt)
        goal_spec = safe_json_loads(goal_text)

        # -------- Step 2: Schedule --------
        start_date = date.today().isoformat()
        modules = goal_spec.get("focus_areas", ["General Study"])

        schedule = simple_calendar_scheduler(
            start_date=start_date,
            days=request.days,
            hours_per_day=request.hours_per_day,
            modules=modules,
        )

        # -------- Step 3: Planner --------
        planner_prompt = f"""
Return a JSON object with:
- overview (string)
- plan (array of day objects with day, topics, tasks, estimated_hours, notes)

Goal Analysis:
{json.dumps(goal_spec)}

Schedule:
{json.dumps(schedule)}
"""

        planner_text = call_llm(planner_prompt)
        draft_plan = safe_json_loads(planner_text)

        # -------- Step 4: Refiner --------
        refiner_prompt = f"""
Improve the following plan.
Keep the SAME JSON structure.
Make it motivating and practical.

Plan:
{json.dumps(draft_plan)}
"""

        refiner_text = call_llm(refiner_prompt)
        final_plan = safe_json_loads(refiner_text)

        return PlanResponse(**final_plan)

    except Exception as e:
        print("❌ PIPELINE ERROR:", str(e))
        return PlanResponse(
            overview=f"Basic study plan for: {request.goal}",
            plan=[
                {
                    "day": i,
                    "topics": [f"Day {i} Topics"],
                    "tasks": [f"Study for {request.hours_per_day} hours"],
                    "estimated_hours": request.hours_per_day,
                    "notes": f"AI pipeline error: {str(e)}. Basic plan generated.",
                }
                for i in range(1, request.days + 1)
            ],
        )

@app.post("/profile", response_model=ProfileResponse)
def build_profile(request: ProfileRequest):
    try:
        prompt = f"""
Return a JSON object with:
- background_level
- skills
- interests
- learning_style
- recommendations

User Description:
{request.description}
"""

        profile_text = call_llm(prompt)
        profile_data = safe_json_loads(profile_text)

        return ProfileResponse(**profile_data)

    except Exception as e:
        print("❌ PROFILE ERROR:", str(e))
        return ProfileResponse(
            background_level="beginner",
            skills=["basic computer skills"],
            interests=["general learning"],
            learning_style="mixed",
            recommendations="Start with foundational concepts and build gradually.",
        )
