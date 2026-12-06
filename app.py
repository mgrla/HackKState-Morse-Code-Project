#Imports Flask
from flask import Flask
from flask import render_template

#Creates Flask Application / the web application
app = Flask(__name__)
# Defines route / connect url to function
@app.route('/')

# the render_template function is used to display the html homepage
def home():
    return render_template('index.html')

# opens the create.html when clicked
@app.route('/create')
def create():
    return render_template('create.html')


if __name__ == '__main__':
    app.run(debug=True)