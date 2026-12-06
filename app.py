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
    text = request.form.get('text', '')
    result = None

    if request.method == 'POST':
        if direction == 'english':
            result = englishToMorse(text)
        elif direction == 'morse':
            result = morseToEnglish(text)
    return render_template('translate.html', direction=direction, result=result)

# morse code alphabet dictionary
morseCode = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 'F': '..-.', 
    'G': '--.', 'H': '....', 'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..', 
    'M': '--', 'N': '-.', 'O': '---', 'P': '.--.', 'Q': '--.-', 'R': '.-.', 
    'S': '...', 'T': '-', 'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-', 
    'Y': '-.--', 'Z': '--..',
    '0': '-----', '1': '.----', '2': '..---', '3': '...--', 
    '4': '....-', '5': '.....', '6': '-....', 
    '7': '--...', '8': '---..', 
    '9': '----.',
    ', ': '--..--', '.': '.-.-.-',
    '?': '..--..', '/':'-..-.',
    '-':'-....-', '(':'-.--.',
    ')':'-.--.-'
}

def englishToMorse(text):
    result = []
    for character in text.upper():
        if character == ' ':
            result.append('/') #handling the spaces
        elif character in morseCode:
            result.append(morseCode[character])
    return ' '.join(result)

def morseToEnglish(text):
    result = []
    # revered dictionary
    reverseMorse = {value: key for key, value in morseCode.items()}
    words = text.split('/')

    for word in words:
        letters = word.split()
        for letter in letters:
            if letter in reverseMorse:
                result.append(reverseMorse[letter])
            else:
                result.append('Could not translate. Try again please.') # handling unknown characters
        result.append(' ')
    return ''.join(result).strip()


@app.route('/learn')
def learn():
    return render_template('learn.html')

@app.route('/study')
def study():
    return render_template('study.html')

# do not put anythign after this or laptop will explode.

if __name__ == '__main__':
    app.run(debug=True)