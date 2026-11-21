
from flask import Flask, render_template, request
from plyer import notification
from scraper import get_product_details
from db import get_connection
from apscheduler.schedulers.background import BackgroundScheduler
app = Flask(__name__)

def check_prices():
    print("Automatic price check running...")
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id, product_name, product_url, target_price FROM products WHERE alert_sent = 0"
    )

    products = cursor.fetchall()

    for product in products:

        product_id, product_name, product_url, target_price = product

        try:
            product_title, product_price = get_product_details(product_url)

            if product_price is not None:

                cursor.execute(
                    "UPDATE products SET current_price = %s WHERE id = %s",
                    (product_price, product_id)
                )

                if product_price <= float(target_price):

                    notification.notify(
                        title="Price Drop Alert!",
                        message=f"{product_name}\nCurrent Price: ₹{product_price}",
                        app_name="Price Drop Notifier",
                        timeout=10
                    )

                    cursor.execute(
                        "UPDATE products SET alert_sent = 1 WHERE id = %s",
                        (product_id,)
                    )

                conn.commit()

        except Exception as e:
            print("Price checking error:", e)

    cursor.close()
    conn.close()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/track", methods=["POST"])
def track():

    product_url = request.form.get("product_url")
    target_price = float(request.form.get("target_price"))

    try:
        product_title, product_price = get_product_details(product_url)
        if product_title == "Title not found" or product_price is None:
         return "Unable to fetch product details. Please check the Amazon product URL and try again."

        conn = get_connection()
        cursor = conn.cursor()

        alert_sent = 1 if product_price is not None and product_price <= target_price else 0

        cursor.execute(
            """
            INSERT INTO products
            (product_name, product_url, target_price, current_price, alert_sent)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (product_title, product_url, target_price, product_price, alert_sent)
        )

        conn.commit()

        if product_price is not None and product_price <= target_price:

            message = "Price dropped! Your target price has been reached!"

            notification.notify(
                title="Price Drop Alert!",
                message=f"{product_title}\nCurrent Price: ₹{product_price}",
                app_name="Price Drop Notifier",
                timeout=10
            )

        else:
            message = "Price not dropped yet. Keep tracking!"

        cursor.close()
        conn.close()

        return (
            "Product saved successfully!<br>"
            + "Product Name: " + product_title
            + "<br>Current Price: ₹" + str(product_price)
            + "<br>Target Price: ₹" + str(target_price)
            + "<br><br>" + message
        )

    except Exception as e:
        return "Error: " + str(e)


@app.route("/products")
def products():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM products")
    all_products = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("products.html", products=all_products)


if __name__ == "__main__":

    scheduler = BackgroundScheduler()

    scheduler.add_job(
        func=check_prices,
        trigger="interval",
        minutes=30
    )

    scheduler.start()

    print("Automatic price checking started!")

    app.run(debug=True, use_reloader=False)
