"""
Base Agent Class - All agents inherit from this
"""
from abc import ABC, abstractmethod
from typing import Any, Dict
import logging

logger = logging.getLogger(__name__)

class BaseAgent(ABC):
    """Abstract base class for all agents"""
    
    def __init__(self, name: str = "BaseAgent"):
        self.name = name
        self.logger = logging.getLogger(f"{__name__}.{name}")
    
    @abstractmethod
    def process(self, input_data: Any) -> Dict[str, Any]:
        """Main processing method - must be implemented by child classes"""
        pass
    
    def log(self, message: str, level: str = "info"):
        """Logging helper"""
        if level == "debug":
            self.logger.debug(message)
        elif level == "error":
            self.logger.error(message)
        else:
            self.logger.info(message)