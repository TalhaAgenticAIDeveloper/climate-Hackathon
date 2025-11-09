import os
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from dotenv import load_dotenv
import google.generativeai as genai
from crewai import Crew, LLM
from agents import ClimateLearningAgents
from tasks import ClimateLearningTasks
import litellm
import re


load_dotenv()
# API_KEY = os.getenv("GEMINI_API_KEY")
api_key = os.getenv("GEMINI_API_KEY")

# Initialize Gemini model
model = LLM(model="gemini/gemini-2.0-flash", api_key=api_key)


BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = FastAPI()
app.mount("/static", StaticFiles(directory=os.path.join(BASE_DIR, "static")), name="static")
templates = Jinja2Templates(directory=os.path.join(BASE_DIR, "templates"))

# Initialize CrewAI once
# model = LLM(model="gemini/gemini-1.5-flash", api_key=API_KEY)

# model = LLM(model="<grok‑model‑identifier>", api_key=API_KEY)

agents = ClimateLearningAgents()
guide_agent = agents.guide_agent()
content_agent = agents.content_agent()
example_agent = agents.example_agent()
quiz_agent = agents.quiz_agent()

tasks = ClimateLearningTasks()

# Session store
SESSIONS = {}

class GenerateRequest(BaseModel):
    topic: str
    level: str
    feedback: str = ""

climate_topics = [
    "What is Climate Change?",
    "Causes of Climate Change",
    "The Greenhouse Effect",
    "Global Warming",
    "Carbon Footprint",
    "Impacts on Ecosystems and Biodiversity",
    "Impact on Humans and Society",
    "Climate Change and the Economy",
    "Renewable Energy Sources",
    "Sustainable Living and Green Practices",
    "Climate Policies and Global Efforts",
    "Future Innovations and Green Technology",
]

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "topics": climate_topics})

@app.post("/generate")
async def generate(data: GenerateRequest):
    """Generate lecture/exercises (first time or after feedback)"""
    topic = data.topic
    level = data.level
    feedback = data.feedback or ""

    guide_task = tasks.guide_task(agent=guide_agent, selected_topic=topic, user_level=level, user_feedback=feedback)
    content_task = tasks.content_task(agent=content_agent, topic_content=guide_task)
    example_task = tasks.example_task(agent=example_agent, topic_content=guide_task)

    crew = Crew(agents=[guide_agent, content_agent, example_agent],
                tasks=[guide_task, content_task, example_task])
    crew.kickoff()

    lecture_output = content_task.output.raw
    examples_output = example_task.output.raw
    print("Lecture Output:", lecture_output)

    print("\n---\n")
    print("Examples Output:", examples_output)
    SESSIONS["last"] = {
        "topic": topic,
        "level": level,
        "lecture": lecture_output,
        "examples": examples_output,
        "loop_active": True
    }

    return JSONResponse({"lecture": lecture_output, "examples": examples_output, "loop_active": True})

@app.post("/ask_again")
async def ask_again(feedback: str = Form(...)):
    """Re-run the loop with user feedback"""
    session = SESSIONS.get("last")
    if not session or not session.get("loop_active"):
        return JSONResponse({"error": "No active session"})

    topic = session["topic"]
    level = session["level"]

    guide_task = tasks.guide_task(agent=guide_agent, selected_topic=topic, user_level=level, user_feedback=feedback)
    content_task = tasks.content_task(agent=content_agent, topic_content=guide_task)
    example_task = tasks.example_task(agent=example_agent, topic_content=guide_task)

    crew = Crew(agents=[guide_agent, content_agent, example_agent],
                tasks=[guide_task, content_task, example_task])
    crew.kickoff()  # ❌ Don't assign to examples_output

    lecture_output = content_task.output.raw
    examples_output = example_task.output.raw  # ✅ Correct

    session["lecture"] = lecture_output
    session["examples"] = examples_output

    return JSONResponse({"lecture": lecture_output, "examples": examples_output, "loop_active": True})

@app.post("/end_loop")
async def end_loop():
    session = SESSIONS.get("last")
    if session:
        session["loop_active"] = False

    text1 = session["lecture"] + "\n\n" + session["examples"]
    

    prompt = f"""
    You are the Quiz Generator Agent.
    Generate a multiple-choice quiz based on the explanation text below.

    Explanation Text:
    {text1}

    Rules:
    1. 5-10 questions max.
    2. Each question has 4 options.
    3. One correct answer per question.

    Output array in this format only don't add anything else not even a single word:
    [
      {{
        "question": "Sample question?",
        "answers": [
          {{ "text": "Option 1", "correct": false }},
          {{ "text": "Option 2", "correct": true }},
          {{ "text": "Option 3", "correct": false }},
          {{ "text": "Option 4", "correct": false }}
        ]
      }}
    ]
    """


    def get_litellm_response(prompt):
        response = litellm.completion(
            model="gemini/gemini-2.0-flash-exp",  
            api_key=api_key,
            messages=[{"role": "user", "content": prompt}]
        )
        return response["choices"][0]["message"]["content"]


    result = get_litellm_response(prompt)

    cleaned_text = re.sub(r'```json', '', result)
    cleaned_text_again = re.sub(r'```', '', cleaned_text)
    # response = model.predict(prompt)
    # quiz_output = response.text.strip()

    return JSONResponse({
        "quiz": cleaned_text_again,
        "loop_active": False
    })





