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

## Free deployment on Render

This project is a **single Python web application**. Do not deploy its frontend separately to Vercel: the Python server serves both the frontend files and `/api` endpoints from the same origin.

1. Create a GitHub account and a **new repository**.
2. In VS Code, open the project root (the folder containing `run.py`).
3. In the terminal, run:

   ```bash
   git init
   git add .
   git commit -m "Prepare Aurum jewellery store for deployment"
   git branch -M main
   git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
   git push -u origin main
   ```

   Replace the GitHub URL with the repository URL shown on your GitHub page. Do not commit `.env` files, passwords or private keys.

4. Sign in at <https://render.com/> using GitHub.
5. Choose **New → Blueprint** and select the repository you just pushed.
6. Render reads `render.yaml`. Confirm the service uses the **Free** instance option and create the service.
7. Wait for the first deploy to finish. Open the `onrender.com` URL shown in the Render dashboard.
8. Test the home page, category links, filters, login, cart, checkout simulation and `#/admin`.

The Render configuration runs:

- Build: `python -m compileall backend database`
- Start: `python run.py`
- Health check: `/api/categories`

### Important free-hosting limitation

Render's free web services sleep after 15 minutes without traffic and may take about a minute to wake up. Their free filesystem is **ephemeral**: SQLite data and admin-uploaded files can be lost when the service sleeps, restarts or redeploys. This free deployment is suitable for an assignment preview, not for reliable order storage or a live shop. For a persistent production store, move the database to a persistent managed database and product uploads to object storage, or use a paid host with a persistent disk.

See the current official limits: <https://render.com/docs/free>.

## Before a real launch

- Replace the simulated card check with a payment provider's hosted checkout/test integration; never process or store raw card numbers yourself.
- Use a persistent production database and object storage for images.
- Change seeded admin credentials and add password reset/rate limiting.
- Add HTTPS (Render provides TLS on its hosted URL), privacy/terms/refund pages, and order emails.
- Replace sample product descriptions, weights, certifications and images with verified store information.
- Review tax, shipping, hallmark/certification and consumer-protection requirements for the market where the store operates.

Homepage hero: includes a locally bundled champagne-silk gold jewellery photograph at `frontend/images/hero-jewelry.png`, so the main banner does not depend on a third-party image host.
