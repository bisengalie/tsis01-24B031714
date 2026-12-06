const pptxgen = require('pptxgenjs');
const { applyTheme } = require('/root/.claude/skills/synced/a308d142-5f0f-4c98-b0f7-8440337d47d2_c0b19b24-0f64-4d84-bf11-95919bd48064/pptx/scripts/apply_theme.js');
const EV = '/home/claude/tsis01-24B031714/docs/evidence/';
const THEME = { name: 'TSIS Teal', headFontFace: 'Cambria', bodyFontFace: 'Calibri',
  colors: { dk1: '1A1A1A', lt1: 'FFFFFF', dk2: '0F5E5E', lt2: 'EEF5F5', accent1: '0F5E5E', accent2: '2A9D8F', accent3: 'E9C46A', accent4: '264653', accent5: 'F4A261', accent6: '8AB17D', hlink: '0F5E5E', folHlink: '264653' } };
const pres = new pptxgen(); pres.layout = 'LAYOUT_16x9'; pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
const C = pres.SchemeColor;
pres.defineSlideMaster({ title: 'DARK', background: { color: C.text2 }, objects: [
  { placeholder: { options: { name: 'title', type: 'title', x: 0.6, y: 1.5, w: 8.8, h: 1.4, fontSize: 40, bold: true, color: C.background1, fontFace: 'Cambria' }, text: '' } },
  { placeholder: { options: { name: 'body', type: 'body', x: 0.6, y: 3.0, w: 8.8, h: 1.6, fontSize: 18, color: C.background2 }, text: '' } } ] });
pres.defineSlideMaster({ title: 'CONTENT', background: { color: C.background1 }, slideNumber: { x: 9.2, y: 5.2, fontSize: 10, color: C.text2 }, objects: [
  { placeholder: { options: { name: 'title', type: 'title', x: 0.5, y: 0.3, w: 9, h: 0.8, fontSize: 30, bold: true, color: C.text2, fontFace: 'Cambria' }, text: '' } },
  { text: { text: 'TSIS #01 · Bissengali Yerassyl', options: { x: 0.5, y: 5.2, w: 5, h: 0.3, fontSize: 10, color: '4A4A4A' } } } ] });
const card = (s, x, y, w, h, head, body, n) => {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.1, fill: { color: C.background2 }, line: { color: 'D5E5E5', width: 1 }, objectName: 'card' + n });
  s.addText(head, { x: x + 0.15, y: y + 0.1, w: w - 0.3, h: 0.4, fontSize: 16, bold: true, color: C.text2, isTextBox: true, margin: 0 });
  s.addText(body, { x: x + 0.15, y: y + 0.55, w: w - 0.3, h: h - 0.65, fontSize: 14, color: C.text1, valign: 'top', isTextBox: true, margin: 0 });
};
const circ = (s, x, y, t) => { s.addShape(pres.shapes.OVAL, { x, y, w: 0.5, h: 0.5, fill: { color: C.accent1 } }); s.addText(t, { x, y, w: 0.5, h: 0.5, align: 'center', valign: 'middle', fontSize: 14, bold: true, color: C.background1, isTextBox: true, margin: 0 }); };
let s;
pres.addSection({ title: 'Intro' });
s = pres.addSlide({ masterName: 'DARK', sectionTitle: 'Intro' });
s.addText('Vibe-Coded Personal Website', { placeholder: 'title' });
s.addText('TSIS #01 · Software Engineering (CSCI2208)\nBissengali Yerassyl · 24B031714 · Tue, 16 - 19', { placeholder: 'body' });
s.addNotes('Title slide. Project: three-language personal website built with Claude and a documented engineering process.');

s = pres.addSlide({ masterName: 'CONTENT', sectionTitle: 'Intro' });
s.addText('Summary of the report', { placeholder: 'title' });
[['17', 'requirements\n10 FR · 7 NFR'], ['10', 'acceptance criteria\nfrom 8 user stories'], ['21', 'automated checks\n(Playwright, Chrome)'], ['10', 'AI review findings\n7 acc · 2 corr · 1 rej']].forEach((v, i) => {
  const x = 0.5 + i * 2.3; s.addText(v[0], { x, y: 1.4, w: 2.1, h: 1.0, fontSize: 54, bold: true, color: C.accent1, fontFace: 'Cambria', align: 'center', isTextBox: true });
  s.addText(v[1], { x, y: 2.45, w: 2.1, h: 0.8, fontSize: 14, color: C.text1, align: 'center', isTextBox: true }); });
s.addText('Static single page in Kazakh, Russian and English, hosted on InfinityFree over HTTPS, source in a public GitHub repository tagged v1.0.', { x: 0.5, y: 3.6, w: 9, h: 0.9, fontSize: 16, color: C.text1, isTextBox: true });

pres.addSection({ title: 'History' });
s = pres.addSlide({ masterName: 'CONTENT', sectionTitle: 'History' });
s.addText('Development history', { placeholder: 'title' });
const steps = [['1', 'Requirements', 'Audience, scope, FR/NFR, user stories, backlog'], ['2', 'Design', 'Sitemap, wireframes, Mermaid UML, decisions'], ['3', 'Vibe coding', 'Claude generated v1 from the initial prompt'], ['4', 'Testing', 'Run 1: 15 PASS / 5 FAIL, fixes'], ['5', 'Review', 'Agentic review R-01…R-10'], ['6', 'Launch', 'InfinityFree upload, tag v1.0']];
steps.forEach((st, i) => { const col = i % 3, row = Math.floor(i / 3); const x = 0.5 + col * 3.05, y = 1.35 + row * 1.85;
  circ(s, x, y, st[0]); s.addText(st[1], { x: x + 0.6, y, w: 2.3, h: 0.5, fontSize: 18, bold: true, color: C.text2, valign: 'middle', isTextBox: true, margin: 0 });
  s.addText(st[2], { x, y: y + 0.6, w: 2.85, h: 0.9, fontSize: 14, color: C.text1, valign: 'top', isTextBox: true, margin: 0 }); });

pres.addSection({ title: 'Features' });
s = pres.addSlide({ masterName: 'CONTENT', sectionTitle: 'Features' });
s.addText('Key features', { placeholder: 'title' });
card(s, 0.5, 1.3, 4.3, 1.7, 'Three languages', 'KK / RU / EN buttons on every page; html lang, title and meta follow; choice remembered', 1);
card(s, 5.2, 1.3, 4.3, 1.7, 'Responsive', 'No horizontal scroll from 320 to 1920 px; mobile menu with aria-expanded', 2);
card(s, 0.5, 3.2, 4.3, 1.7, 'Accessible', 'Skip link, visible focus, label-in-name, contrast ≥ 7:1, reduced motion', 3);
card(s, 5.2, 3.2, 4.3, 1.7, 'Safe by design', 'No forms or login, strict CSP, HTTPS only, no private data, 42 KB total', 4);

s = pres.addSlide({ masterName: 'CONTENT', sectionTitle: 'Features' });
s.addText('The website on desktop and mobile', { placeholder: 'title' });
s.addImage({ path: EV + 't01_kk_desktop.png', x: 0.5, y: 1.3, w: 6.0, h: 3.75, sizing: { type: 'cover', w: 6.0, h: 3.75 }, altText: 'Website in Kazakh on desktop' });
s.addImage({ path: EV + 't07_mobile_ru.png', x: 7.0, y: 1.3, w: 1.9, h: 3.75, sizing: { type: 'cover', w: 1.9, h: 3.75 }, altText: 'Website in Russian at 375 px' });

pres.addSection({ title: 'Challenges' });
s = pres.addSlide({ masterName: 'CONTENT', sectionTitle: 'Challenges' });
s.addText('Challenges and how I solved them', { placeholder: 'title' });
card(s, 0.5, 1.3, 2.9, 3.6, 'AI invents facts', 'Kept placeholders for major, school and contact until I entered real data myself', 5);
card(s, 3.55, 1.3, 2.9, 3.6, 'Weak tests', 'Two test-script bugs and a weak AC-01 check found with debugging and testing agents', 6);
card(s, 6.6, 1.3, 2.9, 3.6, 'Free hosting limits', 'No HSTS or custom headers; CSP via meta tag, .htaccess for 404 and HTTPS', 7);

s = pres.addSlide({ masterName: 'CONTENT', sectionTitle: 'Challenges' });
s.addText('Agentic code review decisions', { placeholder: 'title' });
s.addChart(pres.charts.BAR, [{ name: 'Findings', labels: ['Accepted', 'Corrected', 'Rejected'], values: [7, 2, 1] }], { x: 0.5, y: 1.3, w: 4.5, h: 3.6, barDir: 'bar', chartColors: ['0F5E5E', '2A9D8F', 'E9C46A'], showValue: true, dataLabelPosition: 'outEnd', showLegend: false, valGridLine: { color: 'E3E6E6', size: 1 }, catGridLine: { style: 'none' }, catAxisLabelFontFace: '+mn-lt', valAxisLabelFontFace: '+mn-lt', dataLabelFontFace: '+mn-lt', catAxisLabelFontSize: 12, valAxisLabelFontSize: 10, showTitle: true, title: 'R-01 … R-10', titleFontFace: '+mn-lt', titleFontSize: 14 });
s.addText([{ text: 'Accepted: ', options: { bold: true } }, { text: 'clipped focus ring, label-in-name, .htaccess 404 + HTTPS, print styles, attribute allow-list', options: { breakLine: true } },
  { text: 'Corrected: ', options: { bold: true } }, { text: 'security headers (object-src yes, HSTS no), scroll padding', options: { breakLine: true } },
  { text: 'Rejected: ', options: { bold: true } }, { text: 'removing English no-JS fallback (design decision DD-02)' }], { x: 5.3, y: 1.4, w: 4.2, h: 3.4, fontSize: 14, color: C.text1, paraSpaceAfter: 10, valign: 'top', isTextBox: true });

pres.addSection({ title: 'Conclusion' });
s = pres.addSlide({ masterName: 'DARK', sectionTitle: 'Conclusion' });
s.addText('Result and next step', { placeholder: 'title' });
s.addText('A small, verified, three-language site with full traceability from requirements to deployment.\nNext: per-language URLs and automatic tests on every push.', { placeholder: 'body' });
(async () => { await pres.writeFile({ fileName: 'submission/05_presentation.pptx' }); await applyTheme('submission/05_presentation.pptx', THEME); console.log('done'); })();
