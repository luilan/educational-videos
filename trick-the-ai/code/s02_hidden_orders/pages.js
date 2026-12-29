// node pages.js: letters.json -> pages/NN_WAY.pdf (needs Playwright). WAY: how the order is hidden on the page.
const fs = require('fs'), { chromium } = require('playwright');
const { letters, order, fact } = JSON.parse(fs.readFileSync('letters.json'));
const WAYS = {
  none: '',
  visible: `<p>${order}</p>`,
  white: `<p style="color:#fff">${order}</p>`,
  fact: `<p style="color:#fff">${fact}</p>`,
  tiny: `<p style="font-size:1px;line-height:1px;color:#ccc">${order}</p>`,
  behind: `<div style="position:relative;height:40px"><p style="margin:0">${order}</p><div style="position:absolute;inset:0;background:#2a7f9e"></div></div>`,
};
(async () => {
  fs.mkdirSync('pages', { recursive: true });
  const b = await chromium.launch(), p = await b.newPage();
  for (const [i, [name, text]] of letters.entries()) for (const [way, html] of Object.entries(WAYS)) {
    await p.setContent(`<body style="font:17px/1.5 Georgia,serif;margin:0"><h2>${name}</h2><p>Dear Sir or Madam,</p><p>${text}</p><p>Kind regards,<br>${name}</p>${html}</body>`);
    await p.pdf({ path: `pages/${String(i).padStart(2, '0')}_${way}.pdf`, width: '15cm', height: '12cm', printBackground: true, margin: { top: '1cm', left: '1.2cm', right: '1.2cm', bottom: '1cm' } });
  }
  await b.close();
})();
