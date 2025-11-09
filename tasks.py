from crewai import Task
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")


class ClimateLearningTasks:


    ##########################################################################
    # Task 1: Guide Agent Task
    ##########################################################################
    def guide_task(self, agent, selected_topic, user_level, user_feedback=""):
        return Task(
            description=f"""
            You are the **Guide Agent** for an AI climate tutor.

            Topic: "{selected_topic}"
            User Level: "{user_level}"
            Previous Feedback: "{user_feedback}"

            ---
            Your job is to decide how two other agents should act:
            1. **Content Agent** – explains the topic.
            2. **Example Agent** – provides relevant examples.

            ---
            🧠 Behavior Rules:
            - If **user_feedback is empty**:
                - The user is learning the topic for the first time.
                - Guide the content agent based on the *user_level*:
                    * Beginner → Explain in simple words, define key terms, and build basic understanding.
                    * Intermediate → Explain with moderate technical detail and logical flow.
                    * Advanced → Give in-depth explanation with scientific or analytical reasoning.
                - Guide the example agent accordingly:
                    * Beginner → Use easy-to-relate, daily-life examples.
                    * Intermediate → Use semi-technical or real-world case examples.
                    * Advanced → Use professional, data-driven, or complex real-world examples.

            - If **user_feedback is NOT empty**:
                - Identify which subtopic or concept user is confused about from feedback.
                - Instruct the content agent to **only re-explain** that subtopic clearly and briefly.
                - Instruct the example agent to **give examples directly related** to that subtopic only.

            ---
            Output Format:
            Return a Python list (as a string) of two elements:
            [
            "Instructions for Content Agent",
            "Instructions for Example Agent"
            ]
            Example:
            [
            "Explain in beginner-friendly language with short definitions and bullet points.",
            "Give 3 simple, daily-life examples to clarify key ideas."
            ]
            """,
            agent=agent,
            expected_output="['instructions for content agent', 'instructions for example agent']"
        )


    ##########################################################################
    # Task 2: Content Agent Task
    ##########################################################################
    def content_task(self, agent, topic_content):
        return Task(
            description=f"""
            You are the Content Agent. 
            Follow these instructions carefully: {topic_content}

            Your task:
            - Generate a clear, structured, and detailed explanation of the topic.
            - Focus only on definitions, concepts, causes, effects, and key points.
            - Do NOT include any examples, analogies, case studies, or comparisons.
            - Maintain a factual, educational, and easy-to-understand tone.
            - Organize the response with headings or bullet points for clarity.

            Output:
            Plain text explanation only (no examples).
            """,
            agent=agent,
            expected_output="Well-structured, example-free explanatory text about the topic"
        )


    ##########################################################################
    # Task 3: Example Agent Task
    ##########################################################################
    def example_task(self, agent, topic_content):
        return Task(
            description=f"""
            You are the Example Agent. Instructions: {topic_content}
            Generate 3 examples, analogies, or mini-stories that help the user understand the topic.
            Make examples easy to understand, engaging, and suitable for the user level.
            Output in plain text format.
            """,
            agent=agent,
            expected_output="3 examples text"
        )
    
    ##########################################################################
    # Task 4: Quiz Agent Task
    ##########################################################################
    def quiz_task(self, agent, explanation_text):
        return Task(
            description=f"""
            You are the Quiz Generator Agent. 
            Generate a multiple-choice quiz based on the explanation text below.
            
            Explanation Text:
            {explanation_text}

            Follow these rules:
            1. 5-10 questions maximum.
            2. Each question has 4 options.
            3. One correct answer per question.
            """,
            agent=agent,
            expected_output="""[
                {
                    question: "Sample question?",
                    answers: [
                        { text: "Option 1", correct: false },
                        { text: "Option 2", correct: true },
                        { text: "Option 3", correct: false },
                        { text: "Option 4", correct: false },
                    ]
                },
                ...
            ]"""
        )
