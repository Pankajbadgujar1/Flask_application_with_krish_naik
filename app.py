from flask import Flask
# wsgi  application instance
app = Flask(__name__)
@app.route('/')  #decorator to define route
def welcome():
    return 'Welcome to the Flask Application! here we go!'

@app.route('/members')
def members():
    return 'Welcome to the members page!'


## Build Url Dynamically
from flask import url_for, redirect
@app.route('/success/<float:score>')
def success(score):
    return f"the person has passed with score {score}"


@app.route('/fail/<float:score>')
def fail(score):
    return f"the person has failed with score {score}"

@app.route('/result/<int:marks>')
def result(marks):
    result = ''
    if marks >= 35:
        result = 'success'
    else:
        result = 'fail'
    #return f'The person has {result} with marks {marks}'
    redirect_url = url_for(result, score=marks)
    return redirect(redirect_url)
if __name__ == '__main__': 
    app.run(debug=True) 