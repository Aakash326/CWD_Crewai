# CWD Travel Planning System

An intelligent multi-agent travel planning system built using CrewAI that implements the **Coordinator-Worker-Delegator (CWD)** pattern for efficient task management and execution.

## 🎯 Overview

This system demonstrates a hierarchical multi-agent architecture where specialized agents work together to create comprehensive travel plans. The CWD pattern enables efficient delegation, parallel execution, and coordinated decision-making.

## 🏗️ Architecture

The system implements three distinct agent types in a hierarchical structure:

### 🎓 Coordinator (Manager Agent)
- **Role**: Travel Planning Coordinator
- **Responsibilities**:
  - Strategic oversight of the entire travel planning process
  - Analyzes customer requirements and preferences
  - Creates high-level strategic plans
  - Defines success criteria and quality standards
  - Reviews and approves final travel plans
- **Capabilities**: Can delegate tasks to the Delegator agent

### 📋 Delegator (Operations Manager)
- **Role**: Travel Operations Delegator
- **Responsibilities**:
  - Breaks down strategic plans into actionable tasks
  - Assigns tasks to specialized worker agents
  - Manages workflow and workload distribution
  - Monitors task completion and progress
  - Consolidates results from all workers
  - Ensures coordination between team members
- **Capabilities**: Can delegate to worker agents

### 👷 Workers (Specialists)
Three specialized worker agents handle specific aspects of travel planning:

1. **Flight Booking Specialist**
   - Searches for flight options
   - Analyzes routes, pricing, and schedules
   - Recommends optimal flight combinations
   - Tools: `search_flights`

2. **Hotel Booking Specialist**
   - Finds accommodation options
   - Evaluates hotels based on location, price, and amenities
   - Provides hotel recommendations
   - Tools: `search_hotels`

3. **Activity Planning Specialist**
   - Curates experiences and activities
   - Matches activities to traveler interests
   - Creates daily itineraries
   - Tools: `search_activities`

## 📁 Project Structure

```
CWD/
├── tools.py          # Custom tools for travel search (flights, hotels, activities)
├── agents.py         # Agent definitions (coordinator, delegator, 3 workers)
├── tasks.py          # Task definitions for each agent with context
├── main.py           # Main execution file with crew setup
├── requirements.txt  # Python dependencies (crewai, openai, dotenv)
├── .env.example      # Environment variable template
├── .env              # Your API keys (not committed to git)
├── .gitignore        # Git ignore file
└── README.md         # This documentation
```

## 🔄 Workflow

```
Customer Request
      ↓
┌─────────────────┐
│  Coordinator    │  1. Analyzes request
│   (Manager)     │  2. Creates strategic plan
└────────┬────────┘  3. Delegates to operations
         ↓
┌─────────────────┐
│   Delegator     │  4. Breaks down into tasks
│  (Operations)   │  5. Assigns to workers
└────────┬────────┘  6. Monitors progress
         ↓
    ┌────┴────┬──────────┬──────────┐
    ↓         ↓          ↓          ↓
┌────────┐ ┌────────┐ ┌────────┐
│ Flight │ │ Hotel  │ │Activity│  7. Execute tasks in parallel
│ Worker │ │ Worker │ │ Worker │  8. Use specialized tools
└───┬────┘ └───┬────┘ └───┬────┘  9. Return results
    └──────────┴──────────┘
         ↓
┌─────────────────┐
│   Delegator     │  10. Consolidates results
└────────┬────────┘
         ↓
┌─────────────────┐
│  Coordinator    │  11. Reviews and finalizes
└────────┬────────┘  12. Delivers travel plan
         ↓
   Final Travel Plan
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- OpenAI API key
- pip package manager

### Installation

1. **Clone or navigate to the project directory**
```bash
cd /path/to/CWD
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Configure environment variables**

Option A: Using .env file (Recommended)
```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your OpenAI API key
# .env file content:
OPENAI_API_KEY=your-actual-api-key-here
```

Option B: Export directly (Temporary)
```bash
export OPENAI_API_KEY='your-actual-api-key-here'
```

4. **Run the system**
```bash
python main.py
```

### Expected Output

The system will:
1. Display the customer request details
2. Create and initialize all agents
3. Define and assign tasks
4. Execute the hierarchical workflow
5. Display the complete travel plan with:
   - Flight options and recommendations
   - Hotel options with pricing
   - Activity itinerary
   - Budget breakdown

## 💡 How It Works

### Process Flow

1. **📝 User Request**
   - System receives travel requirements (destination, dates, travelers, budget, interests)
   - Request is formatted and validated

2. **🎯 Strategic Planning (Coordinator)**
   - Analyzes customer requirements
   - Creates high-level strategic plan
   - Allocates budget across components (40% flights, 35% hotels, 25% activities)
   - Defines success criteria

3. **📊 Task Delegation (Delegator)**
   - Breaks strategic plan into specific tasks
   - Assigns tasks to appropriate worker agents
   - Sets priorities and dependencies
   - Monitors execution

4. **⚙️ Parallel Execution (Workers)**
   - Flight Worker: Searches and recommends flights using `search_flights` tool
   - Hotel Worker: Finds accommodations using `search_hotels` tool
   - Activity Worker: Plans experiences using `search_activities` tool
   - All workers execute simultaneously for efficiency

5. **🔄 Results Consolidation (Delegator)**
   - Collects results from all workers
   - Validates completeness
   - Identifies any issues or gaps
   - Prepares consolidated report

6. **✅ Final Review & Delivery (Coordinator)**
   - Reviews consolidated results
   - Ensures alignment with customer requirements
   - Verifies budget compliance
   - Delivers final comprehensive travel plan

## 🔧 Customization

### 1. Modify Travel Request

Edit the `user_request` dictionary in `main.py` (lines 33-39):

```python
user_request = {
    "destination": "Tokyo, Japan",
    "dates": "December 1-10, 2024",
    "travelers": 4,
    "budget": 5000,
    "interests": ["technology", "food", "temples", "shopping"]
}
```

### 2. Add New Custom Tools

Create new tools in `tools.py`:

```python
from crewai.tools import tool
from typing import Dict

@tool("Search for car rentals")
def search_car_rentals(location: str, start_date: str, end_date: str) -> Dict:
    """
    Search for available car rental options.

    Args:
        location: Pickup location
        start_date: Rental start date
        end_date: Rental end date

    Returns:
        Dictionary with car rental options
    """
    # Your implementation here
    return {"rentals": [...]}
```

### 3. Create New Worker Agents

Add specialized workers in `agents.py`:

```python
def create_transport_worker() -> Agent:
    """Create a Transportation Specialist worker."""
    return Agent(
        role="Transportation Specialist",
        goal="Find the best local transportation options",
        backstory="""You are a local transportation expert who knows
        all about getting around efficiently in any city.""",
        tools=[search_car_rentals, search_public_transport],
        verbose=True,
        allow_delegation=False
    )
```

### 4. Modify Agent Backstories

Customize agent personalities and expertise in `agents.py` to match your use case.

### 5. Adjust Budget Allocation

Modify budget percentages in `tasks.py`:
- Current: 40% flights, 35% hotels, 25% activities
- Customize based on travel priorities

### 6. Change Process Type

In `main.py`, switch between different CrewAI processes:
```python
# Hierarchical (current)
process=Process.hierarchical

# Sequential (tasks run one after another)
process=Process.sequential
```

## 📊 Key Features

✅ **Hierarchical Agent Architecture** - Manager coordinates delegator and workers
✅ **Parallel Task Execution** - Workers execute simultaneously for speed
✅ **Context-Aware Tasks** - Tasks share context for better coordination
✅ **Specialized Tools** - Custom tools for flight, hotel, and activity search
✅ **Budget Management** - Intelligent allocation across travel components
✅ **Extensible Design** - Easy to add new agents, tools, and capabilities
✅ **Environment Configuration** - Secure API key management via .env

## 🛠️ Technical Details

### Technologies Used
- **CrewAI**: Multi-agent orchestration framework
- **OpenAI GPT**: LLM for agent intelligence
- **Python-dotenv**: Environment variable management
- **Pydantic**: Data validation

### Agent Configuration
- **Coordinator**: Manager agent with full delegation rights
- **Delegator**: Middle-tier agent managing workers
- **Workers**: Specialized agents with specific tools (no delegation)

### Task Dependencies
Tasks are linked via context:
- Delegation task depends on coordination task
- Worker tasks depend on delegation task
- Ensures proper information flow

## ⚠️ Important Notes

- **Demo System**: Tools return simulated data (not real API calls)
- **API Costs**: Uses OpenAI API (costs apply based on usage)
- **Production Use**: Replace mock tools with real travel API integrations
- **Budget Estimates**: Allocations are examples, adjust for real scenarios
- **Error Handling**: Basic error handling included, enhance for production

## 🐛 Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'crewai'"
**Solution**: Install dependencies
```bash
pip install -r requirements.txt
```

### Issue: "OPENAI_API_KEY not found"
**Solution**: Verify .env file exists and contains API key
```bash
cat .env  # Should show OPENAI_API_KEY=sk-...
```

### Issue: "Manager agent should not be included in agents list"
**Solution**: Already fixed - coordinator is only in `manager_agent` parameter

### Issue: Agent responses are too verbose
**Solution**: Set `verbose=False` in agent definitions in `agents.py`

## 📈 Future Enhancements

- [ ] Integration with real travel APIs (Amadeus, Skyscanner)
- [ ] Database persistence for travel plans
- [ ] User authentication and multi-user support
- [ ] Cost optimization algorithms
- [ ] Real-time pricing and availability
- [ ] Interactive CLI or web interface
- [ ] Travel plan export (PDF, email)
- [ ] Multi-destination trip planning
- [ ] Weather and seasonal recommendations

## 📝 License

MIT License - Feel free to use, modify, and distribute

## 🤝 Contributing

Contributions welcome! Areas for improvement:
- Additional worker agents (transport, dining, etc.)
- Integration with real APIs
- Enhanced error handling
- Unit tests
- Documentation improvements

## 📧 Support

For issues or questions:
1. Check the troubleshooting section
2. Review CrewAI documentation: https://docs.crewai.com
3. Open an issue in the project repository

---

**Built with ❤️ using CrewAI and OpenAI**
