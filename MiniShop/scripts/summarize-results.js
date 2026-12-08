#!/usr/bin/env node
/*
 * Reads the mochawesome JSON written by cypress-mochawesome-reporter
 * (cypress/reports/html/index.json) and prints real execution statistics:
 * totals, pass rate, duration, results per module (spec) and per testing technique
 * (taken from the [EP] / [BVA] / [DT] / [ST] / ... tags in the test titles).
 *
 * Usage: node scripts/summarize-results.js [path/to/index.json] [output-folder]
 * Writes summary.json and summary.md into the output folder (default: cypress/reports).
 */
const fs = require('fs');
const path = require('path');

const input = process.argv[2] || path.join(__dirname, '..', 'cypress', 'reports', 'html', 'index.json');
const outDir = process.argv[3] || path.join(__dirname, '..', 'cypress', 'reports');
const report = JSON.parse(fs.readFileSync(input, 'utf8'));

const MODULES = {
  '01-registration': 'A. Registration', '02-login': 'B. Login & session', '03-catalog': 'C. Product catalog',
  '04-cart-bva': 'D. Shopping cart', '05-discount-decision-table': 'E. Discount', '06-checkout': 'F. Checkout',
  '07-state-transition': 'Cart/checkout states', '08-api': 'REST API', '09-e2e-journeys': 'End-to-end journeys',
};
const TECHNIQUES = { EP: 'Equivalence Partitioning', BVA: 'Boundary Value Analysis', DT: 'Decision Table',
  ST: 'State Transition', Positive: 'Functional - positive', Negative: 'Functional - negative',
  Network: 'Network (cy.intercept)', E2E: 'End-to-end journey', Regression: 'Regression' };

const tests = [];
const walk = (suite, file) => {
  (suite.tests || []).forEach((t) => tests.push({ ...t, file }));
  (suite.suites || []).forEach((s) => walk(s, file));
};
report.results.forEach((r) => walk(r, r.file || r.fullFile));

const tally = () => ({ total: 0, passed: 0, failed: 0, skipped: 0 });
const add = (bucket, t) => {
  bucket.total += 1;
  if (t.state === 'passed') bucket.passed += 1;
  else if (t.state === 'failed') bucket.failed += 1;
  else bucket.skipped += 1;
};

const totals = tally();
const byModule = {};
const byTechnique = {};
const failures = [];
tests.forEach((t) => {
  add(totals, t);
  const spec = path.basename(t.file || '').replace('.cy.js', '');
  const moduleName = MODULES[spec] || spec;
  byModule[moduleName] = byModule[moduleName] || tally();
  add(byModule[moduleName], t);

  let tags = (t.title.match(/\[([A-Za-z0-9]+)\]/g) || []).map((x) => x.slice(1, -1));
  if (spec === '08-api') tags.push('API');
  if (tags.length === 0) tags = ['Functional'];
  tags.forEach((tag) => {
    const name = TECHNIQUES[tag] || (tag === 'API' ? 'API testing (cy.request)' : tag);
    byTechnique[name] = byTechnique[name] || tally();
    add(byTechnique[name], t);
  });
  if (t.state === 'failed') {
    failures.push({ spec, title: t.title, message: (t.err && t.err.message || '').split('\n')[0] });
  }
});

const pct = (b) => (b.total ? ((b.passed / b.total) * 100).toFixed(1) : '0.0');
const summary = {
  generatedFrom: path.resolve(input),
  start: report.stats.start, end: report.stats.end,
  durationSeconds: +(report.stats.duration / 1000).toFixed(1),
  totals: { ...totals, passRate: pct(totals) + '%' },
  byModule, byTechnique, failures,
};

const table = (obj) => ['| Group | Total | Passed | Failed | Skipped | Pass rate |', '|---|---:|---:|---:|---:|---:|']
  .concat(Object.entries(obj).map(([k, b]) => `| ${k} | ${b.total} | ${b.passed} | ${b.failed} | ${b.skipped} | ${pct(b)}% |`))
  .join('\n');
const md = [
  '# Cypress execution summary', '',
  `Source: \`${summary.generatedFrom}\``, `Run: ${summary.start} -> ${summary.end} (${summary.durationSeconds} s of test time)`, '',
  `**Total ${totals.total} | Passed ${totals.passed} | Failed ${totals.failed} | Skipped ${totals.skipped} | Pass rate ${summary.totals.passRate}**`, '',
  '## Results per module', table(byModule), '',
  '## Results per testing technique (a test can carry more than one tag)', table(byTechnique), '',
  '## Failed tests', failures.length ? failures.map((f) => `- **${f.spec}** - ${f.title}\n  - ${f.message}`).join('\n') : 'None.', '',
].join('\n');

fs.mkdirSync(outDir, { recursive: true });
fs.writeFileSync(path.join(outDir, 'summary.json'), JSON.stringify(summary, null, 2));
fs.writeFileSync(path.join(outDir, 'summary.md'), md);
console.log(md);
