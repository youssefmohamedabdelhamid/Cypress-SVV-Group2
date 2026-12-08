/// <reference types="cypress" />
// Module D - Shopping Cart (CART-01..CART-07)
// Course technique: Boundary Value Analysis on the quantity rule 1 <= quantity <= 10 (data-driven).
import quantityBva from '../fixtures/quantity-bva.json';
import products from '../fixtures/products.json';

const mouse = products.wirelessMouse; // $25.00

describe('Shopping cart', () => {
  context('Quantity boundaries (BVA)', () => {
    beforeEach(() => {
      cy.addToCartByApi(mouse.id, 1); // precondition: cart contains 1 x Wireless Mouse
      cy.visit('/cart');
      cy.getByCy('cart-row').should('have.length', 1);
    });

    quantityBva.values.forEach(({ id, quantity, valid, reason }) => {
      it(`TC-CART-${id} [BVA] quantity ${quantity} is ${valid ? 'accepted' : 'rejected'} - ${reason}`, () => {
        cy.setCartQuantity(mouse.id, quantity);

        if (valid) {
          const lineTotal = (quantity * quantityBva.unitPrice).toFixed(2);
          cy.getByCy('cart-message').should('have.attr', 'data-type', 'success')
            .and('have.text', `${mouse.name} quantity updated to ${quantity}.`);
          cy.getByCy('cart-qty').should('have.value', String(quantity));
          cy.getByCy('cart-line-total').should('have.text', `$${lineTotal}`);
          cy.getByCy('cart-count').should('have.text', String(quantity));
        } else {
          cy.getByCy('cart-message').should('have.attr', 'data-type', 'error')
            .and('have.text', 'Quantity must be between 1 and 10.');
          cy.getByCy('cart-qty').should('have.value', '1');          // cart unchanged
          cy.getByCy('cart-line-total').should('have.text', '$25.00');
        }
      });
    });

    it('TC-CART-08 [EP] rejects a negative quantity (-1)', () => {
      cy.setCartQuantity(mouse.id, -1);
      cy.getByCy('cart-message').should('have.text', 'Quantity must be between 1 and 10.');
      cy.getByCy('cart-qty').should('have.value', '1');
    });

    it('TC-CART-09 [EP] rejects a decimal quantity (2.5)', () => {
      cy.setCartQuantity(mouse.id, 2.5);
      cy.getByCy('cart-message').should('have.text', 'Quantity must be a whole number.');
      cy.getByCy('cart-qty').should('have.value', '1');
    });

    it('TC-CART-10 [EP] rejects an empty quantity', () => {
      cy.setCartQuantity(mouse.id, '');
      cy.getByCy('cart-message').should('have.text', 'Please enter a quantity.');
    });
  });

  context('Cart operations', () => {
    it('TC-CART-11 [Positive] adds a product with a chosen quantity from the product page', () => {
      cy.visit(`/products/${products.lamp.id}`);
      cy.getByCy('product-qty').clear().type('3');
      cy.getByCy('add-to-cart').click();
      cy.getByCy('toast').should('contain', `${products.lamp.name} was added to your cart.`);
      cy.getByCy('cart-count').should('have.text', '3');
      cy.getByCy('nav-cart').click();
      cy.getByCy('cart-item-name').should('have.text', products.lamp.name);
      cy.getByCy('cart-qty').should('have.value', '3');
      cy.getByCy('cart-line-total').should('have.text', '$99.99'); // 3 x 33.33
    });

    it('TC-CART-12 [Positive] adding the same product again increases its quantity', () => {
      cy.visit('/');
      cy.contains('[data-cy="product-card"]', mouse.name).find('[data-cy="add-to-cart"]').as('addMouse');
      cy.get('@addMouse').click();
      cy.getByCy('cart-count').should('have.text', '1');
      cy.get('@addMouse').click();
      cy.getByCy('cart-count').should('have.text', '2');
      cy.getByCy('toast').should('contain', 'quantity updated to 2');
    });

    it('TC-CART-13 [BVA] rejects adding units that would push a line above 10', () => {
      cy.addToCartByApi(mouse.id, 8);
      cy.visit(`/products/${mouse.id}`);
      cy.getByCy('product-qty').clear().type('3'); // 8 + 3 = 11
      cy.getByCy('add-to-cart').click();
      cy.getByCy('cart-error').should('be.visible')
        .and('have.text', `You can have at most 10 units of ${mouse.name} in your cart (currently 8).`);
      cy.getByCy('cart-count').should('have.text', '8');
    });

    it('TC-CART-14 [Positive] removes a product from the cart', () => {
      cy.addToCartByApi(mouse.id, 2);
      cy.addToCartByApi(products.mug.id, 1);
      cy.visit('/cart');
      cy.getByCy('cart-row').should('have.length', 2);
      cy.get(`[data-cy="cart-row"][data-product-id="${mouse.id}"]`).find('[data-cy="remove-item"]').click();
      cy.getByCy('cart-message').should('have.text', `${mouse.name} was removed from your cart.`);
      cy.getByCy('cart-row').should('have.length', 1);
      cy.getByCy('cart-item-name').should('have.text', products.mug.name);
      cy.getByCy('cart-count').should('have.text', '1');
    });

    it('TC-CART-15 [Positive] calculates line subtotals and the cart total', () => {
      cy.addToCartByApi(mouse.id, 2);          // 2 x 25.00 = 50.00
      cy.addToCartByApi(products.mug.id, 3);   // 3 x 12.50 = 37.50
      cy.visit('/cart');
      cy.get(`[data-cy="cart-row"][data-product-id="${mouse.id}"]`)
        .find('[data-cy="cart-line-total"]').should('have.text', '$50.00');
      cy.get(`[data-cy="cart-row"][data-product-id="${products.mug.id}"]`)
        .find('[data-cy="cart-line-total"]').should('have.text', '$37.50');
      cy.getByCy('cart-subtotal').should('have.text', '$87.50');
      cy.getByCy('cart-total').should('have.text', '$87.50');
      cy.getByCy('cart-count').should('have.text', '5');
    });

    it('TC-CART-16 [Negative] shows the empty-cart state when the cart has no products', () => {
      cy.visit('/cart');
      cy.getByCy('empty-cart').should('be.visible').and('contain', 'Your cart is empty');
      cy.getByCy('cart-content').should('not.be.visible');
      cy.getByCy('cart-count').should('have.text', '0');
    });
  });
});
