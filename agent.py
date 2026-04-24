import ollama
from memory.history import History

class Agent:
    def __init__(self, model="llama3.2:3b"):
        self.model = model
        self.history = History()

    def chat(self, user_input):
        self.history.add_user(user_input)

        response = ollama.chat(
            model=self.model,
            messages=self.history.get_messages()
        )

        reply = response["message"]["content"]
        self.history.add_assistant(reply)
        return reply

    def reset(self):
        self.history.clear()
