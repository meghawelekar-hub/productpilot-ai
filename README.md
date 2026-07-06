# 🚀 ProductPilot AI

An intelligent **multi-agent AI product recommendation assistant** built using **Google Gemini 2.5 Flash** and a **custom MCP-inspired architecture** for reusable AI tools.

ProductPilot AI demonstrates how multiple specialized AI agents can collaborate through reusable tools to provide product recommendations, price lookups, and product comparisons.

> Built as part of the **Google AI Agents Intensive Capstone Project**.

This project showcases how multiple AI agents can collaborate through a reusable MCP-inspired tool architecture to solve real-world product recommendation tasks.

## ✨ Highlights

- 🤖 Multi-Agent AI Architecture
- 🧠 Coordinator Agent for intelligent routing
- 🔍 Product Recommendation Agent
- 💰 Price Lookup Agent
- ⚖️ Product Comparison Agent
- 🔧 Custom MCP-inspired tool architecture
- 🛠️ Reusable Tool Registry
- ♻️ Shared Product Search Skill
- 📱 Product filtering by brand, budget, and category
- 🎯 Intent detection and entity extraction
- ⚡ Powered by Google Gemini 2.5 Flash

## 🛠️ Technologies Used

- Python 3
- Google Gemini 2.5 Flash API
- Google AI Studio
- Custom MCP-inspired architecture for reusable AI tools
- Python Modules & Packages
- dotenv
- Regular Expressions
- Modular Agent Architecture

## 📋 Requirements

- Python 3.10+
- Google AI Studio API Key (Gemini)
- Internet connection for Gemini API

## 📂 Project Structure

```text
ProductPilot-AI/
│
├── agents/
│   ├── coordinator.py
│   ├── search_agent.py
│   ├── comparison_agent.py
│   └── price_agent.py
│
├── product_mcp/
│   ├── server.py
│   └── tools.py
│
├── skills/
│   └── product_search.py
│
├── app.py
├── agent.py
├── requirements.txt
├── .env
└── README.md
```


## 🏗️ System Architecture

```text
                    User
                      │
                      ▼
                 CLI (app.py)
                      │
                      ▼
               Coordinator Agent
                      │
      ┌───────────────┼────────────────┐
      ▼               ▼                ▼
 Search Agent    Price Agent    Comparison Agent
      │               │                │
      └───────────────┼────────────────┘
                      ▼
                 MCP Server
                      │
              MCP Tool Registry
        ┌─────────────┼─────────────┐
        ▼             ▼             ▼
 Product Search   Price Lookup   Comparison
      Tool            Tool           Tool
        │
        ▼
 Reusable Product Search Skill
        │
        ▼
 Local Product Data + Gemini API
```


## 🧠 Multi-Agent Workflow

1. The user submits a request through the CLI.
2. The Coordinator Agent detects the user's intent.
3. The request is routed to one of the specialized agents:
   - Search Agent
   - Price Agent
   - Comparison Agent
4. The selected agent calls the appropriate MCP tool.
5. The MCP Server invokes the registered tool.
6. The tool retrieves product data or uses Gemini for reasoning.
7. The final response is returned to the user.

## 🌟 Why ProductPilot AI?

Unlike a traditional chatbot, ProductPilot AI separates responsibilities across multiple specialized agents. Each agent focuses on a specific task while sharing reusable tools through a custom MCP architecture, making the system modular, maintainable, and easy to extend. The Coordinator Agent acts as the central router, analyzing each user query and delegating it to the most appropriate specialized agent. This separation of responsibilities keeps the system modular and makes it easy to add new agents and tools in the future.


## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/meghawelekar-hub/productpilot-ai.git
```

### Navigate to the project

```bash
cd ProductPilot-AI
```

### Create a virtual environment

```bash
python3 -m venv .venv
```

### Activate the virtual environment

**macOS/Linux**

```bash
source .venv/bin/activate
```

**Windows**

```bash
.venv\Scripts\activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Create a `.env` file

```text
GOOGLE_API_KEY=your_google_ai_studio_api_key
```

## ▶️ Running the Project

Start the CLI application:

```bash
python3 app.py
```

You should see:

```text
ProductPilot AI CLI Agent Starting...

ProductPilot AI is ready. Type 'exit' to quit.
```

## 💬 Example Queries

### Product Recommendation

```text
Recommend Samsung phones under 50000
```

### Product Comparison

```text
Compare Samsung and OnePlus phones under 50000
```

### Price Lookup

```text
What is the price of Samsung Galaxy S23 FE?
```

### General Query

```text
Tell me a joke
```

## 🎯 AI Concepts Demonstrated

This project demonstrates the following Agentic AI concepts:

- Multi-Agent Systems
- Coordinator Agent Pattern
- Intent Detection
- Entity Extraction
- MCP-inspired Tool Architecture
- Tool Registry
- Reusable Skills
- Agent Orchestration
- Prompt Engineering
- Modular AI Architecture
- Google Gemini Integration

## 📸 Project Screenshots

### Product Recommendation

![Product Recommendation](screenshots/recommendation.png)

### Product Comparison

![Comparison](screenshots/comparison.png)

### Price Lookup

![Price Lookup](screenshots/price_lookup.png)

### General Query

![General Query](screenshots/general_query.png)

## 🚀 Future Improvements

- Integrate real-time product APIs for live pricing and availability.
- Add Retrieval-Augmented Generation (RAG) using a vector database.
- Support personalized recommendations with conversation memory.
- Build a web interface using Streamlit or React.
- Expand support to additional product categories.
- Add user authentication and preference profiles.
- Enable voice-based interactions.
- Deploy the application to the cloud for public access.

## 👩‍💻 Author

**Megha Welekar**

This project was developed as part of the Google AI Agents Intensive Capstone Project to demonstrate practical implementation of Multi-Agent AI systems using Google's Gemini models and a custom MCP-inspired architecture for reusable AI tools.

## 📄 License

This project is intended for educational, learning, and portfolio purposes as part of the Google AI Agents Intensive Capstone Project.
