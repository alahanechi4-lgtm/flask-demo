from flask import Flask
app = Flask(__name__)

@app.get("/")
def home():
    return "<h1>Hello from my private PaaS!</h1>"
