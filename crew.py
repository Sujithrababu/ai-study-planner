# crew.py
import json
from datetime import date
from crewai import Crew, Task, Process
from agents import goal_parser_agent, planner_agent, explainer_agent
from tools import simple_calendar_scheduler

def build_study_planner_crew():
    # Task 1: Goal parsing
    goal_parsing_task = Task(
        description=(
            "Parse the user's learning request and produce a normalized JSON spec "
            "with fields: skills_to_learn (list of strings), prerequisites (list), "
            "difficulty (one of 'beginner','intermediate','advanced'), "
            "focus_areas (list of strings). "
            "User raw goal text: {{goal}}. "
            "User background level (if known): {{background_level}}. "
            "Return ONLY JSON with those keys, no extra text."
        ),
        agent=goal_parser_agent,
        expected_output="Strict JSON string with the four fields defined above.",
    )

    # Task 2: Planning (uses the scheduling helper inside the prompt)
    planning_task = Task(
        description=(
            "You are given:\n"
            "1) A normalized goal spec JSON from the previous task.\n"
            "2) User constraints: days={{days}}, hours_per_day={{hours_per_day}}.\n\n"
            "First, read and understand the goal spec. Then imagine using a simple calendar "
            "scheduling helper that, starting from today, distributes modules across days.\n\n"
            "Create a first draft study plan in the following JSON schema:\n"
            "{\n"
            '  "overview": "1-sentence summary",\n'
            '  "plan": [\n'
            "    {\n"
            '      "day": 1,\n'
            '      "date": "YYYY-MM-DD",\n'
            '      "topics": ["topic1", "topic2"],\n'
            '      "tasks": ["task1", "task2"],\n'
            '      "estimated_hours": {{hours_per_day}},\n'
            '      "notes": "tips or warnings"\n'
            "    }\n"
            "  ]\n"
            "}\n\n"
            "Rules:\n"
            "- Exactly {{days}} entries in plan.\n"
            "- Each day has estimated_hours <= {{hours_per_day}}.\n"
            "- Ensure at least 2 project-focused days if the goal allows it.\n"
            "- Balance theory and practice over the schedule.\n"
            "- Use ISO dates starting from today."
        ),
        agent=planner_agent,
        expected_output="JSON string matching the schema above.",
    )

    # Task 3: Refinement
    refinement_task = Task(
        description=(
            "You receive an initial study plan JSON. Your job:\n"
            "- Check feasibility given days and hours_per_day.\n"
            "- Simplify language and make it motivating.\n"
            "- Keep the SAME JSON schema as input (overview + plan list with day, date, topics, tasks, estimated_hours, notes).\n"
            "- If something seems unrealistic, adjust tasks or notes but keep total hours per day <= hours_per_day.\n"
            "Return ONLY valid JSON, no commentary."
        ),
        agent=explainer_agent,
        expected_output="Final refined JSON study plan string compatible with the API schema.",
    )

    crew = Crew(
        agents=[goal_parser_agent, planner_agent, explainer_agent],
        tasks=[goal_parsing_task, planning_task, refinement_task],
        process=Process.sequential,
        verbose=True,
    )

    return crew

def run_study_planner_pipeline(goal: str, days: int, hours_per_day: float):
    crew = build_study_planner_crew()

    # today as string for date generation in prompt (optional)
    today_str = date.today().isoformat()

    # kickoff with inputs that will be interpolated in task descriptions
    result = crew.kickoff(
        inputs={
            "goal": goal,
            "background_level": "beginner",
            "days": days,
            "hours_per_day": hours_per_day,
            "start_date": today_str,
        }
    )

    # result will usually be the final task's output (string); ensure it's JSON
    if isinstance(result, str):
        return json.loads(result)
    return result
