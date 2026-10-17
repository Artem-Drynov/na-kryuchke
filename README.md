# На крючке

Six-page desktop storefront and browser-local fishing game. No real accounts, payments, or orders.

Build static pages: `python retail.py`

Preview: `python -m http.server 4173 --directory dist`

Checks: `node test-fishing.cjs` and `node test-desktop.cjs`.

`data.js` contains demonstration products and real product photographs. `app.js` manages the catalog, product gallery, local demo profile, and cart. Fishing rules are isolated in `fishing-engine.js`; rendering lives in `lake-render.js` and interaction in `fishing.js`.

Product photo provenance is recorded in `product-photos.json`; `prepare_products.py` rebuilds offline product metadata.
