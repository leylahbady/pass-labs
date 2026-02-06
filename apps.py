from flask import Flask

apps = Flask(__name__)

@apps.route("/")
def home():
    return "Hello, from paas my work session"

if __name__ == "__main__":
    apps.run()