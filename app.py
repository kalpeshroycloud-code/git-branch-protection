from flask import Flask, jsonify

app = Flask(__name__)

# Home route
@app.route("/")
def home():
    return "Welcome to My DevOps Application!"

# About route
@app.route("/about")
def about():
    return "This is a sample Flask application running inside Docker."

# Health check route
@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "Flask App",
        "version": "1.0"
    })

# User route
@app.route("/user")
def user():
    return jsonify({
        "name": "Kalpesh",
        "role": "Cloud and DevOps Engineer",
        "skills": ["AWS", "Docker", "Terraform", "Kubernetes"]
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
