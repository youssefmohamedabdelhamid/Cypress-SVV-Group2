/// <reference types="cypress" />
// Test written LIVE during the demo (step 6 of Live_Demo_Script.md).
// Copy this file to MiniShop/cypress/e2e/10-live-demo.cy.js, or type it there line by line.
// Requirement CAT-02 (search) + CART-01 (add to cart).

describe('Live demo', () => {
  it('finds the keyboard and adds it to the cart', () => {
    cy.visit('/');                                        // open the catalog
    cy.getByCy('search-input').type('keyboard');          // type in the search box
    cy.getByCy('search-button').click();                  // submit the search

    cy.getByCy('product-card').should('have.length', 1);  // exactly one match (retried until true)
    cy.contains('[data-cy="product-name"]', 'Mechanical Keyboard')
      .should('be.visible');
    cy.getByCy('product-price').should('have.text', '$100.00');

    cy.getByCy('add-to-cart').click();                    // add it to the cart
    cy.getByCy('cart-count').should('have.text', '1');    // badge in the header shows 1
  });
});
