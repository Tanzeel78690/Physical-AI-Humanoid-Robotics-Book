import rclpy
from rclpy.node import Node
import time
import os
import argparse
from vla_pipeline_orchestrator import VLAPipelineOrchestrator

# This script would simulate the user interaction
# In a real scenario, this might be a GUI or a more complex command-line interface

class MiniProjectManagerNode(Node):
    def __init__(self, audio_file_path: str, llm_api_key: str = None, llm_model: str = "gpt-3.5-turbo"):
        super().__init__('mini_project_manager_node')
        self.get_logger().info('MiniProjectManager node has been started.')
        
        self.orchestrator = VLAPipelineOrchestrator(llm_api_key=llm_api_key, llm_model=llm_model)
        self.audio_file_path = audio_file_path

        # Start the VLA pipeline
        self.get_logger().info(f"Starting VLA pipeline with audio: {self.audio_file_path}")
        self.orchestrator.start_pipeline(self.audio_file_path)
        
        # Keep spinning to allow the orchestrator and its executor to run
        self.timer = self.create_timer(1.0, self.check_pipeline_status)

    def check_pipeline_status(self):
        if not self.orchestrator.pipeline_running:
            self.get_logger().info("VLA pipeline has completed or stopped.")
            self.timer.cancel()
            rclpy.shutdown() # Shutdown rclpy if pipeline is done

def main(args=None):
    rclpy.init(args=args)
    parser = argparse.ArgumentParser(description="Manage the VLA mini-project workflow.")
    parser.add_argument("audio_path", type=str, help="Path to the audio file for the voice command.")
    parser.add_argument("--llm_api_key", type=str, default=None, help="LLM API key (or set OPENAI_API_KEY env var).")
    parser.add_argument("--llm_model", type=str, default="gpt-3.5-turbo", help="LLM model to use.")
    args, _ = parser.parse_known_args(args) # Use parse_known_args for rclpy compatibility

    manager_node = MiniProjectManagerNode(
        audio_file_path=args.audio_file_path,
        llm_api_key=args.llm_api_key,
        llm_model=args.llm_model
    )
    
    try:
        rclpy.spin(manager_node)
    except KeyboardInterrupt:
        pass
    finally:
        manager_node.orchestrator.stop_pipeline() # Ensure pipeline is stopped on exit
        manager_node.destroy_node()
        if rclpy.ok(): # Check if rclpy is still active before shutting down
             rclpy.shutdown()

if __name__ == '__main__':
    main()
