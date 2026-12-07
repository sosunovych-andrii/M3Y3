import sqlite3


def main():
    conn = sqlite3.connect("online-shop.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS products (
            product_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            price REAL NOT NULL
        );

        """
    )
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS customers (
            customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        );
        """
    )
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS orders (
         order_id INTEGER PRIMARY KEY AUTOINCREMENT,
         customer_id INTEGER NOT NULL,
         product_id INTEGER NOT NULL,
         quantity INTEGER NOT NULL,
         order_date DATE NOT NULL,
         FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
         FOREIGN KEY (product_id) REFERENCES products(product_id)
        )
        """
    )
    conn.commit()

    while True:
        print("0. Вихід з циклу")
        print("1. Додати товар")
        print("2. Додати клієнта")
        print("3. Замовити товар")
        print("4. Сумарний обсяг продажів")
        print("5. Кількість замовлень на кожного клієнта")

        choice = input("Оберіть число для дії:")
        if choice == "1":
            name = input("Назва товару: ")
            category = input("Категорія: ")
            price = float(input("Ціна: "))

            cursor.execute(
                "INSERT INTO products (name, category, price) VALUES (?, ?, ?)",
                (name, category, price)
            )
            print("Товар додано успішно!")
            conn.commit()
        elif choice == "2":
            first_name = input("Ім'я клієнта: ")
            last_name = input("Прізвище клієнта: ")
            email = input("Email клієнта: ")

            cursor.execute(
                "INSERT INTO customers (first_name, last_name, email) VALUES (?, ?, ?)",
                (first_name, last_name, email)
            )
            print("Клієнта додано успішно!")
            conn.commit()
        elif choice == "3":
            customer_id = int(input("ІД клієнта: "))
            product_id = int(input("ІД товару: "))
            quantity = int(input("К-ть: "))
            order_date = input("Дата замовлення (YYYY-MM-DD(for ex: 2026-12-07)): ")

            cursor.execute(
                "INSERT INTO orders (customer_id, product_id, quantity, order_date) VALUES (?, ?, ?, ?)",
                (customer_id, product_id, quantity, order_date)
            )
            print("Замовлення додано успішно!")
            conn.commit()
        elif choice == "4":
            cursor.execute("""
            SELECT SUM(orders.quantity * products.price)
            FROM orders
                INNER JOIN products ON
                orders.product_id = products.product_id
            """)
            total = cursor.fetchone()[0]
            print("Загальний обсяг продажів: ", total)
        elif choice == "5":
            cursor.execute("""
                SELECT customers.first_name, customers.last_name, COUNT(orders.order_id)
                FROM customers
                    INNER JOIN orders ON
                    customers.customer_id = orders.customer_id
                GROUP BY customers.first_name, customers.last_name
            """)
            print(cursor)
            rows = cursor.fetchall()
            print(rows)
            for row in rows:
                print(row[0], row[1], "замовлень: ", row[2])
        elif choice == "0":
            break
    conn.close()


main()