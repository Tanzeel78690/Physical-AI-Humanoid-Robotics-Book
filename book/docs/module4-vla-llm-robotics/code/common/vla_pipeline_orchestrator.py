import rclpy
from rclpy.node import Node
from rclpy.task import Future
from geometry_msgs.msg import PoseStamped
from sensor_msgs.msg import PointCloud2 # For mock perception
import json
import asyncio
import threading
import time

# Custom action types
from robot_vla_msgs.action import NavigateToPose, PickObject, PlaceObject, DetectObject

# From previous chapters
from whisper_integration.speech_to_text import speech_to_text
from whisper_integration.intent_extractor import extract_intent
from llm_planning.plan_generator import PlanGenerator
from ros2_actions.plan_executor import PlanExecutor

class VLAPipelineOrchestrator(Node):
    def __init__(self, llm_api_key=None, llm_model="gpt-3.5-turbo"):
        super().__init__('vla_pipeline_orchestrator')
        self.get_logger().info('VLAPipelineOrchestrator node has been started.')

        self.plan_generator = PlanGenerator(llm_api_key, llm_model)
        self.plan_executor = PlanExecutor() # PlanExecutor is an rclpy node, but will be spun in a thread

        # Mock Perception service client (example)
        # self.mock_perception_client = self.create_client(DetectObject, 'detect_object_service') # If service used

        self.pipeline_running = False
        self._executor_thread = None

    def _spin_executor_node(self):
        """Spins the PlanExecutor node in a separate thread."""
        rclpy.spin(self.plan_executor)
        self.plan_executor.destroy_node()
        self.get_logger().info("PlanExecutor node destroyed.")


    def start_pipeline(self, audio_path: str):
        if self.pipeline_running:
            self.get_logger().warn("VLA pipeline is already running.")
            return

        self.pipeline_running = True
        self.get_logger().info(f"Starting VLA pipeline with audio: {audio_path}")

        # 1. Speech-to-Text with Whisper
        self.get_logger().info("Step 1: Transcribing audio with Whisper...")
        transcribed_text = speech_to_text(audio_path)
        if not transcribed_text:
            self.get_logger().error("Transcription failed. Aborting pipeline.")
            self.pipeline_running = False
            return
        self.get_logger().info(f"Transcribed Text: {transcribed_text}")

        # 2. Extract Intent (simple rule-based)
        # For this orchestrator, we'll pass the full transcribed text to the LLM directly
        # The simple intent extractor can be used as a fallback or for simple commands.
        # robot_intent = extract_intent(transcribed_text)
        # self.get_logger().info(f"Extracted Intent: {robot_intent}")

        # 3. LLM-Based Cognitive Planning
        self.get_logger().info("Step 2: Generating plan with LLM...")
        llm_action_plan = self.plan_generator.generate_plan(transcribed_text)
        if not llm_action_plan:
            self.get_logger().error("LLM plan generation failed. Aborting pipeline.")
            self.pipeline_running = False
            return
        self.get_logger().info(f"Generated LLM Action Plan: {json.dumps(llm_action_plan, indent=2)}")

        # 4. Integrate with ROS 2 Controllers (Execute Plan)
        self.get_logger().info("Step 3: Executing plan with ROS 2 Action Clients...")
        
        # Start the PlanExecutor node in a separate thread to allow concurrent execution
        self._executor_thread = threading.Thread(target=self._spin_executor_node, daemon=True)
        self._executor_thread.start()
        
        # Give the executor node a moment to spin up
        time.sleep(1) 

        # Execute the plan
        self.plan_executor.execute_plan(llm_action_plan)

        self.get_logger().info("VLA pipeline initiated successfully.")
        # The pipeline will continue asynchronously via the plan_executor

    def stop_pipeline(self):
        if self.pipeline_running:
            self.get_logger().info("Stopping VLA pipeline.")
            # Gracefully shutdown executor if needed (PlanExecutor handles its own shutdown via rclpy.spin)
            self.pipeline_running = False
        else:
            self.get_logger().warn("VLA pipeline is not running.")

def main(args=None):
    rclpy.init(args=args)
    # Ensure LLM API key is set as an environment variable or pass directly
    orchestrator = VLAPipelineOrchestrator() 
    
    # Example usage: Replace with actual audio path
    audio_file_path = "path/to/your/voice_command.wav" 
    # For testing, you might use a dummy audio file or mock the speech_to_text function
    
    # Start the pipeline
    orchestrator.start_pipeline(audio_file_path)

    # Keep the orchestrator node alive while the plan executor runs in its own thread
    rclpy.spin(orchestrator)
    
    orchestrator.stop_pipeline()
    orchestrator.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
