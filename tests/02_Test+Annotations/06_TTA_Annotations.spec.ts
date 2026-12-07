import { test, expect } from '@playwright/test';
test("Verify", async ({ page }) => { });

test.skip('Checkout with PayPal', async ({ page }) => {
  // never executes
});

// Use test.only(...) temporarily to focus a test; remove .only before committing.
test('login as User', async ({ page }) => {
  // This runs with the rest of the suite, including on CI.
});

test.fail('Cart Check', async () => {
  expect(90).toBe(100);   // actually returns 90
});

test.fixme('Upload File', async () => {
  // skipped, but flagged as "needs fixing"
});

test('Regresstion Full Report', async () => {
  test.slow();
  console.log(test.info().timeout);   // 90000 instead of 30000
});

test('Mobile Layout', async ({ page, browserName }) => {
  test.fixme(browserName === 'webkit', 'Safari renders menu wrong');

  await page.goto("https://sdet.live");

});