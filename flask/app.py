from flask import Flask

'''
It creates an instance of the Flask class,
which is the WSGI application.
'''
#WSGI Application
app = Flask(__name__)

@app.route("/")
def welcome():
    return "Wecome to Flask!"

if __name__ == '__main__':
    app.run(debug=True)