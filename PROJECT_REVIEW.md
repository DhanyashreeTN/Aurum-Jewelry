# Project review and changes

## Original project assessment

This upload was already a small full-stack application, not only a static mock-up:

- Python standard-library HTTP server exposes JSON APIs.
- SQLite stores users, categories, products, wishlist entries, orders and order items.
- Customer pages cover browsing, product details, registration/login, cart, wishlist, checkout simulation and order history.
- Admin API/UI covers product and category management, image uploads, order status, customers and reports.
- The original visual catalogue relied on programmatically generated SVG illustrations, which made it look like a demo rather than a jewellery storefront.

## Changes made

1. Reworked the home hero, category tiles, headings and shop layout into a more premium editorial jewellery-store style.
2. Connected real jewellery product-photo URLs for the gold, silver and diamond sample catalogue, including the login and registration feature panel.
3. Kept the original generated SVG artwork as a fallback if a third-party image host is unavailable.
4. Expanded shop filters with category, keyword, minimum price, maximum price, stock availability and sorting by featured, price, newest and name.
5. Added front-end validation for negative prices and minimum price greater than maximum price.
6. Added matching backend validation and server-side filtering, so filtering is not only visual.
7. Added result counts, a clear-all action and a no-results state.
8. Added mobile layout adjustments, page metadata, image-source notes, a deployment Blueprint and updated setup/deployment documentation.

## Important remaining production work

- Product photos are remote sample references. Replace them with owned/licensed photos and host them under your own account before commercial use.
- The checkout currently simulates a test card check; it is not a live gateway integration.
- Render's free filesystem is temporary. SQLite data and uploaded images can be lost after a restart/sleep/redeploy. This deployment is for assignment demonstration only until a persistent database and object storage are configured.
- Replace sample product specifications, weights, certifications and demo credentials with verified store data before presenting it as a real retailer.

Homepage hero: includes a locally bundled champagne-silk gold jewellery photograph at `frontend/images/hero-jewelry.png`, so the main banner does not depend on a third-party image host.
