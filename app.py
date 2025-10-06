from flask import Flask, render_template, redirect, url_for, request
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///inventory.db'
app.config['SECRET_KEY'] = 'secretkey123'
db = SQLAlchemy(app)

# ---------- Database Models ----------
class Product(db.Model):
    product_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)

class Location(db.Model):
    location_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)

class ProductMovement(db.Model):
    movement_id = db.Column(db.Integer, primary_key=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    from_location = db.Column(db.Integer, db.ForeignKey('location.location_id'), nullable=True)
    to_location = db.Column(db.Integer, db.ForeignKey('location.location_id'), nullable=True)
    product_id = db.Column(db.Integer, db.ForeignKey('product.product_id'), nullable=False)
    qty = db.Column(db.Integer, nullable=False)

with app.app_context():
    db.create_all()

# ---------- Routes ----------
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/products')
def products():
    products = Product.query.all()
    return render_template('products.html', products=products)

@app.route('/add_product', methods=['POST'])
def add_product():
    name = request.form['name']
    new_product = Product(name=name)
    db.session.add(new_product)
    db.session.commit()
    return redirect(url_for('products'))

@app.route('/locations')
def locations():
    locations = Location.query.all()
    return render_template('locations.html', locations=locations)

@app.route('/add_location', methods=['POST'])
def add_location():
    name = request.form['name']
    new_loc = Location(name=name)
    db.session.add(new_loc)
    db.session.commit()
    return redirect(url_for('locations'))

@app.route('/report')
def report():
    products = Product.query.all()
    locations = Location.query.all()
    report_data = []
    for p in products:
        for l in locations:
            in_qty = db.session.query(db.func.sum(ProductMovement.qty)).filter_by(product_id=p.product_id, to_location=l.location_id).scalar() or 0
            out_qty = db.session.query(db.func.sum(ProductMovement.qty)).filter_by(product_id=p.product_id, from_location=l.location_id).scalar() or 0
            balance = in_qty - out_qty
            if balance != 0:
                report_data.append({'product': p.name, 'location': l.name, 'qty': balance})
    return render_template('report.html', report=report_data)

if __name__ == '__main__':
    app.run(debug=True)
