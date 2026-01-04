from flask import Flask
# wsgi  application instance
app = Flask(__name__)
@app.route('/')  #decorator to define route
def welcome():
    return 'Welcome to the Flask Application! here we go!'

@app.route('/members')
def members():
    return 'Welcome to the members page!'


if __name__ == '__main__': 
    app.run(debug=True)