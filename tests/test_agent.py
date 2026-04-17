import unittest
from agents.main_agent import Agent

class TestAgent(unittest.TestCase):
    def setUp(self):
        self.agent = Agent()

    def test_agent_initialization(self):
        self.assertIsNotNone(self.agent.llm)
        self.assertIsNotNone(self.agent.tools_map)

    def test_agent_run_calculate(self):
        response = self.agent.run("What is 2 + 2?")
        self.assertIn("4", response)

    def test_agent_run_mcp_test_suite_status(self):
        response = self.agent.run("What is the status of the Calendly MCP test suite?")
        self.assertIn("Calendly MCP test suite is running", response)

if __name__ == '__main__':
    unittest.main()