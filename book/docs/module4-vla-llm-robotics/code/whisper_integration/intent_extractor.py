import re
import json
import argparse

def extract_intent(text: str):
    """
    Extracts a simple robot intent and parameters from transcribed text.
    Returns a dictionary with 'action' and 'parameters'.
    """
    text = text.lower() # Normalize to lowercase

    # Define simple rules for intent extraction
    if "move forward" in text or "go forward" in text:
        match = re.search(r"(?:move|go)\s+forward(?:\s+(\d+\.?\d*))?", text)
        distance = float(match.group(1)) if match and match.group(1) else 1.0
        return {"action": "move_forward", "parameters": {"distance": distance}}
    
    elif "move backward" in text or "go backward" in text:
        match = re.search(r"(?:move|go)\s+backward(?:\s+(\d+\.?\d*))?", text)
        distance = float(match.group(1)) if match and match.group(1) else 1.0
        return {"action": "move_backward", "parameters": {"distance": distance}}

    elif "turn left" in text:
        match = re.search(r"turn\s+left(?:\s+by\s+(\d+\.?\d*))?", text)
        angle = float(match.group(1)) if match and match.group(1) else 90.0 # degrees
        return {"action": "turn_left", "parameters": {"angle": angle}}

    elif "turn right" in text:
        match = re.search(r"turn\s+right(?:\s+by\s+(\d+\.?\d*))?", text)
        angle = float(match.group(1)) if match and match.group(1) else 90.0 # degrees
        return {"action": "turn_right", "parameters": {"angle": angle}}
    
    elif "stop" in text:
        return {"action": "stop", "parameters": {}}
    
    elif "pick up" in text or "grab" in text:
        match = re.search(r"(?:pick up|grab)\s+the\s+(\w+)", text)
        obj = match.group(1) if match and match.group(1) else "object"
        return {"action": "pick_object", "parameters": {"object_id": obj}}

    elif "place" in text or "put down" in text:
        match = re.search(r"(?:place|put down)\s+the\s+(\w+)", text)
        obj = match.group(1) if match and match.group(1) else "object"
        return {"action": "place_object", "parameters": {"object_id": obj}}

    return {"action": "unknown", "parameters": {}}

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Extract robot intent from transcribed text.")
    parser.add_argument("text", type=str, help="Transcribed text to extract intent from.")
    args = parser.parse_args()

    intent = extract_intent(args.text)
    print(json.dumps(intent, indent=2))
