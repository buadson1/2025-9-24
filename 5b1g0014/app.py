from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/skills')
def skills():
    return render_template('about.html')

@app.route('/items')
def items():
    return render_template('location.html')

@app.route('/runes')
def runes():
    return render_template('news.html')

if __name__ == '__main__':
    app.run(debug=True)
