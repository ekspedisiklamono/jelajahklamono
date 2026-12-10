/* Dumps the site's data (window.KLM), the Indonesian UI strings (TEKS.id) and the logo SVG as JSON,
   for _alat/halaman.py. Usage: node _alat/data.js <site root> */
const fs = require('fs'), path = require('path');
const R = path.resolve(process.argv[2] || path.join(__dirname, '..'));
global.window = global; window.KLM = {};
for (const f of ['pengaturan.js', 'konten/tanaman.js', 'konten/pengetahuan.js', 'konten/artikel.js', 'konten/buku.js']) require(path.join(R, f));
const src = fs.readFileSync(path.join(R, 'assets/js/app.js'), 'utf8');
// cut a `var NAME = { ... }` literal out of app.js by matching braces, skipping string contents
function literal(nama) {
  const a = src.indexOf('{', src.indexOf('var ' + nama + ' = {'));
  let d = 0, q = null, k = a;
  for (; k < src.length; k++) {
    const c = src[k];
    if (q) { if (c === '\\') { k++; continue; } if (c === q) q = null; continue; }
    if (c === "'" || c === '"' || c === '`') { q = c; continue; }
    if (c === '/' && src[k + 1] === '/') { k = src.indexOf('\n', k); continue; }
    if (c === '/' && src[k + 1] === '*') { k = src.indexOf('*/', k) + 1; continue; }
    if (c === '{') d++;
    else if (c === '}' && --d === 0) break;
  }
  return src.slice(a, k + 1);
}
const TEKS = Function('return ' + literal('TEKS'))();
// travel info + FAQ shown on the Jelajah page; its answers mention the team e-mail
const INFO = Function('EMAIL', 'return ' + literal('INFO'))(window.KLM.pengaturan.emailTim || '');
const logo = (src.match(/function logoSVG\(\) \{[\s\S]*?return '([^']*)';/) || [])[1] || '';
process.stdout.write(JSON.stringify({ KLM: window.KLM, TEKS: TEKS.id, INFO, logo }));
