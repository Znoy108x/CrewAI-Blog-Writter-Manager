from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from crewai_tools import SerperDevTool
from typing import List

@CrewBase
class BlogWriter():
    """BlogWriter crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    @agent
    def researcher(self) -> Agent:
        return Agent(
            config=self.agents_config['researcher'],       
            tools=[SerperDevTool()], 
            verbose=False
        )

    @agent
    def writer(self) -> Agent:
        return Agent(
            config=self.agents_config['writer'], 
            verbose=False
        )

    @agent
    def editor(self) -> Agent:
        return Agent(
            config=self.agents_config['editor'], 
            verbose=False
        )

    @task
    def research_task(self) -> Task:    
        return Task(
            config=self.tasks_config['research_task'], 
            output_file='./output/research.md'
        )
    
    @task
    def writer_task(self) -> Task:
        return Task(
            config=self.tasks_config['writer_task'], 
            output_file='./output/post.md'
        )

    @task
    def editor_task(self) -> Task:
        return Task(
            config=self.tasks_config['editor_task'], 
            output_file='./output/edited_post.md'
        )

    @crew
    def crew(self) -> Crew:

        manager = Agent(
            config=self.agents_config['manager'],
            allow_delegation=True,
            verbose=True
        )

        return Crew(
            agents=self.agents,
            tasks=self.tasks, 
            process=Process.hierarchical,
            manager_agent=manager,
            verbose=True,
        )
