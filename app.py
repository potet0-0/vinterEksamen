from flask import Flask, render_template
import mariadb

app = Flask(__name__)
def conn():
    return mariadb.connect(
        user="ansatt",
        password="pizza123",
        host="10.200.1.17", #bytt til IP på rasbperry PI
        port=3306,
        database="pizzabutikk"
    )


@app.route("/")
def meny():
    db = conn()
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT * FROM pizza")
    pizza = cur.fetchall()
    db.close()
    return render_template("meny.html", pizzaliste=pizza) 

@app.route("/pizza")
def index():
    db = conn()
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT * FROM pizza")
    pizza = cur.fetchall()
    db.close()
    return render_template("pizza.html", pizzaliste=pizza) 


@app.route("/orders")
def bestilling():
    db = conn()
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT * FROM bestilling")
    bestilling = cur.fetchall()
    db.close()
    return render_template("orders.html", bestilling=bestilling)


if __name__ == '__main__': 
   #0000 for å tillate andre host til å koble til
   app.run(host='0.0.0.0', debug=True, port=7878)