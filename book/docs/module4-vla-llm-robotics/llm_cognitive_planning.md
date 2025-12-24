# LLM-Based Cognitive Planning

This chapter explores how Large Language Models (LLMs) can be harnessed to translate high-level natural language instructions into a sequence of executable robot actions. This cognitive planning capability is central to creating truly intelligent and adaptable robotic systems within a Vision-Language-Action (VLA) framework.

## 1. LLM API Client and Configuration

To interact with an LLM, we need a client that handles API calls and authentication. This module will use a generic `LLMClient` that can be configured for various LLM providers (e.g., OpenAI, Anthropic).

```python
import openai
import os
import json

class LLMClient:
    def __init__(self, api_key=None, model="gpt-3.5-turbo", base_url=None):
        # ... (client initialization and API key handling) ...

    def generate_completion(self, prompt, max_tokens=150, temperature=0.7):
        # ... (API call to LLM) ...
```
*(Note: Full script content is in `book/docs/module4-vla-llm-robotics/code/llm_planning/llm_client.py`)*

Ensure your LLM API key is set as an environment variable (e.g., `OPENAI_API_KEY`) or passed directly to the client.

## 2. Prompt Engineering for Robotics

The quality of the LLM's generated plan heavily depends on the prompt. Prompt engineering involves carefully crafting instructions and examples to guide the LLM towards producing valid and safe robot action plans. Our `PromptEngineer` class will define the system-level instructions and available actions.

```python
import json

class PromptEngineer:
    def __init__(self):
        self.available_actions = [
            {"name": "NavigateToPose", "parameters": {"x": "float", "y": "float", "yaw": "float"}},
            {"name": "PickObject", "parameters": {"object_id": "string", "x": "float", "y": "float", "z": "float"}},
            # ... (other actions) ...
        ]
        self.action_schema = json.dumps(self.available_actions, indent=2)

    def get_system_prompt(self):
        # ... (system prompt definition with action schema and examples) ...

    def get_user_prompt(self, natural_language_instruction: str):
        # ... (user prompt generation) ...
```
*(Note: Full script content is in `book/docs/module4-vla-llm-robotics/code/llm_planning/prompt_engineer.py`)*

The system prompt describes the LLM's role as a robot task planner and provides the schema for valid ROS 2 actions it can generate.

## 3. Generating Action Plans

The `PlanGenerator` script combines the `LLMClient` and `PromptEngineer` to take a natural language instruction and output a structured ROS 2 action plan.

```python
from llm_client import LLMClient
from prompt_engineer import PromptEngineer
import json
import argparse

class PlanGenerator:
    def __init__(self, api_key=None, model="gpt-3.5-turbo"):
        self.llm_client = LLMClient(api_key=api_key, model=model)
        self.prompt_engineer = PromptEngineer()

    def generate_plan(self, natural_language_instruction: str):
        # ... (LLM interaction and JSON parsing logic) ...
```
*(Note: Full script content is in `book/docs/module4-vla-llm-robotics/code/llm_planning/plan_generator.py`)*

### How to Run:
1.  Ensure you have your LLM API key configured (e.g., `export OPENAI_API_KEY="sk-..."`).
2.  Run the `plan_generator.py` script:
    ```bash
    python book/docs/module4-vla-llm-robotics/code/llm_planning/plan_generator.py "Go to the charging station and pick up the yellow box."
    ```
    The output will be a JSON-formatted action plan from the LLM.

This planning component is crucial for enabling robots to perform complex tasks from abstract human commands, moving beyond simple direct teleoperation.