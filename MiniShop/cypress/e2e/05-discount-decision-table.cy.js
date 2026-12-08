/// <reference types="cypress" />
// Module E - Discount system (DISC-01..DISC-07)
// Course techniques: Decision Table Testing (all 4 rules) and BVA on the $100.00 threshold.
import decisionTable from '../fixtures/discount-decision-table.json';
import discountBva from '../fixtures/discount-bva.json';
import products from '../fixtures/products.json';

const money = (n) => `$${Number(n).toFixed(2)}`;

const applyCode = (code) => {
  cy.getByCy('discount-input').clear();
  if (code) cy.getByCy('discount-input').type(code);
  cy.getByCy('apply-discount').click();
};

describe('Discount code SAVE10', () => {
  context('Decision table (C1 = valid code, C2 = subtotal >= $100)', () => {
    decisionTable.rules.forEach((r) => {
      const label = `C1=${r.c1ValidCode ? 'T' : 'F'}, C2=${r.c2MinSubtotal ? 'T' : 'F'}`;
      it(`TC-DISC-${r.rule} [DT] ${label}: "${r.code}" on ${money(r.subtotal)} -> ${r.expectApplied ? 'discount applied' : 'rejected'}`, () => {
        cy.addToCartByApi(products[r.productKey].id, r.quantity);
        cy.visit('/cart');
        cy.getByCy('cart-subtotal').should('have.text', money(r.subtotal));

        applyCode(r.code);

        cy.getByCy('cart-message').should('have.text', r.message)
          .and('have.attr', 'data-type', r.expectApplied ? 'success' : 'error');
        cy.getByCy('cart-total').should('have.text', money(r.total));
        if (r.expectApplied) {
          cy.getByCy('applied-code').should('have.text', 'SAVE10');
          cy.getByCy('cart-discount').should('be.visible').and('have.text', `-${money(r.discount)}`);
        } else {
          cy.getByCy('cart-discount').should('not.be.visible');
        }
      });
    });
  });

  context('Minimum subtotal boundary (BVA)', () => {
    discountBva.values.forEach((b) => {
      it(`TC-DISC-${b.id} [BVA] subtotal ${money(b.subtotal)} -> ${b.expectApplied ? 'accepted' : 'rejected'} (${b.reason})`, () => {
        b.items.forEach(({ productKey, quantity }) => cy.addToCartByApi(products[productKey].id, quantity));
        cy.visit('/cart');
        cy.getByCy('cart-subtotal').should('have.text', money(b.subtotal));
        applyCode('SAVE10');
        if (b.expectApplied) {
          cy.getByCy('cart-discount').should('have.text', `-${money(b.discount)}`);
        } else {
          cy.getByCy('cart-message').should('have.text', 'SAVE10 requires an order subtotal of at least $100.00.');
        }
        cy.getByCy('cart-total').should('have.text', money(b.total));
      });
    });
  });

  context('Business rules', () => {
    it('TC-DISC-08 [Negative] prevents applying SAVE10 twice (discount is not doubled)', () => {
      cy.addToCartByApi(products.headphones.id, 1);
      cy.visit('/cart');
      applyCode('SAVE10');
      cy.getByCy('cart-discount').should('have.text', '-$14.90');
      applyCode('SAVE10');
      cy.getByCy('cart-message').should('have.text', 'Discount code SAVE10 has already been applied.');
      cy.getByCy('cart-discount').should('have.text', '-$14.90');
      cy.getByCy('cart-total').should('have.text', '$134.10');
    });

    it('TC-DISC-09 [EP] accepts the code regardless of case and surrounding spaces ("  save10 ")', () => {
      cy.addToCartByApi(products.headphones.id, 1);
      cy.visit('/cart');
      applyCode('  save10 ');
      cy.getByCy('applied-code').should('have.text', 'SAVE10');
      cy.getByCy('cart-total').should('have.text', '$134.10');
    });

    it('TC-DISC-10 [Negative] asks for a code when the field is empty', () => {
      cy.addToCartByApi(products.headphones.id, 1);
      cy.visit('/cart');
      applyCode('');
      cy.getByCy('cart-message').should('have.text', 'Please enter a discount code.');
    });

    it('TC-DISC-11 [Positive] rounds the discount to cents correctly (4 x $33.33)', () => {
      cy.addToCartByApi(products.lamp.id, 4); // subtotal 133.32 -> 10% = 13.332 -> 13.33
      cy.visit('/cart');
      applyCode('SAVE10');
      cy.getByCy('cart-subtotal').should('have.text', '$133.32');
      cy.getByCy('cart-discount').should('have.text', '-$13.33');
      cy.getByCy('cart-total').should('have.text', '$119.99');
    });

    it('TC-DISC-12 [Regression] removes SAVE10 automatically when the subtotal drops below $100', () => {
      cy.addToCartByApi(products.wirelessMouse.id, 4); // 100.00
      cy.visit('/cart');
      applyCode('SAVE10');
      cy.getByCy('cart-total').should('have.text', '$90.00');
      cy.setCartQuantity(products.wirelessMouse.id, 3);  // 75.00
      cy.getByCy('cart-message').should('contain', 'Discount SAVE10 was removed because the subtotal is now below $100.00.');
      cy.getByCy('cart-discount').should('not.be.visible');
      cy.getByCy('cart-total').should('have.text', '$75.00');
    });
  });
});
