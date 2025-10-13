"""Test agent implementations."""
from agents.researcher_agent import ResearcherAgent

def test_researcher_init():
    agent = ResearcherAgent("test_01")
    assert agent.agent_id == "test_01"
