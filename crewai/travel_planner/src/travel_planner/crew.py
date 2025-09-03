# from crewai import Agent, Crew, Process, Task
# from crewai.project import CrewBase, agent, crew, task
# from crewai.agents.agent_builder.base_agent import BaseAgent
# from typing import List
# # If you want to run a snippet of code before or after the crew starts,
# # you can use the @before_kickoff and @after_kickoff decorators
# # https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators

# @CrewBase
# class TravelPlanner():
#     """TravelPlanner crew"""

#     agents: List[BaseAgent]
#     tasks: List[Task]

#     # Learn more about YAML configuration files here:
#     # Agents: https://docs.crewai.com/concepts/agents#yaml-configuration-recommended
#     # Tasks: https://docs.crewai.com/concepts/tasks#yaml-configuration-recommended
    
#     # If you would like to add tools to your agents, you can learn more about it here:
#     # https://docs.crewai.com/concepts/agents#agent-tools
#     @agent
#     def researcher(self) -> Agent:
#         return Agent(
#             config=self.agents_config['researcher'], # type: ignore[index]
#             verbose=True
#         )

#     @agent
#     def reporting_analyst(self) -> Agent:
#         return Agent(
#             config=self.agents_config['reporting_analyst'], # type: ignore[index]
#             verbose=True
#         )

#     # To learn more about structured task outputs,
#     # task dependencies, and task callbacks, check out the documentation:
#     # https://docs.crewai.com/concepts/tasks#overview-of-a-task
#     @task
#     def research_task(self) -> Task:
#         return Task(
#             config=self.tasks_config['research_task'], # type: ignore[index]
#         )

#     @task
#     def reporting_task(self) -> Task:
#         return Task(
#             config=self.tasks_config['reporting_task'], # type: ignore[index]
#             output_file='report.md'
#         )

#     @crew
#     def crew(self) -> Crew:
#         """Creates the TravelPlanner crew"""
#         # To learn how to add knowledge sources to your crew, check out the documentation:
#         # https://docs.crewai.com/concepts/knowledge#what-is-knowledge

#         return Crew(
#             agents=self.agents, # Automatically created by the @agent decorator
#             tasks=self.tasks, # Automatically created by the @task decorator
#             process=Process.sequential,
#             verbose=True,
#             # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
#         )


from typing import List
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, task, crew

from travel_planner.agent import (
    research_agent,
    # budget_agent,
    # logistics_agent,
    # coordinator_agent
)

from travel_planner.tasks import (
    research_task,
    # budget_task,
    # logistics_task,
    # consolidate_task
)


@CrewBase
class TravelPlannerCrew:
    """Smart Travel Planner Crew"""

    agents: List[Agent]
    tasks: List[Task]

    @agent
    def research_agent_method(self) -> Agent:
        return research_agent

    # @agent
    # def budget_agent_method(self) -> Agent:
    #     return budget_agent

    # @agent
    # def logistics_agent_method(self) -> Agent:
    #     return logistics_agent

    # @agent
    # def coordinator_agent_method(self) -> Agent:
    #     return coordinator_agent

    @task
    def research_task_method(self) -> Task:
        return research_task

    # @task
    # def budget_task_method(self) -> Task:
    #     return budget_task

    # @task
    # def logistics_task_method(self) -> Task:
    #     return logistics_task

    # @task
    # def consolidate_task_method(self) -> Task:
    #     return consolidate_task

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )

