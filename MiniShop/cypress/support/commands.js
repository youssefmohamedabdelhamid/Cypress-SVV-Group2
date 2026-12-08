// ***********************************************************
// Custom Cypress commands for MiniShop.
// They keep the specs short and readable and avoid repeating UI steps
// that are not the subject of the current test.
// ***********************************************************

/** Selects an element by its stable data-cy attribute: cy.getByCy('cart-total') */
Cypress.Commands.add('getByCy', (selector, options) => {
  return cy.get(`[data-cy="${selector}"]`, options);
});

/** Restores the deterministic seed data (products, demo user, no orders). */
Cypress.Commands.add('resetDatabase', () => {
  cy.request('POST', '/api/test/reset').its('status').should('eq', 200);
});

/** Logs in through the login form (used when the UI itself is under test). */
Cypress.Commands.add('loginViaUi', (email, password) => {
  cy.visit('/login');
  if (email) cy.getByCy('login-email').type(email);
  if (password) cy.getByCy('login-password').type(password, { log: false });
  cy.getByCy('login-submit').click();
});

/** Fast login through the JSON API; the session cookie is shared with the browser. */
Cypress.Commands.add('loginByApi', (email, password) => {
  cy.request('POST', '/api/auth/login', { email, password }).its('status').should('eq', 200);
});

/** Puts a product in the session cart through the API (precondition set-up, not under test). */
Cypress.Commands.add('addToCartByApi', (productId, quantity = 1) => {
  cy.request('POST', '/api/cart/items', { productId, quantity: String(quantity) })
    .its('status').should('eq', 200);
});

/** Fills in the registration form; empty strings are skipped so "required" rules can be tested. */
Cypress.Commands.add('fillRegistration', ({ name, email, password, confirmPassword }) => {
  if (name) cy.getByCy('register-name').type(name);
  if (email) cy.getByCy('register-email').type(email);
  if (password) cy.getByCy('register-password').type(password, { log: false });
  if (confirmPassword) cy.getByCy('register-confirm').type(confirmPassword, { log: false });
});

/** Fills in the checkout form from an object (see fixtures/checkout.json). */
Cypress.Commands.add('fillCheckout', (customer) => {
  const fields = {
    fullName: 'checkout-name', email: 'checkout-email', address: 'checkout-address',
    city: 'checkout-city', postalCode: 'checkout-postal', phone: 'checkout-phone',
  };
  Object.entries(fields).forEach(([key, cy_]) => {
    cy.getByCy(cy_).clear();
    if (customer[key]) cy.getByCy(cy_).type(customer[key]);
  });
});

/** Changes the quantity of a cart row on the cart page and submits it. */
Cypress.Commands.add('setCartQuantity', (productId, quantity) => {
  cy.get(`[data-cy="cart-row"][data-product-id="${productId}"]`).within(() => {
    cy.getByCy('cart-qty').clear();
    if (quantity !== '') cy.getByCy('cart-qty').type(String(quantity));
    cy.getByCy('update-qty').click();
  });
});

/** Converts "$1,234.50" into 1234.5 so monetary values can be compared numerically. */
Cypress.Commands.add('moneyOf', { prevSubject: true }, (subject) => {
  return Number(subject.text().replace(/[^0-9.-]/g, ''));
});
