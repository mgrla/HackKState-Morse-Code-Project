#Imports Flask
from flask import Flask
from flask import render_template
from flask import request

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

# opens the translate.html when clicked
@app.route('/translate', methods=['GET', 'POST']) #this line only is AI / I didnt know i had to use methods=['GET', 'POST'] to get the form data from the html page
def translate():
    direction = request.form.get('direction')
    if direction == 'english':
        return render_template('translate.html', direction='english')
    elif direction == 'morse':
        return render_template('translate.html', direction='morse')
    return render_template('translate.html', direction=None)

if __name__ == '__main__':
    app.run(debug=True)