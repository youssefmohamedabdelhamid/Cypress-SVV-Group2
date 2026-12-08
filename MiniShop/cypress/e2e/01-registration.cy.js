/// <reference types="cypress" />
// Module A - User Registration (REG-01..REG-06)
// Techniques: functional positive/negative testing, Equivalence Partitioning (EP),
// Boundary Value Analysis (BVA) - all data-driven from fixtures.
import passwordEp from '../fixtures/password-ep.json';
import passwordBva from '../fixtures/password-bva.json';
import emailEp from '../fixtures/email-ep.json';

/** Builds a password of exactly `length` characters that satisfies every other rule. */
const passwordOfLength = (length) => 'Aa1@' + 'x'.repeat(length - 4);

describe('Registration', () => {
  beforeEach(() => {
    cy.visit('/register');
  });

  it('TC-REG-01 [Positive] registers a new customer and redirects to login with a success message', () => {
    cy.fixture('users').then(({ newCustomer }) => {
      cy.fillRegistration({ ...newCustomer, confirmPassword: newCustomer.password });
      cy.getByCy('register-submit').click();

      cy.location('pathname').should('eq', '/login');
      cy.getByCy('flash-success')
        .should('be.visible')
        .and('contain', 'Registration successful')
        .and('contain', newCustomer.name);
      cy.getByCy('login-email').should('have.value', newCustomer.email);
    });
  });

  it('TC-REG-02 [Negative] rejects a duplicate e-mail address', () => {
    cy.fixture('users').then(({ demo }) => {
      cy.fillRegistration({ name: 'Another Demo', email: demo.email, password: 'Another@123', confirmPassword: 'Another@123' });
      cy.getByCy('register-submit').click();
      cy.location('pathname').should('eq', '/register');
      cy.getByCy('error-email').should('have.text', 'An account with this email already exists.');
    });
  });

  it('TC-REG-03 [Negative] treats e-mail addresses case-insensitively when checking duplicates', () => {
    cy.fillRegistration({ name: 'Upper Case', email: 'DEMO@MiniShop.TEST', password: 'Upper@1234', confirmPassword: 'Upper@1234' });
    cy.getByCy('register-submit').click();
    cy.getByCy('error-email').should('have.text', 'An account with this email already exists.');
  });

  it('TC-REG-04 [Negative] shows a required-field message for every empty field', () => {
    cy.getByCy('register-submit').click();
    cy.getByCy('form-error').should('be.visible');
    cy.getByCy('error-name').should('have.text', 'Name is required.');
    cy.getByCy('error-email').should('have.text', 'Email is required.');
    cy.getByCy('error-password').should('have.text', 'Password is required.');
    cy.getByCy('error-confirmPassword').should('have.text', 'Please confirm your password.');
  });

  it('TC-REG-05 [Negative] rejects a password confirmation that does not match', () => {
    cy.fillRegistration({ name: 'Mismatch User', email: 'mismatch@example.com', password: 'Match@1234', confirmPassword: 'Match@12345' });
    cy.getByCy('register-submit').click();
    cy.getByCy('error-confirmPassword').should('have.text', 'Passwords do not match.');
    cy.getByCy('error-password').should('not.exist');
  });

  it('TC-REG-06 [EP] rejects a name shorter than 2 characters (invalid partition of name length)', () => {
    cy.fillRegistration({ name: 'A', email: 'short.name@example.com', password: 'Short@1234', confirmPassword: 'Short@1234' });
    cy.getByCy('register-submit').click();
    cy.getByCy('error-name').should('have.text', 'Name must be between 2 and 50 characters.');
  });

  // ---- Equivalence Partitioning: e-mail format (one representative per invalid class) ----
  emailEp.invalid.forEach(({ id, email, partition }) => {
    it(`TC-REG-EMAIL ${id} [EP] rejects "${email}" (${partition})`, () => {
      cy.fillRegistration({ name: 'Email Tester', email, password: 'Email@1234', confirmPassword: 'Email@1234' });
      cy.getByCy('register-submit').click();
      cy.getByCy('error-email').should('have.text', 'Please enter a valid email address.');
    });
  });

  // ---- Equivalence Partitioning: password length (3 partitions) ----
  passwordEp.partitions.forEach(({ id, partition, password, length, valid }) => {
    it(`TC-REG-PWD ${id} [EP] password of ${length} chars - ${partition}`, () => {
      const email = `ep.${id.toLowerCase()}@example.com`;
      cy.fillRegistration({ name: 'EP Tester', email, password, confirmPassword: password });
      cy.getByCy('register-submit').click();
      if (valid) {
        cy.location('pathname').should('eq', '/login');
        cy.getByCy('flash-success').should('contain', 'Registration successful');
      } else {
        cy.location('pathname').should('eq', '/register');
        cy.getByCy('error-password').should('have.text', 'Password must be between 8 and 20 characters.');
      }
    });
  });

  // ---- Boundary Value Analysis: password length 7 / 8 / 9 / 19 / 20 / 21 ----
  passwordBva.values.forEach(({ id, length, valid, reason }) => {
    it(`TC-REG-PWD ${id} [BVA] password length ${length} is ${valid ? 'accepted' : 'rejected'} (${reason})`, () => {
      const password = passwordOfLength(length);
      expect(password).to.have.length(length); // guards the test data itself
      cy.fillRegistration({ name: 'BVA Tester', email: `bva.len${length}@example.com`, password, confirmPassword: password });
      cy.getByCy('register-submit').click();
      if (valid) {
        cy.location('pathname').should('eq', '/login');
      } else {
        cy.getByCy('error-password').should('have.text', 'Password must be between 8 and 20 characters.');
      }
    });
  });
});
