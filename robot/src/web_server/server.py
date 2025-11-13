from flask import Flask, request
from robot.src.robot_control.robot import Robot

app = Flask(__name__)
robot = Robot()

@app.route('/command', methods=['POST'])
def command():
    data = request.get_json()
    action = data.get('action')

    if action == 'forward':
        robot.forward()
    elif action == 'backward':
        robot.backward()
    elif action == 'left':
        robot.left()
    elif action == 'right':
        robot.right()
    else:
        return 'Invalid action', 400

    return 'Command executed', 200

if __name__ == '__main__':
    app.run(debug=True)
