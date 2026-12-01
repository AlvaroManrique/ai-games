# 🏹 AI Games

An interactive console-based elimination survival simulation built in Python and powered locally by **Ollama**. This project serves as a portfolio piece demonstrating local Large Language Model (LLM) integration, system prompt engineering, round-based state management, and runtime logic validation.

## 🚀 Features

* **All-in-One Architecture**: Game logic, contestant configurations, and the question pool are consolidated into a single file (`main.py`) for maximum simplicity and portability.

* **Dynamic Personalities (`System Prompts`)**: Each player possesses a unique personality defined through system instructions that shape both their responses and their voting criteria.

* **Non-Repeating Dilemma Rounds**: Random selection of prompts in each phase using session memory, preventing repeated questions within the same match.

* **Anti-Self-Vote System**: Dual-layer safeguard (at both the prompt level and Python validation level) that prevents agents from voting for themselves or casting invalid votes.

* **Optimized Pacing for Local Execution**: Configured with 4 contestants and concise response limits to ensure fast-paced matches on local hardware.

## 🛠️ Tech Stack & Libraries

* **Python 3.x**

* **Ollama**: Local inference engine for running Large Language Models without relying on external APIs.

* **`llama3`**: Language model used for generating responses and making voting decisions.

* **`ollama` (Python SDK)**: Official client for structured communication with the local Ollama server.

* **`random` (Standard Library)**: Randomness management for dynamic challenge selection per round.

## 📁 Project Structure

```
.
├── main.py             # Main entry point, round logic, and voting system
├── personalities.py    # Initial contestants and personality system prompts
├── requirements.txt    # Project dependencies
├── .gitignore          # Git exclusion rules (virtual environment, cache, etc.)
└── README.md           # Project documentation
```

## ⚙️ Setup and Installation

Follow these steps to run the simulation locally on your machine:

### 1. Clone the repository

```
git clone https://github.com/AlvaroManrique/ai-games.git
cd ai-games

```

### 2. Set up Ollama and pull the model

Make sure **Ollama** is installed and running in the background, then download the `llama3` model:

```
ollama pull llama3

```

### 3. Create and activate a virtual environment (Recommended)

```
python -m venv venv

# Windows:
venv\Scripts\activate

# macOS / Linux:
source venv/bin/activate

```

### 4. Install required dependencies

```
pip install -r requirements.txt

```

### 5. Run the application

```
python main.py

```


## 👤 Author

Developed by **Alvaro**.