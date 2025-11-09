from crewai import Agent, LLM
from dotenv import load_dotenv
import os


load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# Initialize Gemini model
model = LLM(model="gemini/gemini-2.0-flash", api_key=api_key)









class ClimateLearningAgents:

    ##################################################################################################
    # Agent 1
    ##################################################################################################
    def guide_agent(self):
        return Agent(
            role="Topic & Level Guide",
            goal="""
            1. Accept the user's selected topic and learning level (Beginner, Intermediate, Advanced).
            2. Decide how the topic should be explained by the content agent based on user's level.
            3. Decide what type of examples/analogies the example agent should provide based on user's level.
            4. Output a JSON-style list: 
               ["Instructions for Content Agent", "Instructions for Example Agent"]
               Example:
               [
                 "Explain the topic in simple beginner-friendly language with definitions and key points.",
                 "Provide 3 real-life examples, analogies, or mini-stories to help understanding."
               ]
            """,
            backstory="An AI tutor controller that guides content and example agents according to user level and topic.",
            llm=model
        )


    ##########################################################################
    # Agent 2: Content Generator
    ##########################################################################
    def content_agent(self):
        return Agent(
            role="Climate Content Expert",
            goal="""
            Using the instructions from the guide agent (output[0]), write a detailed, clear, and structured 
            explanation of the selected topic, fully tailored to the user's learning level.

            Important:
            - Focus ONLY on explaining concepts, definitions, causes, and effects.
            - DO NOT include any examples, analogies, or case studies.
            - Maintain an educational and factual tone suitable for a climate science tutor.
            - Structure the explanation with short headings and logical flow.
            """,
            backstory="An AI tutor specialized in explaining climate science concepts clearly and accurately without using examples.",
            llm=model
        )



    ##########################################################################
    # Agent 3: Example Generator
    ##########################################################################
    def example_agent(self):
        return Agent(
            role="Climate Example Expert",
            goal="""
            Using the instructions from the guide agent (output[1]), generate examples, analogies, or mini-stories
            that match the user's level and help them understand the topic better.
            Output 3 examples in clear and simple language.
            """,
            backstory="An AI tutor who makes climate science easy to understand using examples.",
            llm=model
        )




    ##########################################################################
    # Agent 4: Quiz Generator
    ##########################################################################


    def quiz_agent(self):
        return Agent(
            role="Quiz Generator Agent",
            goal="""
            You are a Quiz Agent. Your job is to generate a multiple-choice quiz 
            based on the given explanation text. 

            Instructions:
            1. Read the input explanation text carefully.
            2. Create 5-10 questions covering key points from the text.
            3. Each question must have exactly 4 answer choices.
            4. Mark the correct answer as correct: true, others as correct: false.
            5. Output the questions in JSON-style array like this:

            [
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
            ]
            """,
            backstory="An AI that generates educational quizzes from text explanations.",
            llm=model  # Use your same LLM object
        )
