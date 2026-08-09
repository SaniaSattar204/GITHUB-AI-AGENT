"""
Planner Agent - Analyzes issues and creates plan
"""
from .base_agent import BaseAgent
from ..tools.github_tools import GitHubTools
from typing import Dict, Any, List
import os

class PlannerAgent(BaseAgent):
    def __init__(self):
        super().__init__("PlannerAgent")
        self.github = GitHubTools()
    
    def process(self, issue_number: int) -> Dict[str, Any]:
        """Analyze issue and create a solution plan"""
        self.log(f"Analyzing issue #{issue_number}")
        
        # Get issue details
        issue = self.github.get_issue(issue_number)
        if not issue:
            return {"error": f"Issue #{issue_number} not found"}
        
        self.log(f"Issue: {issue['title']}")
        
        # Simple analysis (without AI for now)
        plan = {
            "issue_number": issue_number,
            "title": issue['title'],
            "body": issue['body'],
            "labels": issue['labels'],
            "analysis": f"Analyzing issue: {issue['title']}",
            "files_to_modify": [],
            "solution_description": "AI will generate solution",
            "status": "analyzed"
        }
        
        # Add comment to issue
        self.github.comment_on_issue(
            issue_number,
            f"🤖 **AI Agent**: I'm analyzing this issue...\n\n"
            f"**Title**: {issue['title']}\n"
            f"**Labels**: {', '.join(issue['labels'])}"
        )
        
        return plan