import json
from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    with open('categories.json', 'r', encoding='utf-8') as f:
        categories = json.load(f)
    return render_template('index.html', categories=categories)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/products')
def products():
    return render_template('products.html')

@app.route('/infrastructure')
def infrastructure():
    return render_template('infrastructure.html')

@app.route('/certifications')
def certifications():
    return render_template('certifications.html')

if __name__ == '__main__':
    app.run(debug=True, port=5000)
