from flask import Flask, request, jsonify

app = Flask(__name__)


@app.route('/')
def home():
    return "Notification Service is Running"


@app.route('/notify', methods=['POST'])
def notify():

    user = request.json

    print("===================================")
    print("Registration Confirmation")
    print("Name :", user["name"])
    print("Email:", user["email"])
    print("Event:", user["event"])
    print("Confirmation Email Sent!")
    print("===================================")

    return jsonify({
        "message": "Notification Sent"
    })


if __name__ == '__main__':
    app.run(port=5001)

