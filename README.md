# AI DJ Assistant 🎧

A simple Streamlit application that acts as your personal AI DJ. Describe the mood, event, or vibe you're going for, and an AI agent will generate a curated playlist of songs for you.

## Features

*   **Dynamic Playlist Generation**: Get unique song lists based on natural language descriptions (e.g., "high-energy workout," "chill beach party").
*   **Agent-Based AI**: Powered by `crewai` to orchestrate an AI agent that curates the playlist.
*   **Multi-LLM Integration**: Leverages the speed of Groq and the contextual power of Gemini.
*   **Interactive UI**: Built with Streamlit for a simple and clean user experience.
*   **Exportable Playlists**: Download your generated playlist as a CSV file.

## Project Setup

Follow these steps to get the project running on your local machine.

### Prerequisites

*   Python 3.8+
*   [uv](https://github.com/astral-sh/uv): An extremely fast Python package installer and resolver. If you don't have it, you can install it with:
    ```bash
    # macOS / Linux
    curl -LsSf https://astral.sh/uv/install.sh | sh

    # Windows
    powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
    ```

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd ai_dj_assistant
```

### 2. Create a Virtual Environment

It's highly recommended to use a virtual environment to manage project dependencies.

**Windows:**
```bash
python -m venv .venv
.venv\Scripts\activate
```
```bash
uv venv 
.venv\Scripts\activate
```



**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

Create a `requirements.txt` file in the root of your project with the following content:

```txt
streamlit
crewai
crewai-tools
pandas
python-dotenv
groq
google-generativeai
```

Then, install the packages using pip:

```bash
pip install -r requirements.txt
```
OR

```bash
uv add -r requirements.txt
```

### 4. Set Up Environment Variables

The project requires API keys for the Groq and Gemini services.

1.  Create a file named `.env` in the root directory of the project.
2.  Add your API keys to this file. You can get them from the Groq Console and Google AI Studio.

    ```env
    GROQ_API_KEY="your_groq_api_key_here"
    GEMINI_API_KEY="your_gemini_api_key_here"
    ```

## How to Run the Project

Once the setup is complete, you can run the Streamlit application with a single command from your terminal:

```bash
streamlit run main.py
```

This will start the local web server and open a new tab in your browser with the AI DJ Assistant application running. Enjoy your custom playlists!