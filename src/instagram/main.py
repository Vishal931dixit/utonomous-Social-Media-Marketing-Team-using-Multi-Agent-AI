import sys
import datetime
from pathlib import Path
from dotenv import load_dotenv

# Ensure 'src' is in python path for direct execution (e.g. python src/instagram/main.py)
src_dir = str(Path(__file__).resolve().parent.parent)
if src_dir not in sys.path:
    sys.path.insert(0, src_dir)

from instagram.crew import InstagramCrew

# Load environment variables (.env)
load_dotenv()


def run():
    """Main interactive execution function."""
    print("=" * 60)
    print("🚀 Instagram Marketing Automation Pipeline")
    print("=" * 60)

    # Collect inputs interactively
    default_desc = "A fitness coaching page focused on home workouts and healthy lifestyle tips"
    default_topic = "New Year fitness resolutions and motivation"

    print("\nPlease provide your campaign details (press Enter to use defaults):")
    
    instagram_description = input(f"\n1. Instagram Account Description\n[Default: {default_desc}]: ").strip()
    if not instagram_description:
        instagram_description = default_desc

    topic_of_the_week = input(f"\n2. Topic of the Week\n[Default: {default_topic}]: ").strip()
    if not topic_of_the_week:
        topic_of_the_week = default_topic

    current_date = datetime.datetime.now().strftime("%Y-%m-%d")

    inputs = {
        "current_date": current_date,
        "instagram_description": instagram_description,
        "topic_of_the_week": topic_of_the_week,
    }

    print("\n" + "-" * 60)
    print("📋 Starting 4-Agent Pipeline:")
    print(f" • Date:        {inputs['current_date']}")
    print(f" • Account:     {inputs['instagram_description']}")
    print(f" • Topic:       {inputs['topic_of_the_week']}")
    print("-" * 60 + "\n")

    try:
        crew_instance = InstagramCrew().crew()
        result = crew_instance.kickoff(inputs=inputs)

        print("\n" + "=" * 60)
        print("✅ Pipeline Completed Successfully!")
        print("=" * 60)
        print("\nGenerated Outputs:")
        print(" - market_research.md (Research & Trends)")
        print(" - visual-content.md  (AI Image Prompts & Visual Directions)")
        print("\nFinal Results Summary:\n")
        print(result)

    except Exception as error:
        print(f"\n❌ Pipeline execution encountered an error: {error}")
        print("Tip: Make sure OPENAI_API_KEY is configured in your .env file.")


if __name__ == "__main__":
    run()
