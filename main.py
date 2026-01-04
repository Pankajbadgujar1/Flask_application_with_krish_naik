## How to integrate  HTML With FLASK
## HTTP verbs - GET and POST

from flask import Flask, render_template, request
# wsgi  application instance
app = Flask(__name__)
@app.route('/')  #decorator to define route
def welcome():
    #return 'Welcome to the Flask Application! here we go!'
    return render_template('index.html')
@app.route('/members')
def members():
    return 'Welcome to the members page!'


## Build Url Dynamically
from flask import url_for, redirect
@app.route('/success/<float:score>')
def success(score):
    res = ''  
    if score >= 35:
        res = 'success'
    else:
        res= 'fail'
    
    #return f"the person has passed with score {score}"
    return render_template('result.html', result=res, score=score)


@app.route('/fail/<float:score>')
def fail(score):
    return f"the person has failed with score {score}"

### Result Checker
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

### Result checker with submit HTML Template
@app.route('/submit', methods=['GET', 'POST'])
def submit():
    if request.method == "POST":
        def to_float(val):
            try:
                return float(val)
            except (TypeError, ValueError):
                return 0.0

        science = to_float(request.form.get('Science', '').strip())
        maths = to_float(request.form.get('Maths', '').strip())
        C = to_float(request.form.get('C', '').strip())
        DSA = to_float(request.form.get('DSA', '').strip())

        total_score = (science + maths + C + DSA) / 4
        res = 'success' if total_score >= 35 else 'fail'

        return render_template('result.html', score=total_score, res=res)

    return render_template('submit.html')


if __name__ == '__main__': 
    app.run(debug=True) 