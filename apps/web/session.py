"""Session-state keys shared by the session lock middleware and views.

Kept in a tiny module so the middleware and the web views share the same
session keys without importing each other.
"""

SESSION_LOCKED_KEY = "web_locked"
SESSION_ACTIVITY_KEY = "web_last_activity"
