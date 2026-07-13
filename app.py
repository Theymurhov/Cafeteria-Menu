from flask import Flask, render_template,request,redirect,url_for,flash

app = Flask(__name__)
app.secret_key = "smart-campus-secret"

import sqlite3


def get_db_connection():
    connection = sqlite3.connect("cafeteria.db")
    connection.row_factory = sqlite3.Row
    return connection


@app.route("/")
def home():
    connection = get_db_connection()

    cursor = connection.cursor()

    cursor.execute("SELECT * FROM foods")

    foods = cursor.fetchall()

    connection.close()

    return render_template("home.html", foods=foods, active_page="home")




@app.route("/add-product", methods=["GET", "POST"])
def add_product():

    if request.method == "POST":

        name = request.form["name"]
        price = request.form["price"]
        category = request.form["category"]
        image = request.form["image"]
        description = request.form["description"]

        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO foods(name, price, category, image, description)
            VALUES (?, ?, ?, ?, ?)
        """, (name, price, category, image, description))

        connection.commit()
        connection.close()

        flash("Product added successfully!", "success")

        return redirect(url_for("home"))

    return render_template(
        "add_product.html",
        active_page="add"
    )


@app.route("/manage-products")
def manage_products():

    connection = get_db_connection()

    cursor = connection.cursor()

    cursor.execute("SELECT * FROM foods")

    foods = cursor.fetchall()

    connection.close()

    return render_template(
        "manage_products.html",
        foods=foods,
        active_page="manage"
    )


@app.route("/edit-product/<int:id>", methods=["GET", "POST"])
def edit_product(id):

    connection = get_db_connection()
    cursor = connection.cursor()

    if request.method == "POST":

        name = request.form["name"]
        price = request.form["price"]
        category = request.form["category"]
        image = request.form["image"]
        description = request.form["description"]

        cursor.execute("""
            UPDATE foods
            SET
                name = ?,
                price = ?,
                category = ?,
                image = ?,
                description = ?
            WHERE id = ?
        """, (name, price, category, image, description, id))

        connection.commit()
        connection.close()

        flash("Product updated successfully!", "warning")

        return redirect(url_for("manage_products"))

    cursor.execute(
        "SELECT * FROM foods WHERE id = ?",
        (id,)
    )

    food = cursor.fetchone()

    connection.close()

    return render_template(
        "edit_product.html",
        food=food,
        active_page="manage"
    )

@app.route("/delete-product/<int:id>")
def delete_product(id):

    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM foods WHERE id = ?",
        (id,)
    )

    connection.commit()
    connection.close()

    flash("Product deleted successfully!", "danger")

    return redirect(url_for("manage_products"))




if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)