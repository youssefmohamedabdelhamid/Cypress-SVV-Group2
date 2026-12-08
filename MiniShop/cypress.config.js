const { defineConfig } = require('cypress');

module.exports = defineConfig({
  // HTML report (mochawesome) with embedded failure screenshots -> cypress/reports/html/index.html
  reporter: 'cypress-mochawesome-reporter',
  reporterOptions: {
    reportDir: 'cypress/reports/html',
    reportPageTitle: 'MiniShop - Cypress Test Report (SVV Group 2)',
    charts: true,
    embeddedScreenshots: true,
    inlineAssets: true,
    saveJson: true,
    videoOnFailOnly: false,
  },

  video: true,                    // record an .mp4 per spec in `cypress run` (headless) mode
  videosFolder: 'cypress/videos',
  screenshotOnRunFailure: true,   // automatic screenshot when a test fails
  screenshotsFolder: 'cypress/screenshots',
  trashAssetsBeforeRuns: true,

  viewportWidth: 1280,
  viewportHeight: 800,
  defaultCommandTimeout: 6000,    // upper bound for automatic retry-ability (not a fixed wait)
  retries: { runMode: 0, openMode: 0 }, // no automatic re-runs: a flaky test must stay visible

  e2e: {
    baseUrl: 'http://localhost:8080',
    specPattern: 'cypress/e2e/**/*.cy.js',
    supportFile: 'cypress/support/e2e.js',
    testIsolation: true,          // fresh cookies/localStorage (= new session & empty cart) per test
    setupNodeEvents(on, config) {
      require('cypress-mochawesome-reporter/plugin')(on);
      return config;
    },
  },
});
