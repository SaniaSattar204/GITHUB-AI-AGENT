"""
GitHub Tools - API interactions
"""
import os
from github import Github
from github import Auth
from typing import List, Dict, Optional
import logging

logger = logging.getLogger(__name__)

class GitHubTools:
    def __init__(self):
        """Initialize GitHub connection"""
        token = os.getenv("GITHUB_TOKEN")
        self.repo_name = os.getenv("GITHUB_REPOSITORY")
        
        if not token:
            raise ValueError("GITHUB_TOKEN not found in environment")
        
        # GitHub authentication
        auth = Auth.Token(token)
        self.g = Github(auth=auth)
        self.repo = self.g.get_repo(self.repo_name)
        logger.info(f"Connected to GitHub repo: {self.repo_name}")
    
    def get_issue(self, issue_number: int):
        """Get issue details by number"""
        try:
            issue = self.repo.get_issue(issue_number)
            return {
                "number": issue.number,
                "title": issue.title,
                "body": issue.body or "",
                "state": issue.state,
                "labels": [label.name for label in issue.labels],
                "created_at": issue.created_at,
                "author": issue.user.login
            }
        except Exception as e:
            logger.error(f"Error fetching issue #{issue_number}: {e}")
            return None
    
    def get_issues_with_label(self, label: str) -> List[Dict]:
        """Get all open issues with specific label"""
        try:
            issues = self.repo.get_issues(state="open", labels=[label])
            return [{
                "number": issue.number,
                "title": issue.title,
                "body": issue.body or "",
                "labels": [label.name for label in issue.labels]
            } for issue in issues]
        except Exception as e:
            logger.error(f"Error fetching issues with label '{label}': {e}")
            return []
    
    def comment_on_issue(self, issue_number: int, comment: str) -> bool:
        """Add comment to issue"""
        try:
            issue = self.repo.get_issue(issue_number)
            issue.create_comment(comment)
            logger.info(f"Comment added to issue #{issue_number}")
            return True
        except Exception as e:
            logger.error(f"Error commenting on issue #{issue_number}: {e}")
            return False
    
    def create_branch(self, branch_name: str, from_branch: str = "main") -> bool:
        """Create new branch from main"""
        try:
            main_ref = self.repo.get_git_ref(f"heads/{from_branch}")
            self.repo.create_git_ref(f"refs/heads/{branch_name}", main_ref.object.sha)
            logger.info(f"Branch created: {branch_name}")
            return True
        except Exception as e:
            logger.error(f"Error creating branch: {e}")
            return False
    
    def create_pull_request(self, title: str, body: str, head: str, base: str = "main") -> Optional[str]:
        """Create pull request"""
        try:
            pr = self.repo.create_pull(
                title=title,
                body=body,
                head=head,
                base=base
            )
            logger.info(f"PR created: {pr.html_url}")
            return pr.html_url
        except Exception as e:
            logger.error(f"Error creating PR: {e}")
            return None