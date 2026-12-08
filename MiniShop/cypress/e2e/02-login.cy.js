/// <reference types="cypress" />
// Module B - User Login & Session (LOG-01..LOG-04)
describe('Login and session', () => {
  beforeEach(function () {
    cy.fixture('users').as('users'); // available as this.users inside function() tests
  });

  it('TC-LOG-01 [Positive] logs in with valid credentials and shows the user in the header', function () {
    const { demo } = this.users;
    cy.loginViaUi(demo.email, demo.password);
    cy.location('pathname').should('eq', '/');
    cy.getByCy('flash-success').should('have.text', `Welcome back, ${demo.name}!`);
    cy.getByCy('nav-user').should('have.text', demo.name);
    cy.getByCy('nav-login').should('not.exist');
  });

  it('TC-LOG-02 [Negative] rejects a wrong password with a generic message', function () {
    cy.loginViaUi(this.users.demo.email, 'Wrong@Pass1');
    cy.location('pathname').should('eq', '/login');
    cy.getByCy('login-error').should('have.text', 'Invalid email or password.');
    cy.getByCy('login-password').should('have.value', ''); // password is never echoed back
  });

  it('TC-LOG-03 [Negative] rejects an e-mail address that is not registered', () => {
    cy.loginViaUi('nobody@example.com', 'Nobody@123');
    cy.getByCy('login-error').should('have.text', 'Invalid email or password.');
  });

  it('TC-LOG-04 [Negative] validates empty e-mail and password fields', () => {
    cy.loginViaUi('', '');
    cy.getByCy('error-email').should('have.text', 'Email is required.');
    cy.getByCy('error-password').should('have.text', 'Password is required.');
    cy.getByCy('login-error').should('not.exist');
  });

  it('TC-LOG-05 [Positive] keeps the user logged in across pages and reloads (session)', function () {
    const { demo } = this.users;
    cy.loginByApi(demo.email, demo.password);
    cy.visit('/cart');
    cy.getByCy('nav-user').should('have.text', demo.name);
    cy.reload();
    cy.getByCy('nav-user').should('have.text', demo.name);
    cy.request('/api/auth/me').its('body.email').should('eq', demo.email);
  });

  it('TC-LOG-06 [Positive] logs out and ends the session', function () {
    const { demo } = this.users;
    cy.loginByApi(demo.email, demo.password);
    cy.visit('/');
    cy.getByCy('nav-logout').click();
    cy.location('pathname').should('eq', '/login');
    cy.getByCy('flash-success').should('have.text', 'You have been logged out.');
    cy.getByCy('nav-login').should('be.visible');
    cy.request({ url: '/api/auth/me', failOnStatusCode: false }).its('status').should('eq', 401);
  });
});
