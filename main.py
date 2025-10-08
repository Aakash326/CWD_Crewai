"""
Main execution file for the CWD Travel Planning System.
"""
from crewai import Crew, Process
from agents import (
    create_coordinator,
    create_delegator,
    create_flight_worker,
    create_hotel_worker,
    create_activity_worker
)
from tasks import (
    create_coordination_task,
    create_delegation_task,
    create_flight_task,
    create_hotel_task,
    create_activity_task
)
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


def main():
    """
    Main function to run the CWD travel planning system.
    """

    print("=" * 60)
    print("CWD TRAVEL PLANNING SYSTEM")
    print("=" * 60)
    print()

    # ============ USER REQUEST ============
    user_request = {
        "destination": "Paris, France",
        "dates": "June 15-22, 2024",
        "travelers": 2,
        "budget": 3000,
        "interests": ["museums", "food", "culture"]
    }

    print("Customer Request:")
    print(f"  Destination: {user_request['destination']}")
    print(f"  Dates: {user_request['dates']}")
    print(f"  Travelers: {user_request['travelers']}")
    print(f"  Budget: ${user_request['budget']}")
    print(f"  Interests: {', '.join(user_request['interests'])}")
    print()
    print("=" * 60)
    print()

    # ============ CREATE AGENTS ============
    print("Creating agents...")
    coordinator = create_coordinator()
    delegator = create_delegator()
    flight_worker = create_flight_worker()
    hotel_worker = create_hotel_worker()
    activity_worker = create_activity_worker()
    print("✓ All agents created")
    print()

    # ============ CREATE TASKS ============
    print("Creating tasks...")
    coordination_task = create_coordination_task(coordinator, user_request)
    delegation_task = create_delegation_task(delegator, coordination_task)
    flight_task = create_flight_task(flight_worker, user_request, delegation_task)
    hotel_task = create_hotel_task(hotel_worker, user_request, delegation_task)
    activity_task = create_activity_task(activity_worker, user_request, delegation_task)
    print("✓ All tasks created")
    print()

    # ============ CREATE CREW ============
    print("Assembling crew...")
    crew = Crew(
        agents=[
            delegator,
            flight_worker,
            hotel_worker,
            activity_worker
        ],
        tasks=[
            coordination_task,
            delegation_task,
            flight_task,
            hotel_task,
            activity_task
        ],
        
        process=Process.hierarchical,
        manager_agent=coordinator,
        verbose=True
    )
    print("✓ Crew assembled")
    print()

    # ============ EXECUTE ============
    print("=" * 60)
    print("STARTING TRAVEL PLANNING PROCESS...")
    print("=" * 60)
    print()

    try:
        result = crew.kickoff()

        print()
        print("=" * 60)
        print("TRAVEL PLAN COMPLETE!")
        print("=" * 60)
        print()
        print(result)

    except Exception as e:
        print(f"Error during execution: {str(e)}")
        raise


if __name__ == "__main__":
    # Set your OpenAI API key
    # os.environ["OPENAI_API_KEY"] = "your-api-key-here"

    # Check if API key is set
    if not os.environ.get("OPENAI_API_KEY"):
        print("ERROR: Please set your OPENAI_API_KEY environment variable")
        print("You can do this by:")
        print("  1. export OPENAI_API_KEY='your-key-here' (Linux/Mac)")
        print("  2. set OPENAI_API_KEY=your-key-here (Windows)")
        print("  3. Uncomment the line in main.py and add your key directly")
    else:
        main()
