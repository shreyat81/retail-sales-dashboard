"""
Database module for Retail Sales Dashboard.
Handles database initialization, connections, and queries.
"""

from .db_config import DatabaseConfig
from .init_db import DatabaseInitializer

__all__ = ['DatabaseConfig', 'DatabaseInitializer']
