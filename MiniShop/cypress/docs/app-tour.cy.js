/// <reference types="cypress" />
// Documentation helper (NOT part of the test suite): captures real screenshots of MiniShop
// for the report and slides. Run: npm run docs:screenshots
describe('MiniShop screenshot tour', () => {
  beforeEach(() => cy.resetDatabase());

  const shot = (name) => cy.screenshot(name, { capture: 'viewport', overwrite: true });

  it('captures the main pages', () => {
    cy.visit('/');
    shot('01-catalog');

    cy.getByCy('search-input').type('spaceship{enter}');
    cy.getByCy('no-results').should('be.visible');
    shot('02-search-no-results');

    cy.visit('/products/5');
    cy.getByCy('product-qty').clear().type('11');
    cy.getByCy('add-to-cart').click();
    cy.getByCy('cart-error').should('be.visible');
    shot('03-product-detail-quantity-error');

    cy.visit('/register');
    cy.fillRegistration({ name: 'Sara Ahmed', email: 'sara@example', password: 'short', confirmPassword: 'short1' });
    cy.getByCy('register-submit').click();
    cy.getByCy('error-password').should('be.visible');
    shot('04-register-validation');

    cy.loginViaUi('demo@minishop.test', 'wrong-password');
    cy.getByCy('login-error').should('be.visible');
    shot('05-login-invalid');

    cy.loginViaUi('demo@minishop.test', 'Demo@1234');
    cy.getByCy('nav-user').should('be.visible');
    cy.addToCartByApi(5, 1);
    cy.addToCartByApi(9, 2);
    cy.visit('/cart');
    cy.getByCy('discount-input').type('SAVE10');
    cy.getByCy('apply-discount').click();
    cy.getByCy('cart-discount').should('be.visible');
    shot('06-cart-discount-applied');

    cy.setCartQuantity(9, 11);
    cy.getByCy('cart-message').should('have.attr', 'data-type', 'error');
    shot('07-cart-quantity-11-rejected');

    cy.visit('/checkout');
    cy.fillCheckout({ fullName: 'Demo Customer', email: 'demo@minishop', address: 'abc', city: 'Cairo', postalCode: '11AB1', phone: '123' });
    cy.getByCy('place-order').click();
    cy.getByCy('checkout-error').should('be.visible');
    shot('08-checkout-validation-errors');

    cy.fillCheckout({ fullName: 'Demo Customer', email: 'demo@minishop.test', address: '12 Tahrir Street, Apt 4',
      city: 'Cairo', postalCode: '11511', phone: '+201001234567' });
    cy.getByCy('place-order').click();
    cy.getByCy('order-confirmation').should('be.visible');
    shot('09-order-confirmation');

    cy.visit('/cart');
    cy.getByCy('empty-cart').should('be.visible');
    shot('10-empty-cart');
  });
});
