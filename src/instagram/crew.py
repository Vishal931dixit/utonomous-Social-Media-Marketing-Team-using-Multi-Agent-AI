from pathlib import Path
import yaml
from crewai import Agent, Crew, Process, Task
from instagram.tools.search import SearchTools


class InstagramCrew:
    """Orchestrates the 4-agent Instagram marketing team using CrewAI."""

    def __init__(self):
        config_dir = Path(__file__).resolve().parent / "config"
        
        # Load agent and task definitions from YAML
        with open(config_dir / "agents.yaml", "r", encoding="utf-8") as f:
            self.agents_config = yaml.safe_load(f)

        with open(config_dir / "tasks.yaml", "r", encoding="utf-8") as f:
            self.tasks_config = yaml.safe_load(f)

    # -------------------------------------------------------------
    # Agent definitions
    # -------------------------------------------------------------
    def market_researcher(self) -> Agent:
        cfg = self.agents_config["market_researcher"]
        return Agent(
            role=cfg["role"],
            goal=cfg["goal"],
            backstory=cfg["backstory"],
            tools=[SearchTools.search_internet],
            verbose=True,
        )

    def content_strategist(self) -> Agent:
        cfg = self.agents_config["content_strategist"]
        return Agent(
            role=cfg["role"],
            goal=cfg["goal"],
            backstory=cfg["backstory"],
            verbose=True,
        )

    def visual_creator(self) -> Agent:
        cfg = self.agents_config["visual_creator"]
        return Agent(
            role=cfg["role"],
            goal=cfg["goal"],
            backstory=cfg["backstory"],
            verbose=True,
        )

    def copywriter(self) -> Agent:
        cfg = self.agents_config["copywriter"]
        return Agent(
            role=cfg["role"],
            goal=cfg["goal"],
            backstory=cfg["backstory"],
            verbose=True,
        )

    # -------------------------------------------------------------
    # Task definitions
    # -------------------------------------------------------------
    def market_research_task(self, agent: Agent) -> Task:
        cfg = self.tasks_config["market_research"]
        return Task(
            description=cfg["description"],
            expected_output=cfg["expected_output"],
            output_file=cfg.get("output_file"),
            agent=agent,
        )

    def content_strategy_task(self, agent: Agent) -> Task:
        cfg = self.tasks_config["content_strategy"]
        return Task(
            description=cfg["description"],
            expected_output=cfg["expected_output"],
            agent=agent,
        )

    def visual_creation_task(self, agent: Agent) -> Task:
        cfg = self.tasks_config["visual_content_creation"]
        return Task(
            description=cfg["description"],
            expected_output=cfg["expected_output"],
            output_file=cfg.get("output_file"),
            agent=agent,
        )

    def copywriting_task(self, agent: Agent) -> Task:
        cfg = self.tasks_config["copywriting"]
        return Task(
            description=cfg["description"],
            expected_output=cfg["expected_output"],
            agent=agent,
        )

    # -------------------------------------------------------------
    # Crew builder
    # -------------------------------------------------------------
    def crew(self) -> Crew:
        """Assembles all 4 agents and 4 tasks into a sequential CrewAI workflow."""
        # Instantiate agents
        researcher = self.market_researcher()
        strategist = self.content_strategist()
        visual_artist = self.visual_creator()
        writer = self.copywriter()

        # Instantiate tasks linked to their respective agents
        tasks = [
            self.market_research_task(researcher),
            self.content_strategy_task(strategist),
            self.visual_creation_task(visual_artist),
            self.copywriting_task(writer),
        ]

        # Return configured Crew
        return Crew(
            agents=[researcher, strategist, visual_artist, writer],
            tasks=tasks,
            process=Process.sequential,
            verbose=2,
        )
