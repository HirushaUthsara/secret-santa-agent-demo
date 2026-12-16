import { test, expect } from "@playwright/test";

test("a person draws and sees only their own match", async ({ page }) => {
  await page.goto("/");
  await page.getByLabel("names").fill("Ana, Ben, Chen");
  await page.getByRole("button", { name: "Draw" }).click();
  const code = await page.getByTestId("code-Ana").innerText();
  await page.getByLabel("code").fill(code);
  await page.getByRole("button", { name: "Show my match" }).click();
  await expect(page.getByTestId("match")).toContainText(/^Ana, you give a gift to (Ben|Chen)$/);
});
