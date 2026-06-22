##Building URL Dynamically
##Variable Rules
## JInja 2 Template Engine
'''
{{}} expressions to print output in html
{% %} statements for logic like loops and conditionals
{# #} comments

'''

from flask import Flask, render_template, request

'''
It creates an instance of the Flask class,
which is the WSGI application.
'''
#WSGI Application
app = Flask(__name__)

@app.route("/")
def welcome():
    return "<html><H1>Welcome to Flask!</H1></html>"

@app.route("/index", methods=['GET'])
def index():
    return render_template('index.html')

@app.route("/about")
def about():
    return render_template('about.html')

#Variable Rules
@app.route('/success/<int:score>')
def success(score):
    res=""
    if score>=50:
        res="Pass"
    else:
        res="Fail"

    return render_template('results.html', results=res)
    
#Variable Rules
@app.route('/successres/<int:score>')
def successres(score):
    res=""
    if score>=50:
        res="Pass"
    else:
        res="Fail"

    exp={'score':score, "res":res}

    return render_template('result1.html', results=exp)
    
@app.route('/successif/<int:score>')
def successif(score):
    res=""
    return render_template('results.html', results=res)

if __name__ == '__main__':
    app.run(debug=True)
