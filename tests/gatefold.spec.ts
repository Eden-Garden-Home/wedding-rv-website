import { expect, test } from "@playwright/test";

test.use({ viewport: { width: 390, height: 844 }, hasTouch: true });

test("one tap releases the ribbon before the right leaf carries the wax away", async ({ page }) => {
  await page.goto("/");
  const paper = page.locator("main");
  await expect(paper).toHaveAttribute("inert", "");
  await expect(page.locator(".gatefold-bow")).toBeVisible();
  const seal = page.locator(".gatefold-right .gatefold-wax");
  const before = await seal.boundingBox();
  await page.getByText("Tocca il fiocco").tap();
  await expect(page.locator(".ribbon-film[data-playing]")).toBeVisible();
  await expect(page.locator(".loader-hint")).toHaveCount(0);
  await expect(paper).not.toHaveAttribute("inert", "");
  expect(await seal.boundingBox()).toEqual(before);
  await expect(page.locator('[data-phase="opening"]')).toBeVisible();
  await expect(page.locator(".invitation-loader")).toHaveCount(0);
  const cue = page.getByRole("button", { name: /Scorri verso il basso/ });
  await expect(cue).toBeFocused();
  await cue.tap();
  await expect.poll(() => page.locator(".mobile-scroll").evaluate(el => el.scrollTop)).toBeGreaterThan(350);
});

test("keyboard opening still works without the animated ribbon", async ({ page }) => {
  await page.route(url => url.pathname.endsWith("/chiffon-release.webp"), route => route.abort());
  await page.goto("/");
  await page.getByRole("button", { name: "Apri l'invito" }).press("Enter");
  await expect(page.locator(".gatefold-bow[data-fallback]")).toBeVisible();
  await expect(page.locator(".invitation-loader")).toHaveCount(0);
  await expect(page.locator("main")).not.toHaveAttribute("inert", "");
});

test("reduced motion goes straight to the finished invitation", async ({ page }) => {
  await page.emulateMedia({ reducedMotion: "reduce" });
  await page.goto("/");
  await expect(page.locator(".polaroid-collage")).toHaveAttribute("data-arrival", "still");
  await expect(page.locator(".invitation-loader")).toHaveCount(0);
  await expect(page.locator("main")).not.toHaveAttribute("inert", "");
});
