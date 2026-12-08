/// <reference types="cypress" />
// Module F - Checkout (CHK-01..CHK-06)
import checkout from '../fixtures/checkout.json';
import products from '../fixtures/products.json';

const fieldCy = { fullName: 'checkout-name', email: 'checkout-email', address: 'checkout-address',
  city: 'checkout-city', postalCode: 'checkout-postal', phone: 'checkout-phone' };

describe('Checkout', () => {
  beforeEach(() => {
    cy.addToCartByApi(products.wirelessMouse.id, 2); // 50.00
    cy.addToCartByApi(products.mug.id, 1);           // 12.50
  });

  it('TC-CHK-01 [Positive] shows the order summary with lines and totals', () => {
    cy.visit('/cart');
    cy.getByCy('checkout-button').click();
    cy.location('pathname').should('eq', '/checkout');
    cy.getByCy('summary-line').should('have.length', 2);
    cy.getByCy('summary-line').first().should('contain', products.wirelessMouse.name).and('contain', '$50.00');
    cy.getByCy('summary-subtotal').should('have.text', '$62.50');
    cy.getByCy('summary-total').should('have.text', '$62.50');
  });

  it('TC-CHK-02 [Negative] validates all required fields', () => {
    cy.visit('/checkout');
    cy.getByCy('place-order').click();
    cy.getByCy('checkout-error').should('be.visible');
    cy.getByCy('error-fullName').should('have.text', 'Full name is required.');
    cy.getByCy('error-email').should('have.text', 'Email is required.');
    cy.getByCy('error-address').should('have.text', 'Address is required.');
    cy.getByCy('error-city').should('have.text', 'City is required.');
    cy.getByCy('error-postalCode').should('have.text', 'Postal code is required.');
    cy.getByCy('error-phone').should('have.text', 'Phone number is required.');
    cy.getByCy('cart-count').should('have.text', '3'); // nothing was purchased
  });

  checkout.invalidCases.forEach(({ id, field, value, error }) => {
    it(`TC-CHK-03 ${id} [EP] rejects invalid ${field} "${value}" and keeps the other values`, () => {
      cy.visit('/checkout');
      cy.fillCheckout({ ...checkout.validCustomer, [field]: value });
      cy.getByCy('place-order').click();
      cy.getByCy(`error-${field}`).should('have.text', error);
      cy.get('small.error').should('have.length', 1);              // only that field failed
      cy.getByCy(fieldCy[field]).should('have.value', value);      // user input is preserved
      cy.getByCy('checkout-name').should('have.value', checkout.validCustomer.fullName);
    });
  });

  it('TC-CHK-04 [Positive] completes a simulated purchase and shows an order confirmation', () => {
    cy.visit('/checkout');
    cy.fillCheckout(checkout.validCustomer);
    cy.getByCy('place-order').click();

    cy.location('pathname').should('match', /^\/orders\/MS-\d{6}$/);
    cy.getByCy('confirmation-title').should('have.text', 'Order confirmed');
    cy.getByCy('order-number').invoke('text').should('match', /^MS-\d{6}$/);
    cy.getByCy('order-email').should('have.text', checkout.validCustomer.email);
    cy.getByCy('order-line').should('have.length', 2);
    cy.getByCy('order-subtotal').should('have.text', '$62.50');
    cy.getByCy('order-discount').should('have.text', '-$0.00');
    cy.getByCy('order-total').should('have.text', '$62.50');
  });

  it('TC-CHK-05 [Positive] clears the cart after a successful checkout', () => {
    cy.visit('/checkout');
    cy.fillCheckout(checkout.validCustomer);
    cy.getByCy('place-order').click();
    cy.getByCy('order-number').should('be.visible');
    cy.getByCy('cart-count').should('have.text', '0');
    cy.request('/api/cart').its('body.items').should('have.length', 0);
    cy.visit('/cart');
    cy.getByCy('empty-cart').should('be.visible');
  });

  it('TC-CHK-06 [Positive] pre-fills name and e-mail for a logged-in customer', () => {
    cy.fixture('users').then(({ demo }) => {
      cy.loginByApi(demo.email, demo.password);
      cy.visit('/checkout');
      cy.getByCy('checkout-name').should('have.value', demo.name);
      cy.getByCy('checkout-email').should('have.value', demo.email);
    });
  });

  it('TC-CHK-07 [Positive] carries the SAVE10 discount into the order', () => {
    cy.addToCartByApi(products.headphones.id, 1);                // subtotal 62.50 + 149.00 = 211.50
    cy.request('POST', '/api/cart/discount', { code: 'SAVE10' }); // 10% = 21.15
    cy.visit('/checkout');
    cy.getByCy('summary-discount').should('have.text', '-$21.15');
    cy.getByCy('summary-total').should('have.text', '$190.35');
    cy.fillCheckout(checkout.validCustomer);
    cy.getByCy('place-order').click();
    cy.getByCy('order-discount').should('have.text', '-$21.15');
    cy.getByCy('order-total').should('have.text', '$190.35');
  });
});
