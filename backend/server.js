const express = require("express")
const cors = require("cors")
const sqlite3 = require("sqlite3").verbose()
const path = require("path")
const bcrypt = require("bcryptjs")

const app = express()
const PORT = 5000

// Middleware
app.use(cors())
app.use(express.json())

// Database setup
const db = new sqlite3.Database(path.join(__dirname, "database.db"), (err) => {
  if (err) console.error("Database error:", err)
  else console.log("Connected to SQLite database")
})

// Initialize tables
db.serialize(() => {
  db.run(`
    CREATE TABLE IF NOT EXISTS users (
      id INTEGER PRIMARY KEY,
      email TEXT UNIQUE,
      password TEXT,
      name TEXT,
      created_at DATETIME DEFAULT CURRENT_TIMESTAMP
    )
  `)

  db.run(`
    CREATE TABLE IF NOT EXISTS books (
      id INTEGER PRIMARY KEY,
      title TEXT,
      author TEXT,
      price REAL,
      isbn TEXT UNIQUE,
      created_at DATETIME DEFAULT CURRENT_TIMESTAMP
    )
  `)

  db.run(`
    CREATE TABLE IF NOT EXISTS orders (
      id INTEGER PRIMARY KEY,
      user_id INTEGER,
      total_amount REAL,
      status TEXT DEFAULT 'pending',
      created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
      FOREIGN KEY(user_id) REFERENCES users(id)
    )
  `)

  db.run(`
    CREATE TABLE IF NOT EXISTS order_items (
      id INTEGER PRIMARY KEY,
      order_id INTEGER,
      book_id INTEGER,
      quantity INTEGER,
      price REAL,
      FOREIGN KEY(order_id) REFERENCES orders(id),
      FOREIGN KEY(book_id) REFERENCES books(id)
    )
  `)

  // Seed sample books
  db.run(`INSERT OR IGNORE INTO books (title, author, price, isbn) VALUES
    ('The Great Gatsby', 'F. Scott Fitzgerald', 12.99, 'ISBN001'),
    ('To Kill a Mockingbird', 'Harper Lee', 14.99, 'ISBN002'),
    ('1984', 'George Orwell', 13.99, 'ISBN003'),
    ('Pride and Prejudice', 'Jane Austen', 11.99, 'ISBN004'),
    ('The Catcher in the Rye', 'J.D. Salinger', 15.99, 'ISBN005')
  `)
})

// API Routes

// POST /api/register - User registration
app.post("/api/register", (req, res) => {
  const { email, password, name } = req.body

  if (!email || !password || !name) {
    return res.status(400).json({ error: "Missing required fields" })
  }

  const hashedPassword = bcrypt.hashSync(password, 10)

  db.run("INSERT INTO users (email, password, name) VALUES (?, ?, ?)", [email, hashedPassword, name], function (err) {
    if (err) {
      return res.status(400).json({ error: "Email already exists or invalid data" })
    }
    res.status(201).json({ message: "User registered successfully", user_id: this.lastID })
  })
})

// POST /api/login - User login
app.post("/api/login", (req, res) => {
  const { email, password } = req.body

  if (!email || !password) {
    return res.status(400).json({ error: "Email and password required" })
  }

  db.get("SELECT * FROM users WHERE email = ?", [email], (err, user) => {
    if (err) {
      return res.status(500).json({ error: "Database error" })
    }

    if (!user) {
      return res.status(401).json({ error: "Invalid credentials" })
    }

    const validPassword = bcrypt.compareSync(password, user.password)
    if (!validPassword) {
      return res.status(401).json({ error: "Invalid credentials" })
    }

    res.json({ message: "Login successful", user_id: user.id, email: user.email, name: user.name })
  })
})

// GET /api/books - Get all books
app.get("/api/books", (req, res) => {
  db.all("SELECT * FROM books", (err, books) => {
    if (err) {
      return res.status(500).json({ error: "Database error" })
    }
    res.json(books)
  })
})

// GET /api/books/:id - Get single book
app.get("/api/books/:id", (req, res) => {
  db.get("SELECT * FROM books WHERE id = ?", [req.params.id], (err, book) => {
    if (err) {
      return res.status(500).json({ error: "Database error" })
    }
    if (!book) {
      return res.status(404).json({ error: "Book not found" })
    }
    res.json(book)
  })
})

// POST /api/cart - Add to cart and create order
app.post("/api/cart", (req, res) => {
  const { user_id, book_id, quantity } = req.body

  if (!user_id || !book_id || !quantity) {
    return res.status(400).json({ error: "Missing required fields" })
  }

  db.get("SELECT * FROM books WHERE id = ?", [book_id], (err, book) => {
    if (err || !book) {
      return res.status(404).json({ error: "Book not found" })
    }

    const totalAmount = book.price * quantity

    db.run(
      "INSERT INTO orders (user_id, total_amount, status) VALUES (?, ?, ?)",
      [user_id, totalAmount, "cart"],
      function (err) {
        if (err) {
          return res.status(500).json({ error: "Failed to add to cart" })
        }

        const orderId = this.lastID
        db.run(
          "INSERT INTO order_items (order_id, book_id, quantity, price) VALUES (?, ?, ?, ?)",
          [orderId, book_id, quantity, book.price],
          (err) => {
            if (err) {
              return res.status(500).json({ error: "Failed to add item" })
            }
            res.status(201).json({
              message: "Added to cart",
              order_id: orderId,
              total_amount: totalAmount,
            })
          },
        )
      },
    )
  })
})

// POST /api/checkout - Process checkout
app.post("/api/checkout", (req, res) => {
  const { order_id } = req.body

  if (!order_id) {
    return res.status(400).json({ error: "Order ID required" })
  }

  db.run("UPDATE orders SET status = ? WHERE id = ?", ["completed", order_id], (err) => {
    if (err) {
      return res.status(500).json({ error: "Checkout failed" })
    }

    db.get("SELECT * FROM orders WHERE id = ?", [order_id], (err, order) => {
      if (err || !order) {
        return res.status(404).json({ error: "Order not found" })
      }
      res.json({
        message: "Order placed successfully",
        confirmation_number: `BOOKNOOK-${order_id}`,
        total_amount: order.total_amount,
        status: "completed",
      })
    })
  })
})

// Health check
app.get("/health", (req, res) => {
  res.json({ status: "ok" })
})

app.listen(PORT, () => {
  console.log(`BookNook API running on http://localhost:${PORT}`)
})

module.exports = app
