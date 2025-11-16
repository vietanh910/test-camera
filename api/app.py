from flask import Flask, render_template
from vercel_wsgi import start_wsgi_server

app = Flask(__name__, template_folder="../templates", static_folder="../static")

@app.route("/")
def index():
    return render_template("index.html")

# Vercel sẽ dùng biến này làm entrypoint
app = start_wsgi_server(app)
