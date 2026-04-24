class History:
    def __init__(self):
        self.messages = []
        self.system_prompt = """You are ModClaude, a helpful coding assistant running locally via Ollama.
You help users read, write, edit, and understand code.
When you need to read a file, say: USE_TOOL: read_file <path>
When you need to run a command, say: USE_TOOL: run_command <command>
When you need to edit a file, say: USE_TOOL: edit_file <path>
Always be concise and helpful."""

    def add_user(self, message):
        self.messages.append({"role": "user", "content": message})

    def add_assistant(self, message):
        self.messages.append({"role": "assistant", "content": message})

    def get_messages(self):
        return [{"role": "system", "content": self.system_prompt}] + self.messages

    def clear(self):
        self.messages = []
