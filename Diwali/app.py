from flask import Flask, render_template

app = Flask(__name__)

PAGES = {
    '/': 'index.html',
    '/about': 'About.html',
    '/history': 'History.html',
    '/me': 'Me.html',
    '/north': 'north.html',
    '/south': 'south.html',
    '/other': 'other.html'
}

def make_view(template):
    def view():
        return render_template(template)
    return view


for route, tpl in PAGES.items():
    endpoint = 'home' if route == '/' else route.strip('/').replace('-', '_')
    app.add_url_rule(route, endpoint, make_view(tpl))


@app.errorhandler(404)
def page_not_found(e):
    try:
        return render_template('other.html'), 404
    except Exception:
        return '404 - Not Found', 404


if __name__ == '__main__':
    app.run(debug=True)
app = Flask(__name__)
def home():
    return render_template('index.html')
def me():
    return render_template('Me.html')
def login():
    return render_template('login.html')
def history():
    return render_template('history.html')
def north():
    return render_template('north.html')
def south():
    return render_template('south.html')
def other():
    return render_template('other.html')
if __name__ == '__main__':
    app.run(debug=True)