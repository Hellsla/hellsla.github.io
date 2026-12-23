// Captures for render.py: each figure at 360 and 1280 px, the contact sheet, and a label overlap check.
const fs = require("fs"), { chromium } = require("playwright");
(async () => {
  const br = await chromium.launch();
  for (const j of JSON.parse(fs.readFileSync(process.argv[2]))) {
    for (const width of [360, 1280]) {
      const pg = await br.newPage({ viewport: { width, height: 900 }, deviceScaleFactor: width === 360 ? 2 : 1 });
      await pg.goto(j.page); await pg.waitForTimeout(700);
      for (const n of j.names) await pg.locator("#" + n).screenshot({ path: `${j.dir}/${n}-${width}.png` });
      for (const line of await pg.evaluate(eval(j.check))) console.log(j.course, width, line);
      const over = await pg.evaluate(() => document.documentElement.scrollWidth - innerWidth);
      if (over > 0) console.log(j.course, width, "page overflow", over);
      await pg.close();
    }
    const pg = await br.newPage({ viewport: { width: 760, height: 900 } });
    await pg.goto(j.sheet); await pg.waitForTimeout(900);
    await pg.screenshot({ path: `${j.dir}/arkki-${j.course}.png`, fullPage: true }); await pg.close();
  }
  await br.close();
})();
