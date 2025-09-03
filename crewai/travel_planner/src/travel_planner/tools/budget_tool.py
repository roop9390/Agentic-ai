from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field

class BudgetToolInput(BaseModel):
    items: str = Field(..., description="The items to analyze for budgeting")
    total_budget: float = Field(..., description="The total budget available")

class BudgetTool(BaseTool):
    name: str = "Budget Analyzer"
    description: str = "Analyze costs and optimize choices to fit within a budget"
    args_schema: Type[BaseModel] = BudgetToolInput

    def _run(self, items: str, total_budget: float) -> str:
        print(f"Analyzing budget for items: {items}")
        print(f"Total budget: ${total_budget}")
        
        # Simple heuristic budgeting algorithm
        # This is a mock implementation - in a real scenario, you'd parse the items
        # and calculate costs more accurately
        
        # For demonstration, we'll assume some fixed costs
        flight_cost = 700
        hotel_cost_per_night = 120
        num_nights = 6
        total_hotel_cost = hotel_cost_per_night * num_nights
        daily_expenses = 100 * num_nights
        
        total_estimated_cost = flight_cost + total_hotel_cost + daily_expenses
        
        if total_estimated_cost <= total_budget:
            return (
                f"Budget analysis complete. Estimated total cost: ${total_estimated_cost}\n"
                f"Breakdown:\n- Flights: ${flight_cost}\n- Hotel ({num_nights} nights): ${total_hotel_cost}\n"
                f"- Daily expenses: ${daily_expenses}\n"
                f"This fits within your ${total_budget} budget with ${total_budget - total_estimated_cost} to spare."
            )
        else:
            return (
                f"Budget analysis complete. Estimated total cost: ${total_estimated_cost}\n"
                f"This exceeds your ${total_budget} budget by ${total_estimated_cost - total_budget}.\n"
                "Suggestions: Consider cheaper accommodations, fewer nights, or look for flight deals."
            )

# Create an instance of the BudgetTool
budget_tool_instance = BudgetTool()