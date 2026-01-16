from flask import Flask,render_template,redirect,request,url_for,flash
from flask.globals import request,session
from flask_sqlalchemy import SQLAlchemy

local_server=True
app= Flask(__name__)
app.secret_key=""

#database configuration
app.config["SQLALCHEMY_DATABASE_URI"]= 'mysql://root:@localhost/crudflask'

db=SQLAlchemy(app)

class Products(db.Model):
    product_id=db.Column(db.Integer,primary_key=True)
    productname=db.Column(db.String(100))
    productdescription=db.Column(db.String  (200))
    Rating=db.Column(db.Integer)
    Stocks=db.Column(db.Integer)
    Price=db.Column(db.Integer)
    
    #Read operation:
@app.route("/")
def home():
      products=Products.query.all()
     
      return render_template("index.html",products=products) 
  
  #read operation ends:
    
#CRUD(CREATE,READ,UPDATE,DELETE)

#create or insert operation:

@app.route("/create",methods=['GET','POST'])
def create():
    if request.method=="POST":
        productname=request.form.get('productname')
        productdescription=request.form.get('productdescription')
        Rating=request.form.get('Rating')
        Stocks=request.form.get('Stocks')
        Price=request.form.get('Price')
        
    

        query=Products(productname=productname,productdescription=productdescription,Rating=Rating,Stocks=Stocks,Price=Price)
        db.session.add(query)
        db.session.commit()
        flash("Product is added","success")
        return redirect(url_for('home'))
    
#create operation ends:

#Update operation: edit=update 
@app.route('/edit/<int:id>',methods=['GET','POST'])
def edit(id):
    product=Products.query.filter_by(product_id=id).first()
    if request.method=="POST":
        query=Products.query.get(id)
        query.productname=request.form.get('productname')
        query.productdescription=request.form.get('productdescription')
        query.Rating=request.form.get('Rating')
        query.Stocks=request.form.get('Stocks')
        query.Price=request.form.get('Price')
        
        db.session.commit()
        flash("Product is updated","success")
        return redirect(url_for('home'))
        
    return render_template('edit.html',product=product)

#UPDATE operation ends:

#DELETE operation:

@app.route('/delete/<int:id>',methods=['GET'])
def delete(id):
    product = Products.query.get(id)
    db.session.delete(product)
    db.session.commit()
    flash("Product is deleted","danger")
    return redirect(url_for('home'))
    

#DELETE operation ENDS:
    
   