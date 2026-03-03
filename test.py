from flask import Flask, request, redirect, url_for, render_template
from flask_cors import CORS

app = Flask(__name__)
CORS(app)


@app.route('/')
def home():
    return redirect(url_for('login'))


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        # return f'Hello {username}，<a href="/logout">登出</a>'
        return redirect(url_for('dashboard', username=username))
    return render_template('test.html')


@app.route('/dashboard/<username>')
def dashboard(username):
    return f'Hello {username}，<a href="/logout">登出</a>'


@app.route('/test')
def test():
    return redirect(url_for('dashboard', username="test"))


@app.route('/logout')
def logout():
    return "logout"


if __name__ == "__main__":
    port = 8080
    import webbrowser
    webbrowser.open(f'http://localhost:{str(port)}')
    app.run(debug=True, port=port)
