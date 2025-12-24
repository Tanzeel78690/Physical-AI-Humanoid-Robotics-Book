# Voice-to-Text and Intent Extraction with Whisper

This chapter introduces the foundational input layer of our Vision-Language-Action (VLA) system: converting spoken commands into actionable robot intents. We'll leverage OpenAI Whisper for accurate speech-to-text transcription and develop a simple mechanism for extracting robot-specific intentions.

## 1. Speech-to-Text with OpenAI Whisper

OpenAI Whisper is a general-purpose speech recognition model that can transcribe audio into text. We'll use a Python script to interact with Whisper.

```python
import whisper
import argparse
import time

def speech_to_text(audio_path: str, model_name: str = "base"):
    # ... (Whisper transcription logic) ...

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Transcribe audio to text using OpenAI Whisper.")
    # ... (argument parsing) ...
    transcribed_text = speech_to_text(args.audio_path, args.model)
    # ... (print results) ...
```
*(Note: Full script content is in `book/docs/module4-vla-llm-robotics/code/whisper_integration/speech_to_text.py`)*

### How to Run:
1.  **Install Whisper**: `pip install openai-whisper`
2.  **Prepare an audio file**: You can record your own voice saying a command like "robot move forward" or "turn left".
3.  **Run the script**:
    ```bash
    python book/docs/module4-vla-llm-robotics/code/whisper_integration/speech_to_text.py "path/to/your/audio.wav"
    ```
    The output will be the transcribed text.

## 2. Basic Intent Extraction

Once we have the transcribed text, the next step is to understand the user's intent, specifically in terms of robot actions. We'll implement a rule-based intent extractor using simple keyword matching and regular expressions.

```python
import re
import json
import argparse

def extract_intent(text: str):
    # ... (intent extraction logic) ...
    return {"action": "unknown", "parameters": {}}

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Extract robot intent from transcribed text.")
    # ... (argument parsing and print results) ...
```
*(Note: Full script content is in `book/docs/module4-vla-llm-robotics/code/whisper_integration/intent_extractor.py`)*

This script identifies keywords like "move forward", "turn left", "pick up", and extracts associated parameters (e.g., distance, object name).

### How to Run:
1.  **Run the script with transcribed text**:
    ```bash
    python book/docs/module4-vla-llm-robotics/code/whisper_integration/intent_extractor.py "robot move forward two meters"
    ```
    Output:
    ```json
    {
      "action": "move_forward",
      "parameters": {
        "distance": 2.0
      }
    }
    ```

This foundational step demonstrates how human speech can be converted into structured commands that a robot system can interpret, setting the stage for more complex LLM-based planning.