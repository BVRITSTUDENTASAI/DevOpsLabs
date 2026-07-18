from flask import Flask, render_template, request
import requests

app = Flask(__name__)

users = []

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/register', methods=['POST'])
def register():

    name = request.form.get('name', '').strip()
    email = request.form.get('email', '').strip()
    event = request.form.get('event', '').strip()

    # Empty field validation
    if name == "" or email == "" or event == "":
        print("ERROR: All fields are required!")
        return """
        <h2 style='color:red;'>Registration Failed!</h2>
        <p>All fields are required.</p>
        <a href="/">Go Back</a>
        """

    # Email validation
    if "@" not in email or "." not in email:
        print("ERROR: Invalid Email Address!")
        return """
        <h2 style='color:red;'>Registration Failed!</h2>
        <p>Invalid Email Address.</p>
        <a href="/">Go Back</a>
        """

    user = {
        "name": name,
        "email": email,
        "event": event
    }

    users.append(user)

    print("\n===== USER REGISTERED 24WH1A05BE =====")
    print("Name :", name)
    print("Email:", email)
    print("Event:", event)
    print("===========================\n")

    try:
        requests.post("http://127.0.0.1:5001/notify", json=user)
        print("Notification Sent Successfully")
    except Exception:
        print("Notification Service is not running!")

    return f"""
    <h2 style='color:green;'>Registration Successful!</h2>
    <p>Thank you, <b>{name}</b>, for registering for <b>{event}</b>.</p>
    <a href="/">Register Another User</a>
    """

if __name__ == '__main__':
    app.run(debug=True, port=5000)

