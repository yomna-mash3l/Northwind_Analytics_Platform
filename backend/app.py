
from flask import Flask
from flask_cors import CORS
from routes.orders import orders_bp
from routes.executive import executive_bp
from routes.sales import sales_bp
from routes.products import products_bp
from routes.customers import customers_bp
from routes.operations import operations_bp
from routes.suppliers import suppliers_bp

app = Flask(__name__)
CORS(app, origins=["http://127.0.0.1:5500"])

app.register_blueprint(
    orders_bp,
    url_prefix="/api/orders"
)
app.register_blueprint(
    executive_bp,
    url_prefix="/api/executive"
)
app.register_blueprint(
    sales_bp,
    url_prefix="/api/sales"
)
app.register_blueprint(
    products_bp,
    url_prefix="/api/products"
)
app.register_blueprint(
    customers_bp,
      url_prefix="/api/customers"
)
app.register_blueprint(
    operations_bp,
      url_prefix="/api/operations"
)
app.register_blueprint(
    suppliers_bp,
      url_prefix="/api/suppliers"
)


@app.route("/")
def home():
    return "Northwind Analytics Platform API is running!"


if __name__ == "__main__":
    app.run(debug=True)
