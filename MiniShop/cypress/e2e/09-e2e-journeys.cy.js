/// <reference types="cypress" />
// Complete user journeys (end-to-end) and network stubbing with cy.intercept().
import products from '../fixtures/products.json';
import checkout from '../fixtures/checkout.json';

describe('End-to-end user journeys', () => {
  it('TC-E2E-01 [E2E] new customer: register -> log in -> search -> add -> SAVE10 -> checkout -> log out', () => {
    cy.fixture('users').then(({ newCustomer }) => {
      // Register
      cy.visit('/');
      cy.getByCy('nav-register').click();
      cy.fillRegistration({ ...newCustomer, confirmPassword: newCustomer.password });
      cy.getByCy('register-submit').click();
      cy.getByCy('flash-success').should('contain', 'Registration successful');

      // Log in (e-mail is pre-filled after registration)
      cy.getByCy('login-password').type(newCustomer.password, { log: false });
      cy.getByCy('login-submit').click();
      cy.getByCy('nav-user').should('have.text', newCustomer.name);

      // Search and add two products
      cy.getByCy('search-input').type('headphones{enter}');
      cy.getByCy('add-to-cart').click();
      cy.getByCy('cart-count').should('have.text', '1');
      cy.getByCy('clear-filters').click();
      cy.contains('[data-cy="product-card"]', products.mug.name).find('[data-cy="add-to-cart"]').click();
      cy.getByCy('cart-count').should('have.text', '2');

      // Cart + discount: 149.00 + 12.50 = 161.50 -> -16.15 -> 145.35
      cy.getByCy('nav-cart').click();
      cy.getByCy('discount-input').type('SAVE10');
      cy.getByCy('apply-discount').click();
      cy.getByCy('cart-total').should('have.text', '$145.35');

      // Checkout (name and e-mail pre-filled from the session)
      cy.getByCy('checkout-button').click();
      cy.getByCy('checkout-email').should('have.value', newCustomer.email);
      cy.fillCheckout({ ...checkout.validCustomer, fullName: newCustomer.name, email: newCustomer.email });
      cy.getByCy('place-order').click();
      cy.getByCy('order-total').should('have.text', '$145.35');
      cy.getByCy('order-discount').should('have.text', '-$16.15');

      // Log out
      cy.getByCy('nav-logout').click();
      cy.getByCy('nav-login').should('be.visible');
    });
  });

  it('TC-E2E-02 [E2E][BVA] returning customer buys the maximum quantity (10) of one product', () => {
    cy.fixture('users').then(({ demo }) => {
      cy.loginViaUi(demo.email, demo.password);
      cy.visit(`/products/${products.mug.id}`);
      cy.getByCy('product-qty').clear().type('10');
      cy.getByCy('add-to-cart').click();
      cy.getByCy('cart-count').should('have.text', '10');
      cy.visit('/cart');
      cy.getByCy('cart-total').should('have.text', '$125.00');
      cy.getByCy('checkout-button').click();
      cy.fillCheckout({ ...checkout.validCustomer, fullName: demo.name, email: demo.email });
      cy.getByCy('place-order').click();
      cy.getByCy('order-line').should('contain', '10');
      cy.getByCy('order-total').should('have.text', '$125.00');
    });
  });

  it('TC-E2E-03 [Network] renders the cart from a stubbed API response (cy.intercept + fixture)', () => {
    cy.intercept('GET', '/api/cart', { fixture: 'stubbed-cart.json' }).as('getCart');
    cy.visit('/cart');
    cy.wait('@getCart');
    cy.getByCy('cart-item-name').should('have.text', 'Software Testing Fundamentals');
    cy.getByCy('cart-qty').should('have.value', '3');
    cy.getByCy('cart-discount').should('have.text', '-$12.60');
    cy.getByCy('cart-total').should('have.text', '$113.40');
  });

  it('TC-E2E-04 [Network] shows a friendly error when the server fails (stubbed 500)', () => {
    cy.addToCartByApi(products.headphones.id, 1);
    cy.intercept('POST', '/api/cart/discount', { statusCode: 500, body: { error: 'Discount service is temporarily unavailable.' } })
      .as('discountDown');
    cy.visit('/cart');
    cy.getByCy('discount-input').type('SAVE10');
    cy.getByCy('apply-discount').click();
    cy.wait('@discountDown').its('response.statusCode').should('eq', 500);
    cy.getByCy('cart-message').should('have.text', 'Discount service is temporarily unavailable.');
    cy.getByCy('cart-total').should('have.text', '$149.00');
  });

  it('TC-E2E-05 [Network] monitors the quantity update request and response (cy.intercept spy)', () => {
    cy.addToCartByApi(products.wirelessMouse.id, 1);
    cy.intercept('PUT', '/api/cart/items/*').as('updateQty');
    cy.visit('/cart');
    cy.setCartQuantity(products.wirelessMouse.id, 11);
    cy.wait('@updateQty').then(({ request, response }) => {
      expect(request.url).to.match(/\/api\/cart\/items\/1$/);
      expect(request.body).to.deep.equal({ quantity: '11' });
      expect(response.statusCode).to.eq(400);
      expect(response.body.error).to.eq('Quantity must be between 1 and 10.');
    });
  });
});
