# Agentic Agent Creator

The **Agentic Agent Creator** is a self-evolving multi-agent system built on the **AutoGen 0.7.x (Core & AgentChat)** framework. It features a "Creator" agent that programmatically generates, instantiates, and registers new specialized AI agents based on a provided Python template.

---

## 🚀 Overview

This system demonstrates a recursive pattern where AI agents architect their own peers:

* **The Creator Agent**: Acts as the "factory". It takes a base template (`agent.py`), prompts a language model to reimagine it into a new business vertical, writes the code to a new file, and dynamically imports/registers the new agent into the running gRPC runtime.
* **The Generated Agents**: Each new agent is a "Creative Entrepreneur" with its own unique personality, sector focus, and behavioral traits.
* **Collaborative Refinement**: Agents have a built-in "bounce" mechanic; when an agent generates a business idea, there is a 50% chance it will randomly select another registered agent to refine and improve the idea.

---

## 🛠 Project Structure

* **`world.py`**: The entry point that hosts the `GrpcWorkerAgentRuntimeHost` and orchestrates the creation of up to 20 unique agents.
* **`creator.py`**: Contains the `Creator` agent logic, handling dynamic code generation, file I/O, and runtime registration.
* **`agent.py`**: The "DNA" template used by the Creator to spawn new agents.
* **`messages.py`**: Defines the shared communication protocol (`Message` dataclass) and helper functions for peer discovery.
* **`pyproject.toml`**: Manages dependencies including `autogen-core`, `autogen-agentchat`, and `autogen-ext`.

---

## ⚙️ Installation

1.  **Clone the repository**:
    ```bash
    git clone <repository-url>
    cd agentic-agent-creator
    ```

2.  **Install dependencies**:
    This project requires Python 3.12+.
    ```bash
    pip install .
    ```

3.  **Environment Setup**:
    Create a `.env` file in the root directory and add your OpenAI API key:
    ```env
    OPENAI_API_KEY=your_api_key_here
    ```

---

## 🏃 Usage

To start the agent creation factory, run:

```bash
python world.py
