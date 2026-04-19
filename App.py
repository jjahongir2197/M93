from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/juft", methods=["GET", "POST"])
def juft():
    if request.method == "POST":
        number = int(request.form["number"])

        if number % 2 == 0:
            msg = "Juft son"
        else:
            msg = "Toq son"

        return render_template("result5.html", msg=msg)

    return render_template("index5.html")

if __name__ == "__main__":
    app.run(debug=True)
