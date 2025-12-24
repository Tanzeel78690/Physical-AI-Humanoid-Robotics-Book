import openai
import os
import json

class LLMClient:
    def __init__(self, api_key=None, model="gpt-3.5-turbo", base_url=None):
        """
        Initializes the LLM client with API key and model ID.
        API key can be passed directly or set as an environment variable (OPENAI_API_KEY).
        """
        if api_key is None:
            api_key = os.getenv("OPENAI_API_KEY")
            if api_key is None:
                raise ValueError("OpenAI API key not provided. Set as environment variable OPENAI_API_KEY or pass as argument.")
        
        self.client = openai.OpenAI(api_key=api_key, base_url=base_url)
        self.model = model
        print(f"LLMClient initialized with model: {self.model}")

    def generate_completion(self, prompt, max_tokens=150, temperature=0.7):
        """
        Generates a text completion from the LLM based on the given prompt.
        """
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "user", "content": prompt}
                ],
                max_tokens=max_tokens,
                temperature=temperature,
            )
            return response.choices[0].message.content
        except openai.APIError as e:
            print(f"OpenAI API Error: {e}")
            return None
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            return None

if __name__ == "__main__":
    # Example usage:
    # Ensure OPENAI_API_KEY environment variable is set or pass it directly
    # client = LLMClient(api_key="your_openai_api_key")
    try:
        client = LLMClient()
        test_prompt = "What is the capital of France?"
        print(f"Sending prompt: \"{test_prompt}\"")
        response_text = client.generate_completion(test_prompt)
        if response_text:
            print(f"LLM Response: \"{response_text}\"")

        test_prompt_json = "Generate a JSON object with key 'city' and value 'Paris'."
        print(f"\nSending prompt for JSON: \"{test_prompt_json}\"")
        response_text_json = client.generate_completion(test_prompt_json)
        if response_text_json:
            print(f"LLM Response (JSON): \"{response_text_json}\"")
            try:
                json_obj = json.loads(response_text_json)
                print(f"Parsed JSON: {json_obj}")
            except json.JSONDecodeError:
                print("Could not decode JSON response.")

    except ValueError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Failed to initialize LLMClient or generate completion: {e}")
