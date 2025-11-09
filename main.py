import streamlit as st
from dotenv import load_dotenv
import os
from crewai import Crew, LLM

# Load climate agents & tasks
from agents import ClimateLearningAgents
from tasks import ClimateLearningTasks

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# Initialize LLM
model = LLM(model="gemini/gemini-2.0-flash-exp", api_key=api_key)








# --- Table of Contents ---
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
    "Future Innovations and Green Technology"
]

# --- Streamlit UI ---
st.title("🌍 Climate Change Learning Module using AI Agents")

# Topic selection
selected_topic = st.selectbox("Select a topic to learn:", climate_topics)

# Level selection
user_level = st.radio(
    "Select your learning level:",
    ("Beginner", "Intermediate", "Advanced")
)



# --- Initialize session state variables ---
if "user_feedback" not in st.session_state:
    st.session_state.user_feedback = ""
if "loop_active" not in st.session_state:
    st.session_state.loop_active = True

# --- Initialize Agents only once ---
agents = ClimateLearningAgents()
guide_agent = agents.guide_agent()
content_agent = agents.content_agent()
example_agent = agents.example_agent()


tasks = ClimateLearningTasks()



if st.button("Get Lecture"):
        with st.spinner("Generating lecture..."):
# --- Loop Start ---
            while st.session_state.loop_active:

    

                # --- Build Tasks ---
                guide_task = tasks.guide_task(
                    agent=guide_agent,
                    selected_topic=selected_topic,
                    user_level=user_level,
                    user_feedback=st.session_state.user_feedback
                )
                content_task = tasks.content_task(
                    agent=content_agent,
                    topic_content=guide_task
                )
                example_task = tasks.example_task(
                    agent=example_agent,
                    topic_content=guide_task
                )

                # --- Crew ---
                crew = Crew(
                    agents=[guide_agent, content_agent, example_agent],
                    tasks=[guide_task, content_task, example_task]
                )

                # --- Run CrewAI ---
                results = crew.kickoff()

                # --- Display Results ---
                st.success("✅ Lecture Generated!")
                st.subheader("📖 Topic Content")
                st.write(content_task.output.raw)

                st.subheader("📚 Examples")
                st.write(example_task.output.raw)

                # --- Feedback Input ---
                st.write("\n---\n")
                st.session_state.user_feedback = st.text_input(
                    "😕 Didn't understand something? Type here or leave blank to continue:",
                    value=""
                )

                # --- Loop Control Buttons ---
                col1, col2 = st.columns(2)
                with col1:
                    ask_again = st.button("🔁 Ask Again (Explain More)")
                with col2:
                    go_to_quiz = st.button("➡️ Next: Take Quiz")

                # --- Handle Buttons ---
                if ask_again:
                    st.write("Ok sir")

                elif go_to_quiz:
                    st.session_state.loop_active = False
                    st.success("🎯 Moving to Quiz Section...")
                    break  # exit loop












# user_feedback = ""

# # Generate lecture button
# if st.button("Get Lecture"):
#     with st.spinner("Generating lecture..."):
#         st.session_state.user_feedback = user_feedback
#         # --- Initialize Agents ---
#         agents = ClimateLearningAgents()
#         guide_agent = agents.guide_agent()
#         content_agent = agents.content_agent()
#         example_agent = agents.example_agent()


#         # --- Initialize Tasks ---
#         tasks = ClimateLearningTasks()
#         guide_task = tasks.guide_task(
#             agent=guide_agent,
#             selected_topic=selected_topic,
#             user_level=user_level,
#             user_feedback=st.session_state.user_feedback
#         )
#         content_task = tasks.content_task(
#             agent=content_agent,
#             topic_content=guide_task
#         )
#         example_task = tasks.example_task(
#             agent=example_agent,
#             topic_content=guide_task
#         )



#         # --- Crew ---
#         crew = Crew(
#             agents=[
#                 guide_agent,
#                 content_agent,
#                 example_agent,
#             ],
#             tasks=[
#                 guide_task,
#                 content_task,
#                 example_task,
#             ]
#         )

#         # --- Run CrewAI ---
#         results = crew.kickoff()

#         # --- Show results ---
#         st.success("✅ Lecture Generated!")
#         st.subheader("📖 Topic Content")
#         explaination = content_task.output.raw # output from the content task
#         st.write(content_task.output.raw) # output from the guide task

#         st.subheader("📚 Examples")
#         examples = results.raw
#         st.write(results.raw)  # raw output from all tasks

#         st.write("\n\n---\n\n")
#         user_feedback = st.text_input("😕 Didn't understand something? Type your question or confusion:")

        
