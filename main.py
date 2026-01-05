from flask import Flask , render_template, request, redirect, url_for

app = Flask(__name__)

cars=[
    {'id': 1, 'brand': 'Toyota', 'model': 'Camry', 'year': 2020, 'price': 240000},
    {'id': 2, 'brand': 'Honda', 'model': 'Accord', 'year': 2019, 'price': 220000},
    {'id': 3, 'brand': 'Ford', 'model': 'Mustang', 'year': 2021, 'price': 550000}
]


@app.route('/')
def index():
    return render_template('index.html', title='Home Page')
@app.route('/cars')
def car_list():
    return render_template('cars/cars.html', title='Car List', cars=cars)
@app.route('/cars/new', methods=['GET', 'POST'])
def new_car():
    if request.method == 'POST':
        brand = request.form['brand']
        model = request.form['model']
        year = int(request.form['year'])
        price = int(request.form['price'])

        cars.append({
            'id': len(cars) + 1,
            'brand': brand,
            'model': model,
            'year': year,
            'price': price
        })
        return redirect(url_for('car_list'))

    return render_template('cars/new_car.html', title='New Car')
