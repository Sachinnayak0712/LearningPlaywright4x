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