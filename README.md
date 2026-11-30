# Multi-Agent Debate Arena

An AI debate application that presents different perspectives on a topic and produces a final evaluation. The project includes two interfaces:

- **Streamlit web app:** a fast, three-agent debate powered by the Groq API
- **Terminal app:** a CrewAI debate with an optimist, skeptic, moderator, and live DuckDuckGo search context

## Features

- Enter any debate topic
- Generate a proponent argument and opposing rebuttal
- Receive a neutral final verdict
- Use Groq-hosted Llama models in the web interface
- Use a local Ollama model in the terminal interface
- Retrieve recent context from DuckDuckGo for the terminal debate
- Run the application on Windows with Python virtual environments

## Project Structure

```text
app.py          # Streamlit web interface using Groq
debate_sim.py   # CrewAI terminal debate using Ollama
README.md       # Project documentation
.venv/          # Optional local Python virtual environment
```

## Requirements

### For the Streamlit Web App

- Python 3.10 or newer
- A Groq API key
- Internet access

### For the Terminal App

- Python 3.10 or newer
- [Ollama](https://ollama.com/) installed and running locally
- Internet access for optional DuckDuckGo searches

Pull the model used by `debate_sim.py` before starting the terminal app:

```powershell
ollama pull gemma2:2b
```

## Installation

From the project directory, create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell prevents script execution, allow scripts for the current session:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Install the required packages:

```powershell
pip install streamlit groq crewai duckduckgo-search pydantic
```

To persist the project dependencies for later setup, create a requirements file:

```powershell
pip freeze > requirements.txt
```

## Groq API Key

### Option 1: Enter it in the sidebar

Start the web app and enter the Groq API key in the **Configuration** sidebar. The key is not stored in the project.

### Option 2: Use an environment variable

Set the key for the current PowerShell session:

```powershell
$env:GROQ_API_KEY="your_groq_api_key"
```

Or set it persistently for your Windows user account:

```powershell
setx GROQ_API_KEY "your_groq_api_key"
```

Open a new terminal after using `setx`.

> Never commit API keys or credentials to the repository.

## Running the Streamlit Web App

```powershell
streamlit run app.py
```

The app opens in your browser. Enter a topic and select **Start Debate**.

The web app creates three sequential roles:

1. **Proponent Debater** writes a supporting opening argument.
2. **Opponent Debater** writes a rebuttal.
3. **Debate Judge** evaluates both arguments and provides a final verdict.

The app uses the `llama-3.3-70b-versatile` model through Groq.

## Running the Terminal App

Make sure Ollama is running, then execute:

```powershell
python debate_sim.py
```

Enter a debate topic when prompted. The terminal app:

- Searches DuckDuckGo for up to three relevant context snippets
- Uses the local `ollama/gemma2:2b` model
- Runs an Optimist, Skeptic, and Objective Moderator in sequence
- Prints the two perspectives, final moderator verdict, and consensus score

## Example Topics

- Is artificial general intelligence a threat to humanity?
- Should universities replace traditional exams with project-based assessment?
- Is remote work more productive than office work?
- Will renewable energy completely replace fossil fuels?
- Are social media platforms primarily beneficial or harmful?

## Troubleshooting

### Streamlit reports a missing Groq API key

Enter the key in the sidebar or set `GROQ_API_KEY` in the environment.

### Ollama is unavailable

Confirm that Ollama is installed and running:

```powershell
ollama list
ollama serve
```

Keep Ollama running in a separate terminal if it is not already active as a service.

### The Gemma model is missing

Download it with:

```powershell
ollama pull gemma2:2b
```

### Live search context fails

The terminal app will continue using the model's local knowledge if DuckDuckGo search is unavailable.

## Security

Keep API keys in environment variables or secret managers. Do not place real credentials in source code, screenshots, or terminal transcripts.
# Multi-Agent-Debate
