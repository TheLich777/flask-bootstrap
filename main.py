from flask import Flask , render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.config['SECRET_KEY'] = b'secret_key'
cars=[
    {'id': 1, 'brand': 'Toyota', 'model': 'Camry', 'year': 2020, 'price': 240000},
    {'id': 2, 'brand': 'Honda', 'model': 'Accord', 'year': 2019, 'price': 220000},
    {'id': 3, 'brand': 'Ford', 'model': 'Mustang', 'year': 2021, 'price': 550000}
]


@app.route('/')
def index():
    return render_template('index.html', title='Home Page')
@app.route('/cars', methods=['GET', 'POST'])
def car_list():
    if request.method == 'POST':
        brand = request.form.get('brand', '').strip()  
        filtered_cars = [car for car in cars if brand.lower() in car['brand'].lower()]
        return render_template('cars/cars.html', title='Car List', cars=filtered_cars)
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
        flash('New car added successfully!', 'success')
        return redirect(url_for('car_list'))

    return render_template('cars/new_car.html', title='New Car')

@app.route('/car/<int:car_id>/delete', methods=['POST'])
def delete_car(car_id):
    for car in cars:
        if car['id'] == car_id:
            cars.remove(car)
            flash('Car deleted successfully!', 'success')
            break
    return redirect(url_for('car_list'))
@app.route('/car/<int:car_id>/edit', methods=['GET', 'POST'])
def edit_car(car_id):
    car = next((car for car in cars if car['id'] == car_id), None)
    if not car:
        flash('Car not found!', 'danger')
        return redirect(url_for('car_list'))

    if request.method == 'POST':
        car['brand'] = request.form['brand']
        car['model'] = request.form['model']
        car['year'] = int(request.form['year'])
        car['price'] = int(request.form['price'])

        flash('Car updated successfully!', 'success')
        return redirect(url_for('car_list'))

    return render_template('cars/edit_car.html', title='Edit Car', car=car)
