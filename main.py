# main.py

from tools import GroqTool, GeminiTool, gemini_llm
from crewai import Agent, Task, Crew
import streamlit as st
import pandas as pd
import re
from io import StringIO

groq_tool = GroqTool()
gemini_tool = GeminiTool()

# Define the agent
playlist_agent = Agent(
    role="Playlist Curator",
    goal="Generate a sequence of songs based on mood, genre, and event context",
    backstory="Expert DJ with deep knowledge of music trends and sequencing",
    tools=[groq_tool, gemini_tool],
    llm="gemini/gemini-2.5-flash",
    verbose=True
)

# Define the task
def create_playlist_task(user_query):
    return Task(
        description=f"Create a playlist based on: {user_query}. Include song title, artist, and mood tags.",
        expected_output="A list of songs with sequencing logic and metadata in CSV format",
        agent=playlist_agent
    )

# Run the crew
def run_crew(user_query):
    task = create_playlist_task(user_query)
    crew = Crew(tasks=[task], agents=[playlist_agent])
    return crew.kickoff(inputs={"user_query":user_query})

# Streamlit UI
st.title("🎧 AI DJ Assistant")
user_query = st.text_input("Describe your vibe (e.g., 'chill beach party', 'high-energy workout')")

if st.button("Generate Playlist"):
    with st.spinner("Mixing your tracks..."):
        playlist_raw = run_crew(user_query)
        raw_output = str(playlist_raw)

        # Use regex to robustly find and extract the content within the ```csv ... ``` block
        csv_match = re.search(r"```(?:csv)?\n(.*?)\n```", raw_output, re.DOTALL)

        if csv_match:
            csv_content = csv_match.group(1)
            # Use pandas to read the CSV data directly from the extracted string
            playlist_df = pd.read_csv(StringIO(csv_content))

            st.success("Playlist ready!")
            st.dataframe(playlist_df)

            st.download_button(
                label="Download Playlist as CSV",
                data=playlist_df.to_csv(index=False).encode("utf-8"),
                file_name="ai_dj_playlist.csv",
                mime="text/csv",
            )
        else:
            st.error("Failed to parse the playlist from the agent's response. Please try again.")
            st.text_area("Raw Agent Output:", raw_output, height=300)
