# Aurum Jewelry — Jewellery E-commerce

A responsive demonstration jewellery store for gold ornaments, 925 silver jewellery and diamond jewellery. The application uses **Python's standard library, SQLite, HTML, CSS and vanilla JavaScript**; no npm packages or Python packages are required.

## What's included

- Customer storefront with category browsing, product search, price filters, in-stock filter and sorting.
- Product detail pages with image gallery, cart and wishlist.
- Customer registration, login, checkout simulation and order history.
- Admin dashboard for products, categories, uploads, orders, customers and sales reports.
- Responsive layout for desktop, tablet and mobile.
- Sample catalogue: 12 products across gold, silver and diamond categories.
- Test-mode payment only. No real payment is collected.

## Requirements

- Python 3.8 or newer
- A modern browser
- Optional: Git and a GitHub account for deployment

## Run locally in VS Code

1. Extract the project ZIP.
2. Open the `assignment_project` folder in VS Code.
3. Open **Terminal → New Terminal**.
4. Run:

   ```bash
   python run.py
   ```

   On some Windows installations, use `py run.py` instead.

5. Open <http://localhost:8000> in your browser.

The database is created automatically at `database/store.db` on first run and sample data is inserted automatically. To reset the sample database, stop the server and delete `database/store.db`; it will be recreated on the next start.

## Demo credentials

| Role | Email | Password |
|---|---|---|
| Admin | `admin@jewels.com` | `Admin@123` |
| Customer | `customer@test.com` | `Test@123` |

Open `#/admin` after signing in as the admin. Change these demo passwords before sharing a public deployment if you customize the authentication seed.

### Test payment

Use card number `4242 4242 4242 4242`, any future expiry date and any 3- or 4-digit CVV. This is a local simulation in `backend/handlers/orders.py`, **not a payment gateway integration**. Do not enter real card details.

## Product photography

The catalogue and sign-in/sign-up panels now use real jewellery product-photo URLs instead of relying only on the generated SVG artwork. If an external image host blocks hotlinking or moves a file, the product UI falls back to the built-in category artwork. The image references are documented in `frontend/images/README.txt`.

The sample images are for an assignment/demo catalogue. Before commercial use, replace them with photographs you own or have permission to use. Product photos are hosted by their respective original sites; this project does not claim ownership of them.

## Project structure

```text
assignment_project/
├── backend/
│   ├── handlers/       # catalogue, account, orders and admin API handlers
│   ├── config.py       # project paths and test-card setting
│   ├── db.py           # SQLite helpers and first-run initialization
│   ├── images.py       # generated SVG fallback artwork
│   ├── routes.py       # API route table
│   ├── security.py     # password hashing helpers
│   └── server.py       # HTTP server and API dispatch
├── database/
│   ├── schema.sql      # database tables
│   └── seed.py         # sample categories, products and demo users
├── frontend/
│   ├── css/style.css
│   ├── images/         # image source notes
│   ├── js/             # customer UI, shared state, admin UI and router
│   └── index.html
├── uploads/            # admin-uploaded product images
├── render.yaml         # one-click Render Blueprint configuration
└── run.py              # application entry point
```

