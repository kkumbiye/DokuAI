"""
Assistant Panel

AI-powered assistant for natural language queries and actions.
"""

from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.list import MDList, MDListItem, MDListItemHeadlineText, MDListItemSupportingText
from kivymd.uix.textfield import MDTextField
from kivymd.uix.scrollview import MDScrollView
from kivymd.uix.button import MDButton, MDButtonText
from kivy.properties import ObjectProperty
from kivy.metrics import dp
from kivy import Logger
from typing import List, Dict, Any


class AssistantPanel(MDBoxLayout):
    """
    AI Assistant panel.

    Provides natural language interface for queries, actions, and help.
    Accessible via robot icon in top bar.
    """

    shell = ObjectProperty(None)

    def __init__(self, shell, **kwargs):
        super().__init__(**kwargs)
        self.shell = shell
        self.orientation = "vertical"
        self.size_hint = (None, None)
        self.size = (dp(450), dp(600))
        self.pos_hint = {"right": 1, "top": 1}
        self.opacity = 0
        self._is_open = False

        # Conversation history
        self._messages: List[Dict[str, Any]] = []

        self._build_ui()
        self._add_welcome_message()

        Logger.debug("AssistantPanel: Initialized")

    def _build_ui(self) -> None:
        """Build the assistant panel UI."""
        # Header
        header = MDBoxLayout(orientation="horizontal", size_hint_y=None, height=dp(56), padding=dp(16))
        header.add_widget(MDListItemHeadlineText(text="Doku Assistant"))
        header.add_widget(MDButton(
            MDButtonText(text="Close"),
            on_release=lambda x: self.close(),
        ))
        self.add_widget(header)

        # Conversation area
        self.messages_list = MDList()
        messages_scroll = MDScrollView()
        messages_scroll.add_widget(self.messages_list)
        self.add_widget(messages_scroll)

        # Input area
        input_layout = MDBoxLayout(orientation="horizontal", size_hint_y=None, height=dp(60), padding=dp(8), spacing=dp(8))

        self.input_field = MDTextField(
            hint_text="Ask me anything...",
            mode="outlined",
            multiline=False,
        )
        self.input_field.bind(on_text_validate=self._on_send)
        input_layout.add_widget(self.input_field)

        send_button = MDButton(
            MDButtonText(text="Send"),
            on_release=lambda x: self._on_send(None),
        )
        input_layout.add_widget(send_button)

        self.add_widget(input_layout)

    def _add_welcome_message(self) -> None:
        """Add welcome message to conversation."""
        self._add_message(
            role="assistant",
            content="Hello! I'm your Doku AI assistant. How can I help you today?",
            suggestions=[
                "Show me today's sales",
                "Create a new customer",
                "Check low stock items",
                "Generate a report",
            ],
        )

    def _add_message(self, role: str, content: str, suggestions: List[str] = None) -> None:
        """Add a message to the conversation."""
        msg = {
            "role": role,
            "content": content,
            "suggestions": suggestions or [],
        }
        self._messages.append(msg)
        self._render_message(msg)

    def _render_message(self, msg: Dict[str, Any]) -> None:
        """Render a single message in the list."""
        if msg["role"] == "user":
            item = MDListItem(
                MDListItemHeadlineText(text="You"),
                MDListItemSupportingText(text=msg["content"]),
            )
            # Align to right for user messages
            item.halign = "right"
        else:
            item = MDListItem(
                MDListItemHeadlineText(text="Assistant"),
                MDListItemSupportingText(text=msg["content"]),
            )

        self.messages_list.add_widget(item)

        # Add suggestion chips if any
        if msg.get("suggestions"):
            for suggestion in msg["suggestions"]:
                chip = MDButton(
                    MDButtonText(text=suggestion),
                    on_release=lambda x, s=suggestion: self._on_suggestion_click(s),
                    style="outlined",
                )
                self.messages_list.add_widget(chip)

        # Scroll to bottom
        # TODO: Implement auto-scroll

    def _on_send(self, instance) -> None:
        """Handle send message."""
        text = self.input_field.text.strip()
        if not text:
            return

        self.input_field.text = ""
        self._add_message("user", text)
        self._process_query(text)

    def _on_suggestion_click(self, suggestion: str) -> None:
        """Handle suggestion chip click."""
        self._add_message("user", suggestion)
        self._process_query(suggestion)

    def _process_query(self, query: str) -> None:
        """Process user query and generate response."""
        # TODO: Integrate with actual AI/LLM backend
        # For now, provide mock responses based on keywords

        query_lower = query.lower()

        if "sale" in query_lower or "sales" in query_lower:
            response = "I found 12 sales today totaling $15,432.10. Would you like me to show you the details?"
            suggestions = ["Show today's sales details", "Show this week's sales", "Export sales report"]
        elif "customer" in query_lower:
            response = "I can help you manage customers. What would you like to do?"
            suggestions = ["Create new customer", "Search customers", "View customer list", "Import customers"]
        elif "stock" in query_lower or "inventory" in query_lower:
            response = "There are 5 products below reorder level. The most critical is 'Widget A' with only 3 units left."
            suggestions = ["Show low stock items", "Create purchase order", "View all inventory", "Adjust stock"]
        elif "report" in query_lower:
            response = "I can generate various reports. What type of report do you need?"
            suggestions = ["Daily sales report", "Inventory valuation", "Customer aging", "Supplier performance"]
        elif "help" in query_lower or "what can you do" in query_lower:
            response = "I can help you with sales, customers, inventory, reports, and more. Just ask me naturally!"
            suggestions = ["Show today's sales", "Create a customer", "Check stock", "Generate report"]
        else:
            response = f"I'm not sure how to help with '{query}'. Try asking about sales, customers, inventory, or reports."
            suggestions = ["Show today's sales", "Create a customer", "Check stock", "Generate report"]

        self._add_message("assistant", response, suggestions)

    def open(self) -> None:
        """Open the assistant panel."""
        if not self._is_open:
            self._is_open = True
            self.opacity = 1
            self.input_field.focus = True
            Logger.debug("AssistantPanel: Opened")

    def close(self) -> None:
        """Close the assistant panel."""
        if self._is_open:
            self._is_open = False
            self.opacity = 0
            Logger.debug("AssistantPanel: Closed")

    def toggle(self) -> None:
        """Toggle the assistant panel."""
        if self._is_open:
            self.close()
        else:
            self.open()