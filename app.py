#Imports Flask
from flask import Flask

#Creates Flask Application / the web application
app = Flask(__name__)
# Defines route / connect url to function
@app.route('/')
# home function
def home():
    return "Welcome to MorseCat!"
if __name__ == '__main__':
    app.run(debug=True)