from flask import Flask,jsonify,request
app=Flask(__name__)

@app.route("/")
def welcome():
    return "<p>Hi, Welcome!</p>"

@app.route("/odd-even/<int:number>")
def odd_even(number):
    if number%2==0:
        result="Even"
    else:
        result="Odd"
    return jsonify(
        {
            "Number":number,
            "Odd or Even":result,
            "Server Ip":request.host.split(":")[0]
        }
    )

if __name__=="__main__":
    app.run(debug=True)