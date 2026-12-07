from flask import Flask

app=Flask(__name__)

@app.route("/")
def home():
    return "Welcome!\n This is you're Home!"
@app.route("/user/<name>/<int:id_user>")
def user(name,id_user):
    return f"Welcome!\n This is you're Home {name} ({id_user})!"
if __name__=="__main__":
    app.run(debug=True)