# На крючке

Six-page desktop storefront and browser-local fishing game. No real accounts, payments, or orders.

Figma design and interactive prototype: https://www.figma.com/design/Or8pGCNqlFuRGgIXPxQdNq

The Figma-only viewer of all 28 game states is a presentation aid and is deliberately excluded from the website. The website reaches game outcomes through actual play. Login and account screens are modal dialogs.

Desktop card photo frames match Figma: 280 × 245 px on the homepage and recommendations, 280 × 220 px in the catalog. Hover labels are overlays and do not affect card height.

Build static pages: `python retail.py`

Preview: `python -m http.server 4173 --directory dist`

Desktop layout follows the Figma `01 / Главная` grid: 1180 px of content, 12 columns of 80 px and 20 px gutters. `dist/grid.css` shares the page edges across all six pages; below 1260 px the columns shrink with a 40 px minimum outer gutter.

All product cards intentionally open the same `product.html` page (Daiwa Fuego), matching the shared Figma product prototype. Product source URLs remain in the metadata for provenance; the storefront has no outbound links.

Checks: `node test-retail.cjs`, `node test-storefront.cjs`, `node test-fishing.cjs` and `node test-desktop.cjs`.

`data.js` contains demonstration products and real product photographs. `app.js` manages the catalog, product gallery, local demo profile, and cart. Fishing rules are isolated in `fishing-engine.js`; rendering lives in `lake-render.js` and interaction in `fishing.js`.

Product photo provenance is recorded in `product-photos.json`; `prepare_products.py` rebuilds offline product metadata.

`shop_content.py` holds fictional store contacts, opening hours and shipping terms. The build emits `shop-info.js` from the same configuration for consistent checkout calculations. The `.example` email and sample phone are not operating support channels. The UI uses normal storefront copy; identity, saved orders and questions stay in the browser. Passwords, email addresses and checkout contact details are not persisted. No payment, authentication or message-delivery service is connected.
