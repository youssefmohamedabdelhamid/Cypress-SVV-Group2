/// <reference types="cypress" />
// API testing with cy.request(): the same Java business rules, exercised without the UI.
import products from '../fixtures/products.json';

describe('REST API (cy.request)', () => {
  it('TC-API-01 GET /api/products returns all products with the expected structure', () => {
    cy.request('/api/products').then(({ status, headers, body }) => {
      expect(status).to.eq(200);
      expect(headers['content-type']).to.include('application/json');
      expect(body).to.have.length(products.totalCount);
      expect(body[0]).to.have.all.keys('id', 'name', 'description', 'category', 'price', 'imageUrl');
      expect(body.map((p) => p.id)).to.deep.equal([...Array(products.totalCount).keys()].map((i) => i + 1));
    });
  });

  it('TC-API-02 GET /api/products filters by name and category', () => {
    cy.request('/api/products?category=Books').its('body').should('have.length', products.categoryCounts.Books);
    cy.request('/api/products?q=yoga').its('body').then((body) => {
      expect(body).to.have.length(1);
      expect(body[0]).to.include({ id: products.yogaMat.id, price: 50 });
    });
  });

  it('TC-API-03 GET /api/products/{id} returns 404 for an unknown product', () => {
    cy.request({ url: '/api/products/999', failOnStatusCode: false }).then(({ status, body }) => {
      expect(status).to.eq(404);
      expect(body.error).to.eq('Product 999 does not exist.');
    });
  });

  it('TC-API-04 POST /api/auth/register creates an account (201) and rejects the duplicate (409)', () => {
    const user = { name: 'Api User', email: 'api.user@example.com', password: 'ApiUser@1', confirmPassword: 'ApiUser@1' };
    cy.request('POST', '/api/auth/register', user).then(({ status, body }) => {
      expect(status).to.eq(201);
      expect(body).to.include({ name: 'Api User', email: 'api.user@example.com' });
      expect(body).not.to.have.property('password');
    });
    cy.request({ method: 'POST', url: '/api/auth/register', body: user, failOnStatusCode: false })
      .then(({ status, body }) => {
        expect(status).to.eq(409);
        expect(body.errors.email).to.eq('An account with this email already exists.');
      });
  });

  it('TC-API-05 [BVA] POST /api/auth/register validates password length at 7 and 21 characters', () => {
    [7, 21].forEach((length) => {
      const password = 'Aa1@' + 'x'.repeat(length - 4);
      cy.request({ method: 'POST', url: '/api/auth/register', failOnStatusCode: false,
        body: { name: 'Api Bva', email: `api.bva${length}@example.com`, password, confirmPassword: password } })
        .then(({ status, body }) => {
          expect(status).to.eq(400);
          expect(body.errors.password).to.eq('Password must be between 8 and 20 characters.');
        });
    });
  });

  it('TC-API-06 POST /api/auth/login returns 401 for wrong credentials', () => {
    cy.request({ method: 'POST', url: '/api/auth/login', failOnStatusCode: false,
      body: { email: 'demo@minishop.test', password: 'wrong-password' } })
      .then(({ status, body }) => {
        expect(status).to.eq(401);
        expect(body.error).to.eq('Invalid email or password.');
      });
  });

  it('TC-API-07 [EP] cart API rejects non-numeric quantities and unknown products', () => {
    cy.request({ method: 'POST', url: '/api/cart/items', failOnStatusCode: false, body: { productId: 1, quantity: 'abc' } })
      .then(({ status, body }) => {
        expect(status).to.eq(400);
        expect(body.error).to.eq('Quantity must be a whole number.');
      });
    cy.request({ method: 'POST', url: '/api/cart/items', failOnStatusCode: false, body: { productId: 999, quantity: '1' } })
      .its('status').should('eq', 404);
    cy.request('/api/cart').its('body.items').should('be.empty');
  });

  it('TC-API-08 cart API calculates subtotal, discount and total', () => {
    cy.request('POST', '/api/cart/items', { productId: products.speaker.id, quantity: '1' });  //  99.99
    cy.request('POST', '/api/cart/items', { productId: products.mug.id, quantity: '2' });      //  25.00
    cy.request('POST', '/api/cart/discount', { code: 'SAVE10' }).its('body').then((cart) => {
      expect(cart.subtotal).to.eq(124.99);
      expect(cart.discount).to.eq(12.5);   // 12.499 rounded half-up to 12.50
      expect(cart.total).to.eq(112.49);
      expect(cart.itemCount).to.eq(3);
      expect(cart.discountCode).to.eq('SAVE10');
    });
  });
});
