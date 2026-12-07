# Learning Playwright 4x

Hands-on Playwright examples in TypeScript, built step by step while learning the framework. The lesson folders in [tests/](tests/) cover test basics, annotations, code generation, browser contexts, and navigation.

## Setup

```bash
git clone https://github.com/PramodDutta/LearningPlaywright4x.git
cd LearningPlaywright4x
npm install
npx playwright install
```

## How browsers, contexts, and pages fit together


Launches Chromium once and opens the same login URL twice. Each call to `browser.newContext()` creates an isolated session. If the admin signs in, their login cookie stays in the admin context. A second tab opened with `adminContext.newPage()` shares that session, while the viewer’s tab keeps its own. [See the two-user example.](tests/01_Playwright_Basic/02_multiple_context.ts)

With `@playwright/test`, each worker reuses a **browser**. Each test that requests the **page** fixture gets a fresh **context** and a tab to drive with actions such as `goto()` and `click()`. In library mode, your script manages that lifecycle.

---

## Latest Push Details



<!-- PUSH_DETAILS_START -->
- **Last Updated:** 2026-12-06 08:02 UTC
- **Commit:** [`64c0e94`](https://github.com/Sachinnayak0712/LearningPlaywright4x/commit/64c0e94f022638c606635c11b6b0bf736f11b649) — Merge branch 'main' of https://github.com/Sachinnayak0712/LearningPlaywright4x
- **Author:** @Sachinnayak0712
- **Files Changed:** `None`
<!-- PUSH_DETAILS_END -->



## Repository Files & Code Breakdown

<!-- FILES_DOC_START -->
### `playwright.config.ts`
- **Overview:** 

<details>
<summary>View Source Code</summary>

````ts
import { defineConfig, devices } from '@playwright/test';

/**
 * Read environment variables from file.
 * https://github.com/motdotla/dotenv
 */
// import dotenv from 'dotenv';
// import path from 'path';
// dotenv.config({ path: path.resolve(__dirname, '.env') });

/**
 * See https://playwright.dev/docs/test-configuration.
 */
export default defineConfig({
  testDir: './tests',
  /* Run tests in files in parallel */
  fullyParallel: true,
  /* Fail the build on CI if you accidentally left test.only in the source code. */
  forbidOnly: !!process.env.CI,
  /* Retry on CI only */
  retries: process.env.CI ? 2 : 0,
  /* Opt out of parallel tests on CI. */
  workers: process.env.CI ? 1 : undefined,
  /* Reporter to use. See https://playwright.dev/docs/test-reporters */
  reporter: 'html',
  /* Shared settings for all the projects below. See https://playwright.dev/docs/api/class-testoptions. */
  use: {
    /* Base URL to use in actions like `await page.goto('')`. */
    // baseURL: 'http://localhost:3000',

    /* Collect trace when retrying the failed test. See https://playwright.dev/docs/trace-viewer */
    trace: 'on-first-retry',
  },

  /* Configure projects for major browsers */
  projects: [
    {
      name: 'chromium',
      use: { ...devices['Desktop Chrome'] },
    },

    // {
    //   name: 'firefox',
    //   use: { ...devices['Desktop Firefox'] },
    // },

    // {
    //   name: 'webkit',
    //   use: { ...devices['Desktop Safari'] },
    // },

    /* Test against mobile viewports. */
    // {
    //   name: 'Mobile Chrome',
    //   use: { ...devices['Pixel 5'] },
    // },
    // {
    //   name: 'Mobile Safari',
    //   use: { ...devices['iPhone 12'] },
    // },

    /* Test against branded browsers. */
    // {
    //   name: 'Microsoft Edge',
    //   use: { ...devices['Desktop Edge'], channel: 'msedge' },
    // },
    // {
    //   name: 'Google Chrome',
    //   use: { ...devices['Desktop Chrome'], channel: 'chrome' },
    // },
  ],

  /* Run your local dev server before starting the tests */
  // webServer: {
  //   command: 'npm run start',
  //   url: 'http://localhost:3000',
  //   reuseExistingServer: !process.env.CI,
  // },
});
````
</details>

### `tests/example.spec.ts`
- **Overview:** Expect a title "to contain" a substring.

<details>
<summary>View Source Code</summary>

````ts
import { test, expect } from '@playwright/test';

test('has title', async ({ page }) => {
  await page.goto('https://playwright.dev/');

  // Expect a title "to contain" a substring.
  await expect(page).toHaveTitle(/Playwright/);
});

test('get started link', async ({ page }) => {
  await page.goto('https://playwright.dev/');

  // Click the get started link.
  await page.getByRole('link', { name: 'Get started' }).click();

  // Expects page to have a heading with the name of Installation.
  await expect(page.getByRole('heading', { name: 'Installation' })).toBeVisible();
});
````
</details>

## 01. First test with the Playwright Test runner

### `tests/01_Playwright_Basic/01_example.spec.ts`
- **Overview:** Browser, Context -> page

<details>
<summary>View Source Code</summary>

````ts
import { test, expect } from '@playwright/test';

test('has title', async ({ page }) => {
  // Browser, Context -> page
  await page.goto('https://playwright.dev/');
  await expect(page).toHaveTitle(/Playwright/);
});
````
</details>

## 02. Multiple browser contexts (two users, one browser)

### `tests/01_Playwright_Basic/02_multiple_context.ts`
- **Overview:** Functions/Methods: `nultiUserTest`

<details>
<summary>View Source Code</summary>

````ts
import{chromium} from "playwright";

async function nultiUserTest(){
    let browser = await chromium.launch({headless:false});

    let adminContext = await browser.newContext();
    let adminPage = await adminContext.newPage();
    await adminPage.goto("https://app.vwo.com/login");
    console.log("admin: on lgin page");

    let viewerContext = await browser.newContext();
    let viewerPage = await viewerContext.newPage();
    await viewerPage.goto("https://app.vwo.com/login");
    console.log("viewer: on login page");

    await adminContext.close();
    await viewerContext.close();
    await browser.close();
}
````
</details>

What you learn:
- One browser can host many contexts, each with its own cookies and storage.
- Ideal for multi-role scenarios (admin + viewer, buyer + seller, chat between two users) without launching two browsers.
- `headless: false` opens a visible browser window.


## 03. Plain Playwright library (manual lifecycle)

### `tests/01_Playwright_Basic/03_normal_test_pw.ts`
- **Overview:** Functions/Methods: `run`

<details>
<summary>View Source Code</summary>

````ts
import { chromium, Browser, BrowserContext, Page } from "playwright";

async function run() {
        let browser: Browser = await chromium.launch( {headless :false});
        let context: BrowserContext = await browser.newContext();
        let page = await context.newPage();
         await page.goto("https://example.com");
         console.log("Title:", await page.title());
        // Cleanup — reverse order
        await page.close();
        await context.close();
        await browser.close();
}

run();
````
</details>

What you learn:
- Using Playwright as a library, without the test runner.
- The types `Browser`, `BrowserContext`, `Page`.
- Clean up in reverse order: page, then context, then browser.


### `tests/01_Playwright_Basic/04_tta-verify.spec.ts`
- **Overview:** 4 lines of code

<details>
<summary>View Source Code</summary>

````ts
import { test, expect} from '@playwright/test'

test('Verify the TheTestingAcademy works',async ({ page }) => {
      await page.goto("https://sdet.live");
});
````
</details>

### `tests/02_Test+Annotations/06_TTA_Annotations.spec.ts`
- **Overview:** never executes

<details>
<summary>View Source Code</summary>

````ts
import { test, expect} from '@playwright/test';

test("Verify", async({page})=>{});


test.skip('checkout with PayPal', async ({ page }) => {
  // never executes
});

// Use test.only(...) temporarily to focus a test; remove .only before committing.
test('login as Pramod', async ({ page }) => {
  // This runs with the rest of the suite, including on CI.
});

test.fail('cart total is wrong, BUG-451', async () => {
  expect(90).toBe(100);   // actually returns 90
});

test.fixme('upload 2GB file', async () => {
  // skipped, but flagged as "needs fixing"
});

test('full regression report', async () => {
  test.slow();
  console.log(test.info().timeout);   // 90000 instead of 30000
});

test('mobile layout', async ({ page, browserName }) => {
  test.fixme(browserName === 'webkit', 'Safari renders menu wrong');

  await page.goto("https://sdet.live");

});
````
</details>
<!-- FILES_DOC_END -->
