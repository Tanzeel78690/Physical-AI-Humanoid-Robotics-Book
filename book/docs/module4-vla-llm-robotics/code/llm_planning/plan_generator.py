from llm_client import LLMClient
from prompt_engineer import PromptEngineer
import json
import argparse

class PlanGenerator:
    def __init__(self, api_key=None, model="gpt-3.5-turbo"):
        self.llm_client = LLMClient(api_key=api_key, model=model)
        self.prompt_engineer = PromptEngineer()

    def generate_plan(self, natural_language_instruction: str):
        """
        Generates a ROS 2 action plan using the LLM.
        """
        system_prompt = self.prompt_engineer.get_system_prompt()
        user_prompt = self.prompt_engineer.get_user_prompt(natural_language_instruction)
        
        full_prompt = f"{system_prompt}\n{user_prompt}"

        raw_llm_response = self.llm_client.generate_completion(full_prompt)
        
        if raw_llm_response:
            try:
                # Attempt to parse the LLM's response as JSON
                plan = json.loads(raw_llm_response)
                # Basic validation: check if it's a list and contains action/parameters
                if isinstance(plan, list) and all("action" in item and "parameters" in item for item in plan):
                    return plan
                else:
                    print("LLM response is not a valid action plan structure.")
                    return [{"action": "report_failure", "parameters": {"reason": "LLM response parsing failed: Invalid structure."}}]
            except json.JSONDecodeError:
                print(f"LLM response is not valid JSON: {raw_llm_response}")
                return [{"action": "report_failure", "parameters": {"reason": "LLM response parsing failed: Not JSON."}}]
        else:
            return [{"action": "report_failure", "parameters": {"reason": "LLM did not generate a response."}}]

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate a ROS 2 action plan using LLM.")
    parser.add_argument("instruction", type=str, help="Natural language instruction for the robot.")
    parser.add_argument("--api_key", type=str, default=None, help="OpenAI API key (or set OPENAI_API_KEY env var).")
    parser.add_argument("--model", type=str, default="gpt-3.5-turbo", help="LLM model to use.")
    args = parser.parse_args()

    plan_generator = PlanGenerator(api_key=args.api_key, model=args.model)
    
    print(f"Generating plan for: \"{args.instruction}\"")
    action_plan = plan_generator.generate_plan(args.instruction)
    
    print("\n--- Generated Action Plan ---")
    print(json.dumps(action_plan, indent=2))
