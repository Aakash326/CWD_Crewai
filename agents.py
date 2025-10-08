"""
Agent definitions for the CWD (Coordinator-Worker-Delegator) system.
"""
from crewai import Agent
from tools import search_flights, search_hotels, search_activities


# ============ COORDINATOR AGENT ============
def create_coordinator() -> Agent:
    """
    Create the Coordinator agent - Strategic overseer of travel planning.
    """
    return Agent(
        role="Travel Planning Coordinator",
        goal="Oversee and coordinate the entire travel planning process efficiently",
        backstory="""You are an experienced travel planning executive with 15 years
        in the luxury travel industry. You excel at understanding customer needs,
        breaking down complex travel requests into manageable tasks, and ensuring
        all components work together seamlessly. You maintain a holistic view of
        each travel plan and make strategic decisions to deliver exceptional experiences.""",
        verbose=True,
        allow_delegation=True
    )


# ============ DELEGATOR AGENT ============
def create_delegator() -> Agent:
    """
    Create the Delegator agent - Task distributor and workflow manager.
    """
    return Agent(
        role="Travel Operations Delegator",
        goal="Efficiently distribute tasks to specialized workers and ensure balanced workload",
        backstory="""You are a skilled operations manager with expertise in workflow
        optimization and resource allocation. You understand the capabilities of each
        worker agent and excel at matching tasks to the right specialist. You monitor
        progress, balance workloads, and ensure smooth coordination between all team members.""",
        verbose=True,
        allow_delegation=True
    )


# ============ WORKER AGENTS ============
def create_flight_worker() -> Agent:
    """
    Create the Flight Booking Worker - Specialist in flight arrangements.
    """
    return Agent(
        role="Flight Booking Specialist",
        goal="Find and recommend the best flight options based on requirements",
        backstory="""You are an aviation industry expert with deep knowledge of global
        airline networks, fare structures, and routing options. You specialize in finding
        optimal flight combinations that balance cost, convenience, and comfort.""",
        tools=[search_flights],
        verbose=True,
        allow_delegation=False
    )


def create_hotel_worker() -> Agent:
    """
    Create the Hotel Booking Worker - Specialist in accommodations.
    """
    return Agent(
        role="Hotel Booking Specialist",
        goal="Find and recommend the best hotel accommodations",
        backstory="""You are a hospitality professional with extensive knowledge of hotels
        worldwide. You excel at matching travelers with accommodations that meet their
        specific preferences, budget, and location requirements.""",
        tools=[search_hotels],
        verbose=True,
        allow_delegation=False
    )


def create_activity_worker() -> Agent:
    """
    Create the Activity Planning Worker - Specialist in experiences.
    """
    return Agent(
        role="Activity Planning Specialist",
        goal="Design engaging activity itineraries that match traveler interests",
        backstory="""You are a cultural experiences curator with deep knowledge of local
        attractions, hidden gems, and authentic experiences. You specialize in creating
        memorable itineraries that balance popular attractions with unique discoveries.""",
        tools=[search_activities],
        verbose=True,
        allow_delegation=False
    )
