from flask import Flask, render_template, request, redirect
from database import init_db
from models import insert_url, get_url
from utils import generate_short_code

app = Flask(__name__)

# Initialize DB
init_db()

@app.route('/', methods=['GET', 'POST'])
def index():
    short_url = None

    if request.method == 'POST':
        original_url = request.form['url']
        short_code = generate_short_code()

        insert_url(original_url, short_code)
        short_url = request.host_url + short_code

    return render_template('index.html', short_url=short_url)

@app.route('/<short_code>')
def redirect_url(short_code):
    url = get_url(short_code)

    if url:
        return redirect(url['original_url'])
    return "URL not found!", 404

if __name__ == '__main__':
    app.run(debug=True)