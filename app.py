from flask import Flask,request,render_template,url_for,redirect
from flask_sqlalchemy import SQLAlchemy
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://root:root@localhost/customers'
db = SQLAlchemy(app)
class Customer(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50))
    email = db.Column(db.String(50),unique=True)
    address = db.Column(db.String(200))
    def __init__(self,name,email,address):
        self.name = name 
        self.email = email
        self.address = address
with app.app_context():
   
    db.create_all()
   
@app.route('/add',methods=['POST','GET'])
def add_customer():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        address = request.form['address']
        cust = Customer(name,email,address)
        db.session.add(cust)
        db.session.commit()
        return redirect(url_for('getall'))
    return render_template('customer.html')
@app.route('/all')
def getall():
    cust = Customer.query.all()
    return render_template('customerlist.html',cust=cust)
@app.route('/update/<int:id>',methods=['POST','GET'])
def update_customer(id):
    cust = Customer.query.get(id)
    if request.method == 'POST':
        cust.name = request.form['name']
        cust.email = request.form['email']
        cust.address = request.form['address']
        db.session.commit()
        return redirect(url_for('getall'))
    return render_template('update.html',cust=cust)
@app.route('/delete/<int:id>')
def delete_customer(id):
    cust = Customer.query.get(id)
    db.session.delete(cust)
    db.session.commit()
    return redirect(url_for('getall'))

    

if __name__ == '__main__':
    app.run(debug=True)