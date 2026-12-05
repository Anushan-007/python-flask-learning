from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def navigateHomePage():
    return render_template("home.html")

@app.route("/contact")
def navigateContactPage():
    return render_template("contact.html")

@app.route("/products")
def navigateProductsPage():
    return render_template("products.html")

if __name__ == "__main__":
    app.run(debug=True)
