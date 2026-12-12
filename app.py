from flask import Flask
app=Flask(__name__)

@app.route("/")
def welcome():
    return "<p>Hi, Welcome to Flask</p>"

@app.route("/greet")
def greeting():
    return "<p>Hi, This is Tanshi Sharma.</p>"

@app.route("/food")
def food():
    return "<p>My favourite food is pizza.</p>"

if __name__=="__main__":
    app.run(debug=True)