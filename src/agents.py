"""
CrewAI Agents Module
Manages two specialized agents using Google Gemini API via LiteLLM.
"""

from typing import Optional
from crewai import Agent, Task, Crew
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class AgentManager:
    """Manages the creation and execution of CrewAI agents using Gemini."""
    
    def __init__(self):
        # Load environment variables
        self.gemini_api_key = os.getenv("GEMINI_API_KEY", "")
        
        # Validate required environment variables
        if not self.gemini_api_key:
            raise ValueError("GEMINI_API_KEY is required. Please set it in your .env file.")
        
        # Set environment variables for LiteLLM
        os.environ["GEMINI_API_KEY"] = self.gemini_api_key
        
        # Using the exact model name available in the user's account
        self.llm_model = "gemini/gemini-flash-latest"
    
    def create_manager_agent(self, name: str = "Architect Agent",
                            role: str = "Senior Software Architect",
                            goal: str = "Plan software architecture and design",
                            backstory: Optional[str] = None) -> Agent:
        """
        Creates a Manager agent that uses Gemini.
        """
        if backstory is None:
            backstory = """You are an expert software architect. You excel at breaking down complex problems
            into manageable components and creating detailed technical specifications."""
        
        return Agent(
            name=name,
            role=role,
            goal=goal,
            backstory=backstory,
            llm=self.llm_model,
            verbose=True,
            allow_delegation=False
        )
    
    def create_coder_agent(self, name: str = "Coder Agent",
                          role: str = "Senior Python Developer",
                          goal: str = "Write clean, efficient code based on specifications",
                          backstory: Optional[str] = None) -> Agent:
        """
        Creates a Coder agent that uses Gemini.
        """
        if backstory is None:
            backstory = """You are an expert Python developer. You excel at
            translating technical specifications into production-ready code."""
        
        return Agent(
            name=name,
            role=role,
            goal=goal,
            backstory=backstory,
            llm=self.llm_model,
            verbose=True,
            allow_delegation=False
        )
    
    def create_planning_task(self, manager_agent: Agent, 
                            task_description: str) -> Task:
        """
        Creates a planning task for the Manager agent.
        """
        return Task(
            description=task_description,
            agent=manager_agent,
            expected_output="Detailed software architecture plan with components, data flow, and implementation strategy",
        )
    
    def create_coding_task(self, coder_agent: Agent,
                          planning_specification: str) -> Task:
        """
        Creates a coding task for the Coder agent.
        """
        return Task(
            description=f"Based on the following specification, write the complete code implementation:\n\n{planning_specification}",
            agent=coder_agent,
            expected_output="Complete, production-ready Python code with proper error handling and documentation",
        )
    
    def create_crew(self, manager_agent: Agent, coder_agent: Agent) -> Crew:
        """
        Creates a Crew with Manager and Coder agents.
        """
        return Crew(
            agents=[manager_agent, coder_agent],
            tasks=[],  # Tasks will be added dynamically
            verbose=True,
            process="sequential",
        )


# Global agent manager instance
agent_manager = AgentManager()
