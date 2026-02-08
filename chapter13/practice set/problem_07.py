#  Explore the ‘Flask’ module and create a web server using Flask & Python. 

'''NOTE
use this site to explore more about flask 
https://flask.palletsprojects.com/en/stable/quickstart/#a-minimal-application'''

from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>"

app.run() # click alt+run, it will open the basic web page of Hello World!