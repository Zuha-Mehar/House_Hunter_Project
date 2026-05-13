from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# ---------------- DATABASE ---------------- #

def create_database():

    conn = sqlite3.connect('database.db')
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS properties(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        city TEXT,
        area TEXT,
        rooms INTEGER,
        bathrooms INTEGER,
        sqft INTEGER,
        furnished TEXT,
        price TEXT,
        image TEXT
    )
    """)

    # Check if database already has data
    cur.execute("SELECT COUNT(*) FROM properties")
    count = cur.fetchone()[0]

    if count == 0:

        sample_properties = [

            ('Luxury Villa','Bangalore','BTM Layout',3,2,2400,'Yes','₹45,000/month','https://images.unsplash.com/photo-1568605114967-8130f3a36994'),

            ('Modern Apartment','Bangalore','Whitefield',2,2,1800,'Yes','₹30,000/month','https://images.unsplash.com/photo-1502672260266-1c1ef2d93688'),

            ('Green Villa','Bangalore','Whitefield',4,3,3500,'Yes','₹95 Lakhs','https://images.unsplash.com/photo-1600047509807-ba8f99d2cdde'),

            ('Royal Mansion','Bangalore','Electronic City',5,5,6000,'Yes','₹3 Crore','https://images.unsplash.com/photo-1600566753190-17f0baa2a6c3'),

            ('Lake View Villa','Bangalore','Hebbal',4,3,3700,'Yes','₹1.5 Crore','https://images.unsplash.com/photo-1600585154340-be6161a56a0c'),

            ('Palm House','Bangalore','Jayanagar',3,2,2300,'Yes','₹60 Lakhs','https://images.unsplash.com/photo-1518780664697-55e3ad937233'),

            ('Elite Residency','Bangalore','Koramangala',3,3,2600,'Yes','₹80 Lakhs','https://images.unsplash.com/photo-1505693416388-ac5ce068fe85'),

            ('Golden Villa','Bangalore','Yelahanka',5,4,4500,'Yes','₹2 Crore','https://images.unsplash.com/photo-1605146769289-440113cc3d00'),

            ('Silver Oak Villa','Bangalore','Sarjapur',5,4,5200,'Yes','₹2.2 Crore','https://images.unsplash.com/photo-1600585154084-4e5fe7c39198'),

            ('Wooden Villa','Bangalore','Marathahalli',4,3,3400,'Yes','₹1.3 Crore','https://images.unsplash.com/photo-1600607687641-2c4f1c2a94f4'),

            ('Urban Nest','Bangalore','HSR Layout',2,2,1500,'Yes','₹35,000/month','https://images.unsplash.com/photo-1600047509782-20d39509f26d'),

            ('Grand Palace Villa','Bangalore','Banashankari',6,5,7000,'Yes','₹4 Crore','https://images.unsplash.com/photo-1600047509807-ba8f99d2cdde'),

            ('Luxury Penthouse','Mumbai','Andheri',4,4,5000,'Yes','₹2.5 Crore','https://images.unsplash.com/photo-1512917774080-9991f1c4c750'),

            ('Sunshine Apartment','Mumbai','Bandra',2,2,1700,'Yes','₹40,000/month','https://images.unsplash.com/photo-1493809842364-78817add7ffb'),

            ('Skyline Residency','Mumbai','Powai',3,3,2800,'Yes','₹1.1 Crore','https://images.unsplash.com/photo-1600607688969-a5bfcd646154')
        ]

        cur.executemany("""
        INSERT INTO properties
        (title, city, area, rooms, bathrooms, sqft, furnished, price, image)
        VALUES(?,?,?,?,?,?,?,?,?)
        """, sample_properties)

    conn.commit()
    conn.close()

create_database()

# ---------------- ROUTES ---------------- #

@app.route('/')
def login():
    return render_template('index.html')

@app.route('/signup')
def signup():
    return render_template('signup.html')

@app.route('/dashboard', methods=['GET', 'POST'])
def dashboard():

    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()

    search = ""

    if request.method == 'POST':

        search = request.form.get('search', '').strip()

        if search:

            query = """
            SELECT * FROM properties
            WHERE city LIKE ?
            OR area LIKE ?
            OR furnished LIKE ?
            OR title LIKE ?
            """

            values = (
                f"%{search}%",
                f"%{search}%",
                f"%{search}%",
                f"%{search}%"
            )

            cur.execute(query, values)

        else:
            cur.execute("SELECT * FROM properties")

    else:
        cur.execute("SELECT * FROM properties")

    properties = cur.fetchall()

    conn.close()

    return render_template(
        'dashboard.html',
        properties=properties,
        search=search
    )

@app.route('/property/<int:id>')
def property_details(id):

    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM properties WHERE id=?",
        (id,)
    )

    property = cur.fetchone()

    conn.close()

    return render_template(
        'property_details.html',
        property=property
    )

if __name__ == '__main__':
    app.run(debug=True)