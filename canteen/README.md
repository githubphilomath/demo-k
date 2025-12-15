# Canteen Management System - Architecture & Design

## Phase 1: Planning

### 1.1 High-Level Overview
This system solves the problem of manual order taking in a canteen. It automates the menu display, order placement, and order tracking.

**Core Features:**
*   **Menu:** Customers can view the available food items and prices.
*   **Orders:** Customers can select items and place an order.
*   **Billing/Tracking:** The system records orders for the kitchen/admin.

**Actors:**
*   **Customer:** Uses the Frontend to view menu and place orders.
*   **Server/Admin:** Uses the Backend/Database (conceptually) to fulfill orders.

### 1.2 System Boundaries
*   **Frontend (The "Waiter"):**
    *   Runs in the user's browser.
    *   Displays information to the user (HTML/CSS).
    *   Captures user input (JavaScript).
    *   Talks to the backend via HTTP requests (fetch).
*   **Backend (The "Kitchen Manager"):**
    *   Runs on the server (Python).
    *   Receives orders from the frontend.
    *   Validates data.
    *   Talks to the database to save/retrieve information.
    *   Sends responses back to the frontend (JSON).

### 1.3 Folder Structure Strategy
We use a standard, scalable structure:

```
canteen/
│
├── backend/          # The Brain (Python Code)
│   ├── server.py     # Handles HTTP requests (API Layer)
│   └── db.py         # Handles Database interactions (Data Layer)
│
├── frontend/         # The Face (HTML/JS)
│   ├── index.html    # The layout
│   └── app.js        # The logic
│
└── canteen.db        # The Memory (SQLite Database)
```

**Why this is scalable:**
*   **Separation of Concerns:** Backend code is independent of frontend code. You can swap the frontend (e.g., to a mobile app) without changing the backend.
*   **Layered Architecture:** `server.py` doesn't know SQL; it asks `db.py`. `db.py` doesn't know about HTTP; it just handles data. This makes debugging easier.

---

## Phase 2: Database Design

We use **SQLite**, a serverless, file-based SQL database ideal for prototypes.

### 2.1 Schema Design & Normalization

We need to store **Menu Items** and **Orders**.

**1. Table: `menu`**
Stores the list of food items.
*   `id`: INTEGER PRIMARY KEY (Unique ID for each item)
*   `name`: TEXT (e.g., "Tea")
*   `price`: REAL (e.g., 10.0)

**2. Table: `orders`**
Stores the high-level info about a customer's visit.
*   `id`: INTEGER PRIMARY KEY
*   `customer_name`: TEXT
*   `total_amount`: REAL
*   `timestamp`: TEXT (When the order was placed)

**3. Table: `order_items`**
Links Orders to Menu Items (Many-to-Many relationship).
*   `id`: INTEGER PRIMARY KEY
*   `order_id`: INTEGER (Foreign Key to `orders`)
*   `menu_id`: INTEGER (Foreign Key to `menu`)
*   `quantity`: INTEGER

### 2.2 Why 3 Tables? (Normalization)
If we just had one table, we'd have problems:
*   **1NF (First Normal Form):** We avoid storing lists of items in a single cell (e.g., "Tea, Coffee" in one column). Instead, we use `order_items` to break them down.
*   **2NF & 3NF:** We don't store the price of "Tea" in the `orders` table. Any change to "Tea" price should happen in one place (`menu` table).

### 2.3 SQL Commands
```sql
CREATE TABLE IF NOT EXISTS menu (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    price REAL NOT NULL
);

CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_name TEXT,
    total_amount REAL
);

CREATE TABLE IF NOT EXISTS order_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id INTEGER,
    menu_id INTEGER,
    quantity INTEGER,
    FOREIGN KEY(order_id) REFERENCES orders(id),
    FOREIGN KEY(menu_id) REFERENCES menu(id)
);
```

---

## Phase 6: System Design Interview Questions
*   **Scaling:** To scale, we'd replace `http.server` with a production server (Gunicorn/Nginx) and SQLite with PostgreSQL. We'd also run multiple instances of the backend behind a Load Balancer.
*   **Caching:** We could cache the `/menu` response in Redis since it doesn't change often, reducing database load.
