import threading
import time
import requests
from robot.src.llm_client.client import LLMClient
from robot.src.web_server.server import app

def run_app():
    app.run(port=5001)

if __name__ == '__main__':
    # Start the Flask app in a separate thread
    flask_thread = threading.Thread(target=run_app)
    flask_thread.daemon = True
    flask_thread.start()
    time.sleep(1) # Give the server a moment to start

    # Initialize the LLM client
    llm_client = LLMClient(llm_server_url='http://localhost:5001/command')

    while True:
        command = input("Enter a command for the robot: ")
        if command.lower() == 'exit':
            break

        robot_command = llm_client.get_robot_command(command)

        if robot_command:
            print(f"Sending command to robot: {robot_command}")
            requests.post('http://localhost:5001/command', json={'action': robot_command})
        else:
            print("I don't understand that command.")
