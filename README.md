# AI-Powered Trip Planner 🗺️

Welcome to the AI-Powered Trip Planner! This Streamlit application leverages the power of AI agents to help you plan your next adventure by generating personalized travel itineraries based on your preferences.

## ✨ Features

- **Personalized Itineraries:** Get travel plans tailored to your destination, travel dates, and interests.
- **AI-Powered Agents:** Utilizes a crew of AI agents, each with a specific role (planning, location scouting, travel guidance) to create comprehensive trip plans.
- **Interactive UI:** A simple and intuitive web interface built with Streamlit for a seamless user experience.
- **Local LLM Support:** Powered by Ollama and Llama3 for local and private AI processing.

## 🚀 Getting Started

Follow these instructions to get the project up and running on your local machine.

### Prerequisites

- Python 3.8+
- Pip package manager
- [Ollama](https://ollama.com/) installed and running with the `llama3` model pulled (`ollama pull llama3`).

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/ai-trip-planner.git
   cd ai-trip-planner
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
   ```

3. **Install the dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

##  Usage

Once you have everything installed, you can run the application:

```bash
streamlit run my_app_2.py
```

Open your web browser and navigate to the local URL provided by Streamlit (usually `http://localhost:8501`). Fill in the travel details in the web form and let the AI agents plan your trip!

## 🛠️ Technologies Used

- **Framework:** [Streamlit](https://streamlit.io/)
- **AI/LLM:** [CrewAI](https://www.crewai.com/), [LangChain](https://www.langchain.com/), [Ollama](https://ollama.com/), [Llama3](https://llama.meta.com/llama3/)
- **Tools:** [DuckDuckGo Search](https://duckduckgo.com/)

## 👤 Author

**Rohit Chigatapu**