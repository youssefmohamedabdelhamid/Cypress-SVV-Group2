/// <reference types="cypress" />
// Module C - Product Catalog (CAT-01..CAT-04)
import products from '../fixtures/products.json';

describe('Product catalog', () => {
  beforeEach(() => {
    cy.visit('/');
  });

  it('TC-CAT-01 [Positive] lists every seeded product with image, name, description and price', () => {
    cy.getByCy('product-card').should('have.length', products.totalCount);
    cy.getByCy('result-count').should('have.text', `${products.totalCount} products`);
    cy.getByCy('product-card').each(($card) => {
      cy.wrap($card).find('img').should('have.attr', 'src').and('match', /\/img\/products\/.+\.svg$/);
      cy.wrap($card).find('[data-cy="product-name"]').invoke('text').should('not.be.empty');
      cy.wrap($card).find('[data-cy="product-description"]').invoke('text').should('not.be.empty');
      cy.wrap($card).find('[data-cy="product-price"]').invoke('text').should('match', /^\$\d+\.\d{2}$/);
    });
  });

  it('TC-CAT-02 [Positive] searches by product name, case-insensitively', () => {
    cy.getByCy('search-input').type('MOUSE');
    cy.getByCy('search-button').click();
    cy.getByCy('product-card').should('have.length', 1);
    cy.getByCy('product-name').should('have.text', products.wirelessMouse.name);
    cy.getByCy('product-price').should('have.text', '$25.00');
  });

  it('TC-CAT-03 [Positive] matches partial names ("desk" finds the lamp and the organizer)', () => {
    cy.getByCy('search-input').type('desk{enter}');
    cy.getByCy('product-name').should('have.length', 2)
      .and('contain', products.lamp.name)
      .and('contain', products.organizer.name);
  });

  it('TC-CAT-04 [EP] filters by every category and shows only products of that category', () => {
    Object.entries(products.categoryCounts).forEach(([category, count]) => {
      cy.getByCy('category-filter').select(category);
      cy.getByCy('search-button').click();
      cy.location('search').should('contain', `category=${category}`);
      cy.getByCy('product-card').should('have.length', count);
      cy.getByCy('product-category').each(($tag) => expect($tag.text()).to.eq(category));
    });
  });

  it('TC-CAT-05 [Positive] combines search text and category filter', () => {
    cy.getByCy('search-input').type('desk');
    cy.getByCy('category-filter').select('Home');
    cy.getByCy('search-button').click();
    cy.getByCy('product-card').should('have.length', 2);
    cy.getByCy('category-filter').select('Electronics');
    cy.getByCy('search-button').click();
    cy.getByCy('no-results').should('be.visible');
  });

  it('TC-CAT-06 [Negative] shows a clear message when no product matches', () => {
    cy.getByCy('search-input').type('spaceship');
    cy.getByCy('search-button').click();
    cy.getByCy('product-card').should('not.exist');
    cy.getByCy('result-count').should('have.text', '0 products');
    cy.getByCy('no-results').should('contain', 'No products found');
    cy.getByCy('clear-filters').click();
    cy.getByCy('product-card').should('have.length', products.totalCount);
  });

  it('TC-CAT-07 [Positive] opens a product detail page from the catalog', () => {
    cy.contains('[data-cy="product-card"]', products.speaker.name).find('[data-cy="product-link"]').click();
    cy.location('pathname').should('eq', `/products/${products.speaker.id}`);
    cy.getByCy('product-title').should('have.text', products.speaker.name);
    cy.getByCy('product-detail-price').should('have.text', '$99.99');
  });

  it('TC-CAT-08 [Network] "Add to cart" calls the cart API and updates the badge (cy.intercept spy)', () => {
    cy.intercept('POST', '/api/cart/items').as('addItem');
    cy.contains('[data-cy="product-card"]', products.mug.name).find('[data-cy="add-to-cart"]').click();
    cy.wait('@addItem').then(({ request, response }) => {
      expect(request.body).to.deep.equal({ productId: String(products.mug.id), quantity: '1' });
      expect(response.statusCode).to.eq(200);
      expect(response.body.itemCount).to.eq(1);
    });
    cy.getByCy('cart-count').should('have.text', '1');
    cy.getByCy('toast').should('be.visible').and('contain', `${products.mug.name} was added to your cart.`);
  });
});
