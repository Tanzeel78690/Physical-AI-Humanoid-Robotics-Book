import whisper
import argparse
import time

def speech_to_text(audio_path: str, model_name: str = "base"):
    """
    Transcribes audio from a given path to text using OpenAI Whisper.
    """
    try:
        model = whisper.load_model(model_name)
        start_time = time.time()
        result = model.transcribe(audio_path)
        end_time = time.time()
        print(f"Transcription time: {end_time - start_time:.2f} seconds")
        return result["text"]
    except Exception as e:
        print(f"Error during transcription: {e}")
        return None

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Transcribe audio to text using OpenAI Whisper.")
    parser.add_argument("audio_path", type=str, help="Path to the audio file (e.g., .wav, .mp3)")
    parser.add_argument("--model", type=str, default="base", 
                        help="Whisper model to use (tiny, base, small, medium, large). Default is 'base'.")
    args = parser.parse_args()

    print(f"Loading Whisper model: {args.model}...")
    transcribed_text = speech_to_text(args.audio_path, args.model)

    if transcribed_text:
        print(f"\nOriginal Audio: {args.audio_path}")
        print(f"Transcribed Text: \"{transcribed_text}\"")
    else:
        print("Transcription failed.")
