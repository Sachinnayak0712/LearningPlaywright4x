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


<<<<<<< Updated upstream
<<<<<<< Updated upstream
Launches Chromium once and opens the same login URL twice. Each call to `browser.newContext()` creates an isolated session. If the admin signs in, their login cookie stays in the admin context. A second tab opened with `adminContext.newPage()` shares that session, while the viewer’s tab keeps its own. [See the two-user example.](tests/01_Playwright_Basic/02_multiple_context.ts)

With `@playwright/test`, each worker reuses a **browser**. Each test that requests the **page** fixture gets a fresh **context** and a tab to drive with actions such as `goto()` and `click()`. In library mode, your script manages that lifecycle.

---

# My Project

Project description goes here...

<!-- TREE_START -->
## 📁 Project Structure

* 📂 **[tests/](./tests/)**
  * 📂 **[01_Playwright_Basic/](./tests/01_Playwright_Basic/)**
    * 📄 [01_example.spec.ts](./tests/01_Playwright_Basic/01_example.spec.ts)
    * 📄 [02_multiple_context.ts](./tests/01_Playwright_Basic/02_multiple_context.ts)
    * 📄 [03_normal_test_pw.ts](./tests/01_Playwright_Basic/03_normal_test_pw.ts)
    * 📄 [04_tta-verify.spec.ts](./tests/01_Playwright_Basic/04_tta-verify.spec.ts)
  * 📂 **[02_Test+Annotations/](./tests/02_Test+Annotations/)**
    * 📄 [06_TTA_Annotations.spec.ts](./tests/02_Test+Annotations/06_TTA_Annotations.spec.ts)
    * 📄 [07_TTA_Describe.spec.ts](./tests/02_Test+Annotations/07_TTA_Describe.spec.ts)
  * 📂 **[03_Playwright_Codegen/](./tests/03_Playwright_Codegen/)**
    * 📄 [08_TTA_Cart_Codegen.spec.ts](./tests/03_Playwright_Codegen/08_TTA_Cart_Codegen.spec.ts)
  * 📂 **[04_Browser_BrowserContent_Page/](./tests/04_Browser_BrowserContent_Page/)**
    * 📄 [09_BCP_Exe.spec.ts](./tests/04_Browser_BrowserContent_Page/09_BCP_Exe.spec.ts)
    * 📄 [10_TC_TTA_Cart.spec.ts](./tests/04_Browser_BrowserContent_Page/10_TC_TTA_Cart.spec.ts)
  * 📂 **[05_Locator_Commands/](./tests/05_Locator_Commands/)**
    * 📄 [11_TC_Navigation.spec.ts](./tests/05_Locator_Commands/11_TC_Navigation.spec.ts)
    * 📄 [12_Project_VWO.spec.ts](./tests/05_Locator_Commands/12_Project_VWO.spec.ts)
  * 📄 [example.spec.ts](./tests/example.spec.ts)
* 📄 [.gitignore](./.gitignore)
* 📄 [package-lock.json](./package-lock.json)
* 📄 [package.json](./package.json)
* 📄 [playwright.config.ts](./playwright.config.ts)
* 📄 [README.md](./README.md)
<!-- TREE_END -->

## License
MIT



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
````
</details>

### `tests/02_Test+Annotations/07_TTA_Describe.spec.ts`
- **Overview:** 15 lines of code

<details>
<summary>View Source Code</summary>

````ts
import { test, expect } from '@playwright/test';

test.describe('Login Scenario of TTA Cart Page', () => {
    test('Enter URL', async ({ page }) => {
        await page.goto("https://app.thetestingacademy.com/playwright/")
    });

    test('Enter User and password', async ({ page }) => {
        await page.goto("https://app.thetestingacademy.com/playwright/")
    });

    test.fixme('Fix Text', async ({ page }) => {
        // This will never execute
    });

    test.skip('Skip test', async ({ page }) => {
        // This step will never execute
    });
});
````
</details>

### `tests/03_Playwright_Codegen/08_TTA_Cart_Codegen.spec.ts`
- **Overview:** 10 lines of code

<details>
<summary>View Source Code</summary>

````ts
import { test, expect } from '@playwright/test';

test('test', async ({ page }) => {
    await page.goto('https://app.thetestingacademy.com/playwright/ttacart/');
    await page.locator('[data-test="username"]').click();
    await page.locator('[data-test="username"]').fill('standard_user');
    await page.locator('[data-test="password"]').click();
    await page.locator('[data-test="password"]').fill('tta_secret');
    await page.locator('[data-test="login-button"]').click();
    await page.locator('[data-test="primary-header"]').getByText('TTACart').click();
});
````
</details>

### `tests/04_Browser_BrowserContent_Page/09_BCP_Exe.spec.ts`
- **Overview:** Functions/Methods: `run`

<details>
<summary>View Source Code</summary>

````ts
import { chromium, Browser, BrowserContext, Page } from "playwright";

async function run() {

    // LEVEL 1: Launch browser — heaviest operation, do it once
    let browser: Browser = await chromium.launch({ headless: false });
    console.log("Browser Launched", browser);
    // LEVEL 2: Create context — fresh session, isolated cookies
    let contextdetails: BrowserContext = await browser.newContext();
    console.log("Context created", contextdetails);
    // LEVEL 3: Open page — a tab inside the context
    let page: Page = await contextdetails.newPage();
    console.log("Page opened");
    // Cleanup - reverse oder
    await page.close();
    await contextdetails.close();
    await browser.close();
}
````
</details>

### `tests/04_Browser_BrowserContent_Page/10_TC_TTA_Cart.spec.ts`
- **Overview:** 26 lines of code

<details>
<summary>View Source Code</summary>

````ts
import { test, expect } from '@playwright/test'

test('TC with the with Full HD', async ({ browser }) => {

    const context = await browser.newContext({
        viewport: { width: 1920, height: 1080 },
        locale: 'fr-FR',
        timezoneId: 'Europe/Paris',
        geolocation: { latitude: 48.8566, longitude: 2.3522 },
        permissions: ['geolocation'],
    });
    const page = await context.newPage();
    await page.goto('https://app.vwo.com/#login');
    await context.close();


});


test('mobile context', async ({ browser }) => {
    const iPhone = {
        viewport: { width: 375, height: 667 },
        userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 14_0 like Mac OS X)',
        deviceScaleFactor: 2,
        isMobile: true,
        hasTouch: true,
    };
    const context = await browser.newContext(iPhone);
    const page = await context.newPage();
    await page.goto("https://app.vwo.com/#login");
    await context.close();
});
````
</details>

### `tests/05_Locator_Commands/11_TC_Navigation.spec.ts`
- **Overview:** 11 lines of code

<details>
<summary>View Source Code</summary>

````ts
import { test, expect } from '@playwright/test';

test('Verify the page loaded', async ({ page }) => {

    await page.goto(
        "https://app.thetestingacademy.com/playwright/multiple_element_filter",
        {
            timeout: 5500,
            waitUntil: 'load',
            referer: 'https://google.com'
        }
    )
});
````
</details>

### `tests/05_Locator_Commands/12_Project_VWO.spec.ts`
- **Overview:** Task 1- https://app.wingify.com, enter username,password, click submit.

<details>
<summary>View Source Code</summary>

````ts
// Task 1- https://app.wingify.com, enter username,password, click submit.
// Capture the error message and verify.

import { test, expect, Locator } from '@playwright/test';

test('Verify the error message in the wingify', async ({ page }) => {

    await page.goto("https://app.wingify.com/#/login");

    // CSS Selector -> id -> #value
    let userInput: Locator = page.locator("#login-username");
    await userInput.fill("abc@gmail.com");

    let passwordInput: Locator = page.locator("#login-password");
    await passwordInput.fill("123");

    let signInInput: Locator = page.locator("#js-login-btn");
    await signInInput.click();

    await page.waitForTimeout(3000);

    let error_element = page.locator("#js-notification-box-msg");
    let error_msg_text = await error_element.innerText();
    console.log(error_msg_text);

    await page.waitForTimeout(3000);

    // // Assertion - Verify
    expect(error_element).toContainText("Your email, password, IP address or location did not match");

});
````
</details>
<!-- FILES_DOC_END -->
