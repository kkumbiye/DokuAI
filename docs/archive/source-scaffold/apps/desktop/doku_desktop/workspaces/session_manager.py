"""
Session Manager

Manages workspace session persistence and restoration.
"""

from pathlib import Path
import json
from typing import Dict, Any, Optional
from kivy import Logger


class SessionManager:
    """
    Manages workspace session persistence.

    Saves and restores workspace layouts, positions,
    and user preferences across sessions.
    """

    def __init__(self):
        self._session_dir = Path.home() / ".doku" / "workspaces"
        self._session_dir.mkdir(parents=True, exist_ok=True)
        self._last_workspace_file = self._session_dir / "last_workspace.json"

    def save_workspace_layout(self, workspace_id: str, layout_data: Dict[str, Any]) -> bool:
        """Save workspace layout to disk."""
        try:
            file_path = self._session_dir / f"{workspace_id}_layout.json"
            with open(file_path, "w", encoding="utf-8") as f:
                json.dump(layout_data, f, indent=2)
            Logger.debug(f"SessionManager: Saved layout for {workspace_id}")
            return True
        except Exception as e:
            Logger.error(f"SessionManager: Failed to save layout for {workspace_id}: {e}")
            return False

    def load_workspace_layout(self, workspace_id: str) -> Optional[Dict[str, Any]]:
        """Load workspace layout from disk."""
        try:
            file_path = self._session_dir / f"{workspace_id}_layout.json"
            if file_path.exists():
                with open(file_path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                Logger.debug(f"SessionManager: Loaded layout for {workspace_id}")
                return data
        except Exception as e:
            Logger.error(f"SessionManager: Failed to load layout for {workspace_id}: {e}")
        return None

    def save_workspace_state(self, workspace_id: str, state: Dict[str, Any]) -> bool:
        """Save general workspace state (UI positions, etc.)."""
        try:
            file_path = self._session_dir / f"{workspace_id}_state.json"
            with open(file_path, "w", encoding="utf-8") as f:
                json.dump(state, f, indent=2)
            return True
        except Exception as e:
            Logger.error(f"SessionManager: Failed to save state for {workspace_id}: {e}")
            return False

    def load_workspace_state(self, workspace_id: str) -> Optional[Dict[str, Any]]:
        """Load general workspace state."""
        try:
            file_path = self._session_dir / f"{workspace_id}_state.json"
            if file_path.exists():
                with open(file_path, "r", encoding="utf-8") as f:
                    return json.load(f)
        except Exception as e:
            Logger.error(f"SessionManager: Failed to load state for {workspace_id}: {e}")
        return None

    def set_last_workspace(self, workspace_id: str) -> bool:
        """Set the last active workspace."""
        try:
            data = {"last_workspace": workspace_id}
            with open(self._last_workspace_file, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2)
            return True
        except Exception as e:
            Logger.error(f"SessionManager: Failed to save last workspace: {e}")
            return False

    def get_last_workspace(self) -> Optional[str]:
        """Get the last active workspace."""
        try:
            if self._last_workspace_file.exists():
                with open(self._last_workspace_file, "r", encoding="utf-8") as f:
                    data = json.load(f)
                return data.get("last_workspace")
        except Exception as e:
            Logger.error(f"SessionManager: Failed to load last workspace: {e}")
        return None

    def clear_workspace_data(self, workspace_id: str) -> bool:
        """Clear all saved data for a workspace."""
        try:
            for suffix in ["_layout.json", "_state.json"]:
                file_path = self._session_dir / f"{workspace_id}{suffix}"
                if file_path.exists():
                    file_path.unlink()
            Logger.debug(f"SessionManager: Cleared data for {workspace_id}")
            return True
        except Exception as e:
            Logger.error(f"SessionManager: Failed to clear data for {workspace_id}: {e}")
            return False

    def list_saved_workspaces(self) -> list[str]:
        """List workspaces with saved data."""
        workspaces = set()
        for file_path in self._session_dir.glob("*_layout.json"):
            workspace_id = file_path.stem.replace("_layout", "")
            workspaces.add(workspace_id)
        return sorted(workspaces)