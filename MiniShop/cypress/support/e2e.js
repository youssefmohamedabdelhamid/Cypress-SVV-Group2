// Loaded before every spec file.
import 'cypress-mochawesome-reporter/register';
import './commands';

// Test isolation: every test starts from the same seeded database.
// (Cookies - and therefore the session cart and login - are cleared by Cypress testIsolation.)
beforeEach(() => {
  cy.resetDatabase();
});
