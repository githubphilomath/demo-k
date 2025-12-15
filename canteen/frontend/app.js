const BACKEND_URL = "http://localhost:8000";
let cart = {}; // { menu_id: { item: obj, quantity: num } }
let menuData = [];

// 1. Fetch Menu on Load
async function fetchMenu() {
    try {
        const response = await fetch(`${BACKEND_URL}/menu`);
        menuData = await response.json();
        renderMenu(menuData);
    } catch (error) {
        console.error("Error fetching menu:", error);
        document.getElementById("menu-list").innerHTML = "<p style='color:red'>Failed to connect to backend. Is it running?</p>";
    }
}

// 2. Render Menu Items
function renderMenu(items) {
    const list = document.getElementById("menu-list");
    list.innerHTML = "";

    items.forEach(item => {
        const div = document.createElement("div");
        div.className = "menu-item";
        div.innerHTML = `
            <span>${item.name} - ₹${item.price}</span>
            <button onclick="addToCart(${item.id})">Add</button>
        `;
        list.appendChild(div);
    });
}

// 3. Cart Logic
function addToCart(menuId) {
    const item = menuData.find(i => i.id === menuId);
    if (!item) return;

    if (cart[menuId]) {
        cart[menuId].quantity += 1;
    } else {
        cart[menuId] = { item: item, quantity: 1 };
    }
    renderCart();
}

function renderCart() {
    const cartDiv = document.getElementById("cart-items");
    const totalSpan = document.getElementById("total-price");

    cartDiv.innerHTML = "";
    let total = 0;

    Object.values(cart).forEach(entry => {
        const cost = entry.item.price * entry.quantity;
        total += cost;

        const div = document.createElement("div");
        div.className = "cart-item";
        div.innerHTML = `
            <span>${entry.item.name} x${entry.quantity}</span>
            <span>₹${cost}</span>
        `;
        cartDiv.appendChild(div);
    });

    if (Object.keys(cart).length === 0) {
        cartDiv.innerHTML = "Cart is empty";
    }

    totalSpan.innerText = total;
}

// 4. Place Order
async function placeOrder() {
    const nameInput = document.getElementById("customer-name");
    const name = nameInput.value.trim();
    const msgDiv = document.getElementById("message");

    if (!name) {
        alert("Please enter your name!");
        return;
    }

    if (Object.keys(cart).length === 0) {
        alert("Cart is empty!");
        return;
    }

    // Prepare payload
    const items = Object.values(cart).map(entry => ({
        menu_id: entry.item.id,
        quantity: entry.quantity
    }));

    const payload = {
        customer_name: name,
        items: items
    };

    try {
        msgDiv.innerText = "Processing...";
        const response = await fetch(`${BACKEND_URL}/order`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(payload)
        });

        const result = await response.json();

        if (response.status === 201) {
            msgDiv.innerText = `Order #${result.order_id} placed successfully!`;
            msgDiv.style.color = "green";
            // Clear cart
            cart = {};
            renderCart();
            nameInput.value = "";
        } else {
            throw new Error(result.error || "Unknown error");
        }
    } catch (error) {
        console.error("Order error:", error);
        msgDiv.innerText = "Order Failed: " + error.message;
        msgDiv.style.color = "red";
    }
}

// Start
fetchMenu();
