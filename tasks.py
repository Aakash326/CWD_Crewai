"""
Task definitions for the CWD travel planning system.
"""
from crewai import Task
from typing import Dict


def create_coordination_task(coordinator, user_request: Dict) -> Task:
    """
    Create the coordination task - Strategic planning and oversight.
    """
    return Task(
        description=f"""
        Analyze the following travel request and create a strategic plan:

        Customer Request:
        - Destination: {user_request['destination']}
        - Travel Dates: {user_request['dates']}
        - Number of Travelers: {user_request['travelers']}
        - Budget: ${user_request['budget']}
        - Interests: {', '.join(user_request['interests'])}

        Your task:
        1. Understand the customer's requirements and preferences
        2. Create a high-level strategic plan
        3. Identify key components needed (flights, hotels, activities)
        4. Define success criteria for the travel plan
        5. Provide strategic direction for the delegator
        """,
        expected_output="""A strategic travel plan document that includes:
        - Customer requirements summary
        - Key travel components to be arranged
        - Budget allocation recommendations
        - Success criteria
        - Strategic direction for task delegation""",
        agent=coordinator
    )


def create_delegation_task(delegator, coordination_task) -> Task:
    """
    Create the delegation task - Task distribution and workflow management.
    """
    return Task(
        description="""
        Based on the strategic plan from the coordinator, perform the following:

        1. Break down the strategic plan into specific, actionable tasks
        2. Assign tasks to appropriate worker agents:
           - Flight Booking Specialist for flight arrangements
           - Hotel Booking Specialist for accommodation
           - Activity Planning Specialist for experiences
        3. Ensure each task has clear requirements and deadlines
        4. Monitor task completion and coordinate between workers
        5. Consolidate results from all workers
        """,
        expected_output="""A delegation report that includes:
        - List of specific tasks assigned to each worker
        - Task priorities and dependencies
        - Consolidated results from worker agents
        - Any issues or concerns identified""",
        agent=delegator,
        context=[coordination_task]
    )


def create_flight_task(flight_worker, user_request: Dict, delegation_task) -> Task:
    """
    Create the flight booking task.
    """
    return Task(
        description=f"""
        Search for and recommend flight options based on these requirements:

        - Origin: (Assume major city near user, or ask)
        - Destination: {user_request['destination']}
        - Travel Dates: {user_request['dates']}
        - Passengers: {user_request['travelers']}
        - Budget Allocation: Approximately ${user_request['budget'] * 0.4} (40% of total budget)

        Use the search_flights tool to find options and provide recommendations.
        Consider factors like: price, travel time, number of stops, and departure times.
        """,
        expected_output="""A flight recommendation report including:
        - Top 2-3 flight options with details
        - Pricing for all passengers
        - Pros and cons of each option
        - Your recommended choice with justification""",
        agent=flight_worker,
        context=[delegation_task]
    )


def create_hotel_task(hotel_worker, user_request: Dict, delegation_task) -> Task:
    """
    Create the hotel booking task.
    """
    return Task(
        description=f"""
        Search for and recommend hotel accommodations based on these requirements:

        - Location: {user_request['destination']}
        - Check-in/Check-out: {user_request['dates']}
        - Guests: {user_request['travelers']}
        - Budget Allocation: Approximately ${user_request['budget'] * 0.35} (35% of total budget)

        Use the search_hotels tool to find options and provide recommendations.
        Consider factors like: price, location, ratings, and amenities.
        """,
        expected_output="""A hotel recommendation report including:
        - Top 2-3 hotel options with details
        - Total cost for the stay
        - Pros and cons of each option
        - Your recommended choice with justification""",
        agent=hotel_worker,
        context=[delegation_task]
    )


def create_activity_task(activity_worker, user_request: Dict, delegation_task) -> Task:
    """
    Create the activity planning task.
    """
    return Task(
        description=f"""
        Plan activities and experiences based on these requirements:

        - Location: {user_request['destination']}
        - Dates: {user_request['dates']}
        - Interests: {', '.join(user_request['interests'])}
        - Budget Allocation: Approximately ${user_request['budget'] * 0.25} (25% of total budget)

        Use the search_activities tool to find options and create an itinerary.
        Ensure a good mix of activities that match the customer's interests.
        """,
        expected_output="""An activity itinerary including:
        - Daily activity recommendations
        - Pricing for all activities
        - Time estimates and logistics
        - Tips for maximizing the experience""",
        agent=activity_worker,
        context=[delegation_task]
    )
