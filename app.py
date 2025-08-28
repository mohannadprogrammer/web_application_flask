from flask import Flask 

app = Flask(__name__)

@app.route('/')
def home():
    x= [
        {"name": "Alice", "age": 30},
        {"name": "Bob", "age": 25},
        {"name": "Charlie", "age": 35}
    ]
    return x  

@app.route('/about')
def about():
    return {
        "name": "Flask Application",
        "version": "1.0", 

    }
if __name__ == '__main__':
    app.run(debug=False)
    