# APIServer
API server if you want to start a venv with a Flask API Server here is a quick start guide

STARTING A API

First, pick or create a folder for your project, for example movies-api.
1. Open a terminal
2. Navigate to where you want the project, then run:
Bash
mkdir movies-api
cd movies-api
Next step will be: creating and activating the virtual environment, but first I want to check:


1. Create a virtual environment
2. Activate it
3. Install Flask
4. Run this inside movies-api:

python3 -m venv venv

After that finishes, activate it:

source venv/bin/activate

Now we’ll install Flask and create the basic app file.
Step 1: install Flask inside the venv
Run:

pip install flask

Wait for it to finish (you should see “Successfully installed … flask …”).
Step 2: create app.py
In the same folder, run:

touch app.py
VS Code open app.py

Then—
Nice 👌 let’s wire up the simplest Flask app so you can run a server again.
In app.py, put this code:  
-----------------------------
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
   return "Hello from your Flask server!"

if __name__ == "__main__":
    app.run(debug=True)

----------------
Save the file.
Back in your terminal (with (venv) still showing), run:
	
python app.py	


You should see something like “* Running on http://127.0.0.1:5000”.
Then in your browser, go to:
http://127.0.0.1:5000/
