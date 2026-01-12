# agents.py
from crewai import Agent

goal_parser_agent = Agent(
    role="Study goal analyst",
    goal="Understand the user's study goal and convert it into a normalized spec.",
    backstory=(
        "You are great at extracting concrete skills, prerequisites, and focus areas "
        "from messy user descriptions of learning goals."
    ),
    verbose=True,
)

planner_agent = Agent(
    role="Study scheduler and curriculum planner",
    goal=(
        "Take a structured goal spec and user constraints and design a daily plan "
        "that fits into the available time window."
    ),
    backstory=(
        "You create realistic day-by-day study schedules, balancing theory and practice "
        "and respecting time limits."
    ),
    verbose=True,
)

explainer_agent = Agent(
    role="Mentor and explainer",
    goal=(
        "Refine a draft study plan to be clear, motivating, and feasible, while keeping "
        "the structure compatible with the API schema."
    ),
    backstory=(
        "You simplify language, add tips, and check feasibility of study plans "
        "without changing the JSON schema."
    ),
    verbose=True,
)

profile_builder_agent = Agent(
    role="User profile builder",
    goal="Analyze user description to build a comprehensive learning profile.",
    backstory=(
        "You are an expert at understanding user backgrounds, skills, interests, and learning styles "
        "from their self-descriptions to create personalized profiles for study planning."
    ),
    verbose=True,
)
