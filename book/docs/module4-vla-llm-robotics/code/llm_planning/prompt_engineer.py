import json

class PromptEngineer:
    def __init__(self):
        # Define the available robot actions and their parameters for the LLM
        # This list should ideally be dynamically generated from ROS 2 action definitions
        self.available_actions = [
            {"name": "NavigateToPose", "parameters": {"x": "float", "y": "float", "yaw": "float"}},
            {"name": "PickObject", "parameters": {"object_id": "string", "x": "float", "y": "float", "z": "float"}},
            {"name": "PlaceObject", "parameters": {"object_id": "string", "x": "float", "y": "float", "z": "float"}},
            {"name": "DetectObject", "parameters": {"object_type": "string"}}
        ]
        
        self.action_schema = json.dumps(self.available_actions, indent=2)

    def get_system_prompt(self):
        """
        Generates the system prompt to instruct the LLM on its role.
        """
        return f"""
        You are a highly intelligent robot task planner. Your goal is to translate natural language commands from a user into a sequence of executable ROS 2 actions for a robot.
        The robot operates in a simulated environment and can perform the following actions:

        {self.action_schema}

        You must output your plan as a JSON list of actions. Each action in the list must be a JSON object with an "action" key (matching one of the names above) and a "parameters" key (a dictionary matching the action's schema).
        Ensure all required parameters are provided. If a parameter is optional, you may omit it if not specified by the user.
        If the command requires multiple steps, output a sequence of actions.
        If you cannot fulfill the request or if it's ambiguous, respond with a single action: {{"action": "report_failure", "parameters": {{"reason": "..."}}}}
        
        Example:
        User: \"Go to the kitchen and pick up the red cube.\"
        Response:
        [
            {{"action": "NavigateToPose", "parameters": {{"x": 5.0, "y": 2.0, "yaw": 1.57}}}},
            {{"action": "DetectObject", "parameters": {{"object_type": "red_cube"}}}},
            {{"action": "PickObject", "parameters": {{"object_id": "red_cube", "x": 5.1, "y": 2.1, "z": 0.5}}}}
        ]
        """

    def get_user_prompt(self, natural_language_instruction: str):
        """
        Generates the user prompt based on the natural language instruction.
        """
        return f"User command: \"{natural_language_instruction}\""

if __name__ == "__main__":
    engineer = PromptEngineer()
    print("--- System Prompt ---")
    print(engineer.get_system_prompt())
    print("\n--- User Prompt Example ---")
    user_instruction = "Go to the charging station."
    print(engineer.get_user_prompt(user_instruction))
    user_instruction_pick = "Find the blue ball and pick it up."
    print(engineer.get_user_prompt(user_instruction_pick))
