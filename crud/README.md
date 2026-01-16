##### **Product Store – Flask CRUD Application:**



A simple Product Store CRUD web application built using Flask and SQLAlchemy.

This project allows users to add, view, update, and delete products, demonstrating core Flask backend concepts such as routing, template rendering, and basic database operations.

#### 

##### **Features:**



* Add new products
* View all products
* Update product details
* Delete products
* SQLAlchemy database integration
* Clean and simple user interface

##### 

##### **Tech Stack:**



* Backend: Python, Flask
* Frontend: Bootstrap
* Database: SQLAlchemy
* Version Control: Git, GitHub

##### 

##### **Project Structure:**



product-store-flask/

│── app.py

│── requirements.txt

│── templates/

│   ├── index.html

│   ├── add\_product.html

│   ├── edit\_product.html

│── README.md



##### **Installation \& Run Locally:**



**1. Clone the repository**



&nbsp;  git clone 

&nbsp;  https://github.com/your-username

&nbsp;   /product-store-flask.git

&nbsp;  cd product-store-flask



**2. Create and activate virtual environment**

&nbsp;  

&nbsp;  python -m venv myenv

&nbsp;    #source myenv/bin/activate     

&nbsp;    # Windows: myenv\\Scripts\\activate



**3. Install dependencies**

&nbsp;  

&nbsp;  pip install -r requirements.txt



**4. MySQL Database Setup:**



&nbsp;  ## MySQL Database Setup (XAMPP)



&nbsp;   1. Open \*\*XAMPP Control Panel\*\*

&nbsp;   2. Start \*\*Apache\*\* and \*\*MySQL\*\*

&nbsp;   3. Open browser and go to:

&nbsp;        **http://localhost/phpmyadmin**



**5. Create a database named `products`**



&nbsp;  CREATE TABLE Products (

&nbsp;   product\_id INT AUTO\_INCREMENT PRIMARY KEY,

&nbsp;   productname VARCHAR(100) NOT NULL,

&nbsp;   productdescription VARCHAR(200) NOT NULL,

&nbsp;   Rating INT

&nbsp;   Stocks INT

&nbsp;   Price  INT

&nbsp;     );



  **Flask MySQL Configuration (XAMPP)**



&nbsp;  app.config\['MYSQL\_HOST'] = 'localhost'

&nbsp;  app.config\['MYSQL\_DB'] = 'products'





**6. Run the application**



&nbsp;  python app.py



&nbsp;  Open your browser and go to:



      **http://127.0.0.1:5000/**





**| Operation | Route          | Description**       |

| --------- | -------------- | ----------------- |

| Create    | `/add`         | Add a new product |

| Read      | `/`            | View all products |

| Update    | `/edit/<id>`   | Edit product      |

| Delete    | `/delete/<id>` | Delete product    |



##### **Learning Outcomes:**



1. Flask application setup
2. CRUD operations in Flask
3. Template rendering with Jinja2
4. Handling form data

##### 

##### **Author**



**Ammar Khan**

Python Developer

GitHub: https://github.com/Ammar-Dev74







