import { test, expect } from '@playwright/test'
import { readFileSync } from 'node:fs'

if (process.env.CHROMIUM_PATH) test.use({ launchOptions: { executablePath: process.env.CHROMIUM_PATH } })
const base = process.env.DASHBOARD_TEST_URL
test.skip(!base, 'Use a disposable dashboard profile')
test('offline quiz, simulation and Docker workshop', async ({ page }, info) => {
  const external = []
  const errors = []
  page.on('pageerror', (e) => errors.push(e.message))
  await page.route('**/*', (route) => {
    if (new URL(route.request().url()).origin === new URL(base).origin) return route.continue()
    external.push(route.request().url())
    return route.abort()
  })
  const click = (name) => page.getByRole('button', { name, exact: true }).click()
  await page.goto(base)
  await page.getByRole('button', { name: 'Original labs' }).click()
  await click('Open workshop')
  await click('Explore simulation')
  await click('Next step')
  await expect(page.getByText('Created.', { exact: true })).toBeVisible()
  await click('Running')
  await page.screenshot({ path: info.outputPath('simulation.png'), animations: 'disabled' })
  await click('Play')
  await click('Pause')
  await click('Reset simulation')
  await click('Quiz')
  await page.locator('.hintbox summary').click()
  await expect(page.locator('.hintbox p')).toBeVisible()
  const bank = JSON.parse(
    readFileSync('../../modules/04-docker-and-containers/quizzes/beginner.json', 'utf8'),
  )
  await page.screenshot({ path: info.outputPath('quiz.png') })
  for (const correct of [false, true]) {
    for (const [i, q] of bank.entries()) {
      await page
        .locator('.options button')
        .nth(correct ? q.answer : (q.answer + 1) % 3)
        .click()
      await click(i === bank.length - 1 ? 'Check answers' : 'Next')
      if (!correct && i === 0) {
        await page.reload()
        await expect(page.getByText('Question 2 of 6')).toBeVisible()
      }
    }
    await expect(page.locator('.score')).toHaveText(correct ? '100%' : '0%')
    await expect(page.locator('.feedback')).toHaveCount(6)
    if (!correct) await click('Try again')
  }
  await click('Intermediate')
  await page.locator('.tasklist button').filter({ hasText: 'Advanced' }).click()
  await expect(page.getByText('Question 1 of 7')).toBeVisible()
  await click('Workshop')
  await page.locator('.tasklist button').filter({ hasText: 'Incident simulator' }).click()
  await expect(page.locator('.evidence')).toBeVisible()
  await page.locator('.tasklist button').filter({ hasText: 'Practical exam' }).click()
  await expect(page.getByRole('button', { name: 'Submit exam' })).toBeDisabled()
  if (process.env.TEST_DOCKER === '1') {
    for (const option of ['api', '8000', 'Nginx only', 'Submit exam']) await click(option)
    await expect(page.locator('.score')).toHaveText('100%', { timeout: 60000 })
    await page.reload()
    await expect(page.getByText('Best 100% · 1 attempt', { exact: true })).toBeVisible()
    await page.locator('.history button').first().click()
    await expect(page.locator('.score')).toHaveText('100%')
  }
  await page.setViewportSize({ width: 390, height: 844 })
  await click('Quiz')
  await expect.poll(() => page.evaluate(() => document.documentElement.scrollWidth)).toBe(390)
  await page.screenshot({ path: info.outputPath('mobile-quiz.png') })
  expect(external).toEqual([])
  expect(errors).toEqual([])
})
