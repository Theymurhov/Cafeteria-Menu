import sqlite3

connection = sqlite3.connect("cafeteria.db")
cursor = connection.cursor()

foods = [
    (
        "Cheeseburger",
        8.50,
        "Burger",
        "https://images.unsplash.com/photo-1568901346375-23c9450c58cd",
        "Juicy beef burger with cheddar cheese, lettuce and tomato."
    ),
    (
        "Double Burger",
        10.50,
        "Burger",
        "https://images.unsplash.com/photo-1550547660-d9450f859349",
        "Double beef patties with melted cheese and crispy onions."
    ),
    (
        "Pepperoni Pizza",
        12.00,
        "Pizza",
        "https://images.unsplash.com/photo-1513104890138-7c749659a591",
        "Classic pepperoni pizza with mozzarella cheese."
    ),
    (
        "Margherita Pizza",
        11.00,
        "Pizza",
        "https://images.unsplash.com/photo-1604382355076-af4b0eb60143",
        "Fresh mozzarella, tomato sauce and basil."
    ),
    (
        "Caesar Salad",
        7.50,
        "Salad",
        "https://images.unsplash.com/photo-1546793665-c74683f339c1",
        "Fresh lettuce with parmesan cheese and Caesar dressing."
    ),
    (
        "Greek Salad",
        7.00,
        "Salad",
        "https://images.unsplash.com/photo-1512621776951-a57141f2eefd",
        "Fresh vegetables, feta cheese and olives."
    ),
    (
        "French Fries",
        4.00,
        "Snack",
        "https://images.unsplash.com/photo-1573080496219-bb080dd4f877",
        "Crispy golden french fries."
    ),
    (
        "Club Sandwich",
        9.00,
        "Sandwich",
        "https://images.unsplash.com/photo-1528735602780-2552fd46c7af",
        "Triple layered sandwich with chicken, cheese and vegetables."
    ),
    (
        "Orange Juice",
        3.50,
        "Drink",
        "https://images.unsplash.com/photo-1600271886742-f049cd451bba",
        "Freshly squeezed orange juice."
    ),
    (
        "Chocolate Cake",
        5.50,
        "Dessert",
        "https://images.unsplash.com/photo-1578985545062-69928b1d9587",
        "Rich chocolate cake with creamy frosting."
    )
]

cursor.executemany("""
INSERT INTO foods(name, price, category, image, description)
VALUES (?, ?, ?, ?, ?)
""", foods)

connection.commit()
connection.close()

print("Demo products added successfully!")