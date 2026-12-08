/// <reference types="cypress" />
// Course technique: State Transition Testing - cart & checkout life cycle.
//
//   S0 Empty Cart --add--> S1 Cart with Products --checkout--> S2 Checkout
//   S2 --invalid data--> S3 Validation Error --valid data--> S4 Order Confirmed --(cart cleared)--> S0
//   S1 --remove last item--> S0          S2 --edit cart--> S1
//   Invalid: S0 -> S2, S0 -> S4, S4 -> S2 (re-submitting after confirmation)
import checkout from '../fixtures/checkout.json';
import products from '../fixtures/products.json';

const orderCount = () => cy.request('/api/test/orders/count').its('body.count');

describe('Cart & checkout state transitions', () => {
  context('Valid transitions', () => {
    it('TC-ST-01 [ST] S0 -> S1 -> S2 -> S3 -> S4 -> S0 (complete path incl. validation error)', () => {
      // S0 Empty Cart
      cy.visit('/cart');
      cy.getByCy('empty-cart').should('be.visible');

      // T1: S0 -> S1 (add product)
      cy.visit(`/products/${products.yogaMat.id}`);
      cy.getByCy('add-to-cart').click();
      cy.getByCy('cart-count').should('have.text', '1');
      cy.getByCy('nav-cart').click();
      cy.getByCy('cart-row').should('have.length', 1);

      // T3: S1 -> S2 (proceed to checkout)
      cy.getByCy('checkout-button').click();
      cy.location('pathname').should('eq', '/checkout');

      // T4: S2 -> S3 (submit invalid data)
      cy.fillCheckout({ ...checkout.validCustomer, phone: '123' });
      cy.getByCy('place-order').click();
      cy.getByCy('checkout-error').should('be.visible');
      cy.getByCy('error-phone').should('be.visible');

      // T5: S3 -> S4 (correct data and submit)
      cy.getByCy('checkout-phone').clear().type(checkout.validCustomer.phone);
      cy.getByCy('place-order').click();
      cy.getByCy('order-confirmation').should('be.visible');
      cy.getByCy('order-total').should('have.text', '$50.00');

      // T7: S4 -> S0 (cart cleared)
      cy.getByCy('cart-count').should('have.text', '0');
      orderCount().should('eq', 1);
    });

    it('TC-ST-02 [ST] S1 -> S0 when the last product is removed', () => {
      cy.addToCartByApi(products.mug.id, 1);
      cy.visit('/cart');
      cy.getByCy('remove-item').click();
      cy.getByCy('empty-cart').should('be.visible');
      cy.getByCy('cart-count').should('have.text', '0');
    });

    it('TC-ST-03 [ST] S2 -> S1 -> S2 (edit the cart from checkout, summary is updated)', () => {
      cy.addToCartByApi(products.mug.id, 1);
      cy.visit('/checkout');
      cy.getByCy('summary-total').should('have.text', '$12.50');
      cy.getByCy('back-to-cart').click();
      cy.location('pathname').should('eq', '/cart');
      cy.setCartQuantity(products.mug.id, 4);
      cy.getByCy('cart-total').should('have.text', '$50.00');
      cy.getByCy('checkout-button').click();
      cy.getByCy('summary-total').should('have.text', '$50.00');
    });

    it('TC-ST-04 [ST] S2 -> S4 directly with valid data', () => {
      cy.addToCartByApi(products.keyboard.id, 1);
      cy.visit('/checkout');
      cy.fillCheckout(checkout.validCustomer);
      cy.getByCy('place-order').click();
      cy.getByCy('order-confirmation').should('be.visible');
      orderCount().should('eq', 1);
    });
  });

  context('Invalid transitions (must be blocked)', () => {
    it('TC-ST-05 [ST] S0 -> S2 is blocked: an empty cart cannot open checkout', () => {
      cy.visit('/checkout');
      cy.location('pathname').should('eq', '/cart');
      cy.getByCy('flash-error').should('have.text',
        'Your cart is empty. Add at least one product before checking out.');
      cy.getByCy('empty-cart').should('be.visible');
    });

    it('TC-ST-06 [ST] S0 -> S4 is blocked: posting an order with an empty cart creates no order', () => {
      cy.request({ method: 'POST', url: '/checkout', form: true, body: checkout.validCustomer, followRedirect: false })
        .then((response) => {
          expect(response.status).to.eq(302);
          expect(response.redirectedToUrl).to.match(/\/cart$/);
        });
      orderCount().should('eq', 0);
    });

    it('TC-ST-07 [ST] S4 -> S2 is blocked: after confirmation the checkout cannot be re-submitted', () => {
      cy.addToCartByApi(products.mug.id, 2);
      cy.visit('/checkout');
      cy.fillCheckout(checkout.validCustomer);
      cy.getByCy('place-order').click();
      cy.getByCy('order-confirmation').should('be.visible');

      cy.go('back'); // browser back to the checkout page
      cy.visit('/checkout');
      cy.location('pathname').should('eq', '/cart');
      cy.getByCy('flash-error').should('contain', 'Your cart is empty');
      orderCount().should('eq', 1); // still exactly one order
    });
  });
});
