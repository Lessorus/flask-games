from flask import Flask, render_template, request, redirect

app = Flask(__name__)

games = [
    {'id': 1, 'name': 'Squad', 'genre': 'шутер'},
    {'id': 2, 'name': 'Minecraft', 'genre': 'песочница'},
    {'id': 3, 'name': 'Dota 2', 'genre': 'moba'},
]
next_id = 4


def find_game(id):
    for game in games:
        if game['id'] == id:
            return game


@app.route('/')
def home():
    return 'Hello'


@app.route('/games')
def index():
    return render_template('index.html', games=games)


@app.route('/games/new')
def new():
    return render_template('new.html')


@app.route('/games', methods=['POST'])
def create():
    global next_id
    game = {
        'id': next_id,
        'name': request.form['name'],
        'genre': request.form['genre'],
    }
    games.append(game)
    next_id += 1
    return redirect('/games')


@app.route('/games/<int:id>/edit')
def edit(id):
    game = find_game(id)
    return render_template('edit.html', game=game)


@app.route('/games/<int:id>/patch', methods=['POST'])
def update(id):
    game = find_game(id)
    game['name'] = request.form['name']
    game['genre'] = request.form['genre']
    return redirect('/games')


if __name__ == '__main__':
    app.run(debug=True)