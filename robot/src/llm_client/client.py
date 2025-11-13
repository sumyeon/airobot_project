import requests

class LLMClient:
    def __init__(self, llm_server_url):
        self.llm_server_url = llm_server_url

    def send_command(self, command):
        response = requests.post(self.llm_server_url, json={'command': command})
        return response.json()

    def get_robot_command(self, natural_language_command):
        # In a real implementation, this would send the command to the LLM
        # and parse the response. For now, we'll use a simple hardcoded mapping.
        if "forward" in natural_language_command:
            return "forward"
        elif "backward" in natural_language_command:
            return "backward"
        elif "left" in natural_language_command:
            return "left"
        elif "right" in natural_language_command:
            return "right"
        else:
            return None
