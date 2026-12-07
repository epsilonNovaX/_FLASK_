from flask import Flask

app=Flask(__name__)

@app.route("/")
def home():
    return "Welcome!\n This is you're Home!"

if __name__=="__main__":
    app.run(debug=True)