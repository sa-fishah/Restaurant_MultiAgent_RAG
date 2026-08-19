class ConversationHistory:

    def __init__(self, max_messages=10):
        self.history = []
        self.max_messages = max_messages

    def add_user_message(self, message):

        self.history.append(
            {
                "role": "user",
                "content": message
            }
        )

        self._trim_history()

    def add_assistant_message(self, message):

        self.history.append(
            {
                "role": "assistant",
                "content": message
            }
        )

        self._trim_history()

    def get_history(self):

        if not self.history:
            return "No previous conversation."

        conversation = ""

        for message in self.history:

            role = message["role"].capitalize()

            conversation += f"{role}: {message['content']}\n"

        return conversation

    def clear(self):
        self.history.clear()

    def _trim_history(self):

        if len(self.history) > self.max_messages:
            self.history = self.history[-self.max_messages:]