from flask import Flask, render_template

app = Flask(__name__)

games = [
    {'id': 1, 'name': 'Squad', 'genre': 'шутер'},
    {'id': 2, 'name': 'Minecraft', 'genre': 'песочница'},
    {'id': 3, 'name': 'Dota 2', 'genre': 'moba'},
]


@app.route('/')
def home():
    return 'Hello'


@app.route('/games')
def index():
    return render_template('index.html', games=games)


if __name__ == '__main__':
    app.run(debug=True)