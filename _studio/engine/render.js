// Render jobs: PDFs (with overflow QA + form-field geometry) and PNG/JPG screenshots.
// usage: node render.js jobs.json
const { chromium } = require('playwright');
const fs = require('fs');

(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const browser = await chromium.launch();
  const report = [];
  for (const job of jobs) {
    const ctx = await browser.newContext({ viewport: { width: job.w || 1200, height: job.h || 900 }, deviceScaleFactor: job.scale || 1 });
    const page = await ctx.newPage();
    await page.goto('file://' + job.html, { waitUntil: 'load' });
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(job.wait || 150);
    if (job.pdf) {
      await page.emulateMedia({ media: 'print' });
      const qa = await page.evaluate(() => {
        const out = { overflow: [], clipped: 0, clippedSamples: [], pages: 0, fields: [] };
        const pages = [...document.querySelectorAll('.page')];
        out.pages = pages.length;
        pages.forEach((pg, i) => {
          const title = (pg.querySelector('h1') || {}).innerText || pg.className;
          const pr = pg.getBoundingClientRect();
          pg.querySelectorAll('.pc, .card-slot > *, .cv-body, .dv-body, .cert-frame').forEach(el => {
            if (el.scrollHeight > el.clientHeight + 2) out.overflow.push({ page: i + 1, title: title.slice(0, 60), by: el.scrollHeight - el.clientHeight });
          });
          // anything below the page footer edge
          const pc = pg.querySelector('.pc');
          if (pc) {
            const pcr = pc.getBoundingClientRect();
            [...pc.querySelectorAll('*')].forEach(ch => {
              const r = ch.getBoundingClientRect();
              if (r.height > 0 && r.bottom > pcr.bottom + 3 && getComputedStyle(ch).position !== 'absolute') {
                if (!out.overflow.find(o => o.page === i + 1)) out.overflow.push({ page: i + 1, title: title.slice(0, 60), by: Math.round(r.bottom - pcr.bottom) });
              }
            });
          }
          pg.querySelectorAll('.td, .cal-t, .card-slot .clip').forEach(el => {
            if (el.scrollHeight > el.clientHeight + 2 || el.scrollWidth > el.clientWidth + 2) {
              out.clipped++;
              if (out.clippedSamples.length < 8) out.clippedSamples.push({ page: i + 1, text: el.innerText.slice(0, 50) });
            }
          });
          pg.querySelectorAll('[data-field]').forEach((el, k) => {
            const r = el.getBoundingClientRect();
            if (r.width < 4 || r.height < 4) return;
            out.fields.push({ p: i, t: el.dataset.field, x: (r.left - pr.left) * 0.75, y: (r.top - pr.top) * 0.75, w: r.width * 0.75, h: r.height * 0.75 });
          });
        });
        return out;
      });
      await page.pdf({ path: job.pdf, preferCSSPageSize: true, printBackground: true });
      if (job.fields) fs.writeFileSync(job.fields, JSON.stringify(qa.fields));
      delete qa.fields;
      report.push({ pdf: job.pdf, ...qa });
    }
    if (job.png) {
      await page.screenshot({ path: job.png, fullPage: false, type: job.png.endsWith('.jpg') ? 'jpeg' : 'png', quality: job.png.endsWith('.jpg') ? 88 : undefined });
      report.push({ png: job.png });
    }
    await ctx.close();
  }
  await browser.close();
  fs.writeFileSync(process.argv[2].replace('.json', '.report.json'), JSON.stringify(report, null, 1));
})();
