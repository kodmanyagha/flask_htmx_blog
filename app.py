from flask import Flask, request, url_for, render_template
from werkzeug.utils import redirect

app = Flask(__name__)


@app.route('/')
def index():
    return 'Hello World'


@app.route('/greetings/<name>')
def greetings(name):
    return "Hello %s!" % name


@app.route('/login', methods=['POST', 'GET'])
def login():
    if request.method == 'POST':
        user = request.form['name']
        return redirect(url_for('greetings', name=user))
    else:
        user = request.args.get('name')
        return redirect(url_for('greetings', name=user))


@app.route('/login-form', methods=['GET'])
def login_form():
    return render_template('login_form.html')


if __name__ == '__main__':
    app.run(debug=True)
