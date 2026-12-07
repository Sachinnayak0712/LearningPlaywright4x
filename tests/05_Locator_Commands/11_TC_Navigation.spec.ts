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