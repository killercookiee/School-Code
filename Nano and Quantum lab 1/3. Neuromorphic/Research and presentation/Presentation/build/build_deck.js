// build_deck.js : builds the talk from deck_spec.js into ../Neuromorphic_VO2_talk.pptx
//
//   cd Presentation/build && ./build.sh          (build, validate, render to PDF and PNG)
//
// The content lives in deck_spec.js (one object per slide); this file only holds the look:
// theme, layouts and the slide patterns. Change a colour or a size here and every slide follows.
const fs = require("fs");
const path = require("path");
const pptxgen = require("pptxgenjs");

const ASSETS = path.join(__dirname, "..", "assets");
const OUT = process.env.DECK_OUT || path.join(__dirname, "..", "Neuromorphic_VO2_talk.pptx");
const spec = require(process.env.DECK_SPEC || "./deck_spec.js");

// ---------------------------------------------------------------- theme
const THEME = {
  name: "VO2 neuromorphic talk",
  headFontFace: "Inter",
  bodyFontFace: "Inter",
  colors: {
    dk1: "13233A", lt1: "FFFFFF", dk2: "4A5568", lt2: "F3F5F8",
    accent1: "D55E00", accent2: "0072B2", accent3: "009E73", accent4: "E69F00", accent5: "56B4E9", accent6: "CC79A7",
    hlink: "0072B2", folHlink: "4A5568",
  },
};
const HEX = { ink: "13233A", slate: "4A5568", line: "CBD2DC", mist: "F3F5F8", paper: "FFFFFF", hot: "D55E00", cold: "0072B2", green: "009E73", amber: "E69F00", sky: "56B4E9", purple: "CC79A7", faint: "9AA5B4", inkSoft: "22364F" };

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE"; // 13.333 x 7.5 in
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
pres.title = spec.meta.title;
pres.author = spec.meta.author;
pres.subject = spec.meta.subject || "";
const S = pres.SchemeColor;
const C = { ink: S.text1, slate: S.text2, paper: S.background1, mist: S.background2, hot: S.accent1, cold: S.accent2, green: S.accent3, amber: S.accent4, sky: S.accent5, purple: S.accent6 };
const col = (name) => C[name] || HEX[name] || name;

// ---------------------------------------------------------------- geometry (inches)
const W = 13.333, H = 7.5, MX = 0.6;
const TITLE = { x: MX, y: 0.38, w: W - 2 * MX, h: 1.0 };
const BODY = { x: MX, y: 1.5, w: W - 2 * MX, h: 5.0 }; // content area: y 1.5 .. 6.5
const SRC_Y = 6.62, FOOT_Y = 7.02;

// ---------------------------------------------------------------- layouts
const detailKey = (d) => d.id || d.fig || (d.figs && d.figs[0] && (d.figs[0].file || d.figs[0])) || (d.items && d.items[0] && d.items[0].fig) || (d.rows ? "table:" + d.rows[0].join("|") : d.kind);
const DETAILS = fs.existsSync(path.join(__dirname, "slide_details.json")) ? JSON.parse(fs.readFileSync(path.join(__dirname, "slide_details.json"), "utf8")) : {};
const SECTIONS = spec.sections; // e.g. ["Motivation", "Background", "Methods", "Results", "Outlook"]
function trackerObjects(active) {
  // the section tracker of the footer: where we are in the talk
  const objs = [];
  let x = MX;
  SECTIONS.forEach((s) => {
    const w = 0.115 * s.length + 0.28;
    objs.push({ text: { text: s, options: { x, y: FOOT_Y, w, h: 0.3, margin: 0, fontSize: 10, bold: s === active, color: s === active ? C.ink : HEX.faint, align: "left", valign: "middle", isTextBox: true } } });
    x += w;
  });
  return objs;
}
const slideNo = { x: W - MX - 0.7, y: FOOT_Y, w: 0.7, h: 0.3, fontSize: 10, color: C.slate, align: "right", valign: "middle", margin: 0 };
const titlePh = (color) => ({ placeholder: { options: { name: "title", type: "title", x: TITLE.x, y: TITLE.y, w: TITLE.w, h: TITLE.h, margin: 0, fontSize: 28, bold: true, color, align: "left", valign: "top", fit: "none" }, text: "" } });

pres.defineSlideMaster({ title: "TITLE", background: { color: C.ink }, objects: [
  { placeholder: { options: { name: "title", type: "title", x: 0.75, y: 1.55, w: 6.6, h: 2.5, margin: 0, fontSize: 40, bold: true, color: C.paper, align: "left", valign: "top", fit: "none" }, text: "" } },
  { placeholder: { options: { name: "body", type: "body", x: 0.75, y: 4.15, w: 6.6, h: 0.9, margin: 0, fontSize: 20, color: HEX.line, align: "left", valign: "top" }, text: "" } },
] });
SECTIONS.concat(["Backup"]).forEach((sec) => {
  pres.defineSlideMaster({ title: `CONTENT_${sec}`, background: { color: C.paper }, objects: [titlePh(C.ink)].concat(sec === "Backup"
    ? [{ text: { text: "Backup", options: { x: MX, y: FOOT_Y, w: 2, h: 0.3, margin: 0, fontSize: 10, bold: true, color: HEX.faint, isTextBox: true } } }]
    : trackerObjects(sec)), slideNumber: slideNo });
});
pres.defineSlideMaster({ title: "DARK", background: { color: C.ink }, objects: [titlePh(C.paper)], slideNumber: Object.assign({}, slideNo, { color: HEX.line }) });

// ---------------------------------------------------------------- small helpers
function imgSize(file) {
  const b = fs.readFileSync(file);
  if (b.slice(1, 4).toString() === "PNG") return { w: b.readUInt32BE(16), h: b.readUInt32BE(20) };
  if (b[0] === 0xff && b[1] === 0xd8) { // JPEG: walk the segments to the start-of-frame
    let i = 2;
    while (i < b.length) {
      if (b[i] !== 0xff) { i++; continue; }
      const m = b[i + 1];
      if (m >= 0xc0 && m <= 0xcf && m !== 0xc4 && m !== 0xc8 && m !== 0xcc) return { w: b.readUInt16BE(i + 7), h: b.readUInt16BE(i + 5) };
      i += 2 + b.readUInt16BE(i + 2);
    }
  }
  throw new Error("cannot read the size of " + file);
}
function resolveAsset(f) {
  if (!f) return null;
  const p = path.isAbsolute(f) ? f : path.join(ASSETS, f);
  return fs.existsSync(p) ? p : null;
}
const missing = [];
// place an image inside a box, keeping its aspect ratio; align "c" (centre), "l", "r", "t", "b" combinable
function placeImage(slide, file, box, opt = {}) {
  let p = resolveAsset(file);
  if (!p && opt.fallback && resolveAsset(opt.fallback)) {
    missing.push(`${file} (shown instead: ${opt.fallback})`);
    p = resolveAsset(opt.fallback);
  }
  if (!p) {
    missing.push(file);
    slide.addShape(pres.shapes.RECTANGLE, { x: box.x, y: box.y, w: box.w, h: box.h, fill: { color: C.mist }, line: { color: HEX.line, width: 1, dashType: "dash" } });
    slide.addText("missing: " + file, { x: box.x, y: box.y, w: box.w, h: box.h, align: "center", valign: "middle", fontSize: 12, color: C.slate, isTextBox: true });
    return box;
  }
  const s = imgSize(p);
  const r = Math.min(box.w / s.w, box.h / s.h);
  const w = s.w * r, h = s.h * r;
  const a = opt.align || "c";
  const x = a.includes("l") ? box.x : a.includes("r") ? box.x + box.w - w : box.x + (box.w - w) / 2;
  const y = a.includes("t") ? box.y : a.includes("b") ? box.y + box.h - h : box.y + (box.h - h) / 2;
  slide.addImage({ path: p, x, y, w, h, altText: opt.alt || path.basename(file) });
  return { x, y, w, h };
}
// tiny markup -> runs:  **bold**  *italic*  _{sub}  ^{sup}  {hot:text} {cold:text} {green:text} {slate:text}
function runs(str, base = {}) {
  const out = [];
  const re = /\*\*(.+?)\*\*|\*(.+?)\*|_\{(.+?)\}|\^\{(.+?)\}|\{(hot|cold|green|amber|slate|ink|purple):(.+?)\}/g;
  let last = 0, m;
  const push = (text, o) => { if (text) out.push({ text, options: Object.assign({}, base, o) }); };
  while ((m = re.exec(str))) {
    push(str.slice(last, m.index), {});
    if (m[1] !== undefined) runs(m[1], Object.assign({}, base, { bold: true })).forEach((r) => out.push(r));
    else if (m[2] !== undefined) runs(m[2], Object.assign({}, base, { italic: true })).forEach((r) => out.push(r));
    // [round 2] subscript 25 % below the baseline (PowerPoint's own value) instead of the 40 % that pptxgenjs writes
    // for `subscript: true`: at 40 % the index hung far under its letter ("V  set"); pptxgenjs: baseline * 50 = -25000
    else if (m[3] !== undefined) push(m[3], { baseline: -500 });
    else if (m[4] !== undefined) push(m[4], { superscript: true });
    else runs(m[6], Object.assign({}, base, { color: col(m[5]), bold: base.bold !== false })).forEach((r) => out.push(r));
    last = re.lastIndex;
  }
  push(str.slice(last), {});
  return out.length ? out : [{ text: "", options: base }];
}
// several paragraphs (each a markup string, or {head, text}) -> one runs array with explicit paragraph breaks
function paragraphs(items, o = {}) {
  const size = o.fontSize || 18, gap = o.gap === undefined ? 10 : o.gap, out = [];
  const plain = items.every((it) => typeof it === "string");
  const paras = []; // each: {runs, after, bullet}
  items.forEach((it) => {
    if (typeof it === "string") paras.push({ rs: runs(it, { fontSize: size, color: o.color || C.ink }), after: gap, bullet: !!o.bullet && plain });
    else {
      paras.push({ rs: runs(it.head, { fontSize: size, color: o.color || C.ink, bold: true }), after: it.text ? 2 : gap, bullet: false });
      if (it.text) paras.push({ rs: runs(it.text, { fontSize: size - 2, color: o.sub || C.slate }), after: gap + 4, bullet: false });
    }
  });
  paras.forEach((p, i) => {
    p.rs.forEach((r, k) => {
      const opt = Object.assign({}, r.options, { paraSpaceAfter: p.after });
      if (p.bullet) opt.bullet = { indent: 18 };
      if (k === p.rs.length - 1 && i < paras.length - 1) opt.breakLine = true;
      out.push({ text: r.text, options: opt });
    });
  });
  return out;
}
function textBox(slide, content, box, o = {}) {
  const arr = Array.isArray(content) ? content : runs(content, { fontSize: o.fontSize || 18, color: o.color || C.ink, bold: !!o.bold });
  slide.addText(arr, Object.assign({ x: box.x, y: box.y, w: box.w, h: box.h, margin: 0, valign: "top", align: "left", isTextBox: true, fit: "none" }, o.box || {}));
}
// the take-home sentence of a slide: a tinted rounded card at the bottom of the content area
function takeaway(slide, text, y = 5.78, h = 0.72) {
  slide.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: BODY.x, y, w: BODY.w, h, rectRadius: 0.08, fill: { color: C.mist }, line: { color: C.mist, width: 0 }, objectName: "Takeaway card" });
  slide.addText(runs(text, { fontSize: 18, color: C.ink, bold: true }), { x: BODY.x + 0.3, y, w: BODY.w - 0.6, h, margin: 0, valign: "middle", align: "left", isTextBox: true, fit: "none", objectName: "Takeaway" });
}
function statCard(slide, card, box) {
  slide.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: box.x, y: box.y, w: box.w, h: box.h, rectRadius: 0.08, fill: { color: C.mist }, line: { color: C.mist, width: 0 } });
  const size = card.size || 30, vh = Math.min(box.h * 0.5, (size / 72) * 1.3 + 0.08);
  slide.addText(runs(card.value, { fontSize: size, bold: true, color: col(card.color || "hot") }), { x: box.x + 0.2, y: box.y + 0.1, w: box.w - 0.4, h: vh, margin: 0, valign: "middle", align: "left", isTextBox: true, fit: "none" });
  slide.addText(runs(card.label, { fontSize: card.labelSize || 14, color: C.slate }), { x: box.x + 0.2, y: box.y + 0.1 + vh, w: box.w - 0.4, h: box.h - vh - 0.18, margin: 0, valign: "top", align: "left", isTextBox: true, fit: "none" });
}
function sourceLine(slide, text, dark) {
  if (!text) return;
  slide.addText(runs(text, { fontSize: 10, color: dark ? HEX.line : C.slate }), { x: MX, y: SRC_Y, w: W - 2 * MX, h: 0.32, margin: 0, valign: "middle", align: "left", isTextBox: true, fit: "none", objectName: "Sources" });
}
function caption(slide, text, box) {
  if (!text) return;
  slide.addText(runs(text, { fontSize: box.size || 12, color: C.slate }), { x: box.x, y: box.y, w: box.w, h: box.h, margin: 0, valign: "top", align: box.align || "left", isTextBox: true, fit: "none" });
}

// ---------------------------------------------------------------- slide patterns
const P = {};
P.title = (s, d) => {
  s.addText(d.title, { placeholder: "title" });
  s.addText(d.subtitle || "", { placeholder: "body" });
  textBox(s, paragraphs(d.lines, { fontSize: d.linesSize || 16, color: HEX.line, gap: 4 }), { x: 0.75, y: d.linesY || 5.25, w: 6.6, h: 1.6 });
  const figs = d.figs || (d.fig ? [d.fig] : []);
  if (figs.length) {
    // a white panel on the right, so that pictures with a white background sit cleanly on the dark slide;
    // `figs` stacks several pictures (each gets the same share of the height)
    s.addShape(pres.shapes.RECTANGLE, { x: 7.75, y: 0, w: W - 7.75, h: H, fill: { color: C.paper }, line: { color: C.paper, width: 0 } });
    const top = 0.45, bot = 6.85, g = 0.3, hh = (bot - top - (figs.length - 1) * g) / figs.length;
    figs.forEach((f, i) => placeImage(s, f, { x: 7.95, y: top + i * (hh + g), w: W - 7.95 - 0.2, h: hh }, { align: d.figAlign || "c" }));
  }
  if (d.figCredit) s.addText(d.figCredit, { x: 7.95, y: 6.95, w: W - 7.95 - 0.3, h: 0.28, margin: 0, fontSize: 10, color: figs.length ? C.slate : HEX.faint, align: "right", isTextBox: true });
};
P.contents = (s, d) => {
  const n = d.items.length, rowH = Math.min(0.95, 4.8 / n), x0 = BODY.x, wText = d.fig ? 6.6 : BODY.w;
  d.items.forEach((it, i) => {
    const y = BODY.y + 0.1 + i * rowH;
    s.addShape(pres.shapes.OVAL, { x: x0, y: y + 0.05, w: 0.56, h: 0.56, fill: { color: i === d.active ? C.hot : C.ink }, line: { color: C.paper, width: 0 } });
    s.addText(String(i + 1), { x: x0, y: y + 0.05, w: 0.56, h: 0.56, margin: 0, align: "center", valign: "middle", fontSize: 16, bold: true, color: C.paper, isTextBox: true });
    s.addText(runs(it.head, { fontSize: 20, bold: true, color: C.ink }), { x: x0 + 0.8, y, w: wText - 0.8, h: 0.36, margin: 0, valign: "top", isTextBox: true, fit: "none" });
    s.addText(runs(it.text || "", { fontSize: 14, color: C.slate }), { x: x0 + 0.8, y: y + 0.37, w: wText - 0.8, h: 0.34, margin: 0, valign: "top", isTextBox: true, fit: "none" });
  });
  // [finishing pass] `figX` (in, default 7.6): where the picture box starts; a smaller value gives the picture more width
  const fx = d.figX || 7.6;
  if (d.fig) placeImage(s, d.fig, { x: fx, y: BODY.y, w: W - MX - fx, h: 4.9 });
};
// text beside one figure
P.figure_text = (s, d) => {
  const hasTake = !!d.takeaway, bottom = hasTake ? 5.6 : 6.45;
  const fw = d.figW || 7.0, gap = 0.45, tw = BODY.w - fw - gap;
  const left = d.side === "left";
  const fbox = { x: left ? BODY.x : BODY.x + tw + gap, y: BODY.y, w: fw, h: bottom - BODY.y - (d.figCaption ? 0.4 : 0) };
  const tbox = { x: left ? BODY.x + fw + gap : BODY.x, y: BODY.y + 0.05, w: tw, h: bottom - BODY.y - 0.05 };
  const placed = placeImage(s, d.fig, fbox, { align: d.figAlign || "c", alt: d.alt, fallback: d.figFallback });
  if (d.figCaption) caption(s, d.figCaption, { x: fbox.x, y: placed.y + placed.h + 0.06, w: fbox.w, h: 0.36, align: "center" });
  let ty = tbox.y;
  if (d.textFig) { // a second, smaller picture at the top of the text column: {file, h, caption}
    const tf = placeImage(s, d.textFig.file, { x: tbox.x, y: BODY.y, w: tw, h: d.textFig.h || 2.4 }, { align: "lt" });
    if (d.textFig.caption) caption(s, d.textFig.caption, { x: tbox.x, y: tf.y + tf.h + 0.06, w: tw, h: 0.3 });
    ty = tf.y + tf.h + (d.textFig.caption ? 0.5 : 0.25);
  }
  if (d.cards) {
    const ch = d.cardH || 1.0, cg = 0.18;
    d.cards.forEach((c, i) => statCard(s, c, { x: tbox.x, y: ty + i * (ch + cg), w: tbox.w, h: ch }));
    ty += d.cards.length * (ch + cg) + 0.1;
  }
  if (d.points) textBox(s, paragraphs(d.points, { fontSize: d.fontSize || 18, bullet: d.bullets !== false && d.points.length > 1, gap: d.gap === undefined ? 12 : d.gap }), { x: tbox.x, y: ty, w: tbox.w, h: bottom - ty });
  if (hasTake) takeaway(s, d.takeaway);
};
// one wide figure under the title; optional cards in a column on the right
P.wide_figure = (s, d) => {
  const hasTake = !!d.takeaway, bottom = hasTake ? 5.6 : 6.45;
  const cw = d.cards ? (d.cardW || 3.1) : 0, gap = d.cards ? 0.4 : 0;
  const fbox = { x: BODY.x, y: BODY.y, w: BODY.w - cw - gap, h: bottom - BODY.y - (d.figCaption ? 0.4 : 0) };
  const placed = placeImage(s, d.fig, fbox, { align: d.figAlign || "c", alt: d.alt, fallback: d.figFallback });
  if (d.figCaption) caption(s, d.figCaption, { x: fbox.x, y: placed.y + placed.h + 0.06, w: fbox.w, h: 0.36, align: "center" });
  if (d.cards) {
    const n = d.cards.length, cg = 0.2, ch = Math.min(d.cardH || 1.25, (bottom - BODY.y - (n - 1) * cg) / n);
    d.cards.forEach((c, i) => statCard(s, c, { x: BODY.x + BODY.w - cw, y: BODY.y + i * (ch + cg), w: cw, h: ch }));
  }
  if (hasTake) takeaway(s, d.takeaway);
};
// two figures side by side, each with a short heading and caption
P.two_figures = (s, d) => {
  const hasTake = !!d.takeaway, bottom = hasTake ? 5.6 : 6.45;
  const gap = 0.5, ratio = d.split || 0.5, w1 = (BODY.w - gap) * ratio, w2 = BODY.w - gap - w1;
  const boxes = [{ x: BODY.x, w: w1 }, { x: BODY.x + w1 + gap, w: w2 }];
  d.figs.forEach((f, i) => {
    let y = BODY.y;
    if (f.head) { s.addText(runs(f.head, { fontSize: 16, bold: true, color: C.ink }), { x: boxes[i].x, y, w: boxes[i].w, h: 0.36, margin: 0, valign: "top", isTextBox: true, fit: "none" }); y += 0.42; }
    const capH = f.caption ? (d.capH || 0.62) : 0;
    const placed = placeImage(s, f.file, { x: boxes[i].x, y, w: boxes[i].w, h: bottom - y - capH }, { align: "ct", alt: f.alt, fallback: f.fallback });
    if (f.caption) caption(s, f.caption, { x: boxes[i].x, y: placed.y + placed.h + 0.08, w: boxes[i].w, h: capH - 0.08 });
  });
  if (hasTake) takeaway(s, d.takeaway);
};
// a row of big-number cards, with an optional figure or points underneath
P.stats = (s, d) => {
  const n = d.cards.length, gap = 0.3, cw = (BODY.w - (n - 1) * gap) / n, ch = d.cardH || 1.45;
  d.cards.forEach((c, i) => statCard(s, Object.assign({ size: 32 }, c), { x: BODY.x + i * (cw + gap), y: BODY.y, w: cw, h: ch }));
  const hasTake = !!d.takeaway, bottom = hasTake ? 5.6 : 6.45, y = BODY.y + ch + 0.3;
  if (d.fig && d.points) {
    const fw = d.figW || 6.4;
    placeImage(s, d.fig, { x: BODY.x + BODY.w - fw, y, w: fw, h: bottom - y });
    textBox(s, paragraphs(d.points, { fontSize: d.fontSize || 17, bullet: d.points.length > 1 }), { x: BODY.x, y: y + 0.05, w: BODY.w - fw - 0.4, h: bottom - y });
  } else if (d.fig) placeImage(s, d.fig, { x: BODY.x, y, w: BODY.w, h: bottom - y });
  else if (d.points) textBox(s, paragraphs(d.points, { fontSize: d.fontSize || 18, bullet: d.points.length > 1 }), { x: BODY.x, y: y + 0.05, w: BODY.w, h: bottom - y });
  if (hasTake) takeaway(s, d.takeaway);
};
// a native table (first row is the header), optional figure on the right
P.table = (s, d) => {
  const hasTake = !!d.takeaway, fw = d.fig ? (d.figW || 4.6) : 0, gap = d.fig ? 0.4 : 0, tw = BODY.w - fw - gap;
  const fs_ = d.fontSize || 14;
  const rows = d.rows.map((r, i) => r.map((cell, j) => ({
    text: runs(String(cell), { fontSize: fs_, bold: i === 0 || (d.boldFirstCol && j === 0), color: i === 0 ? C.paper : C.ink }),
    options: { fill: { color: i === 0 ? HEX.ink : i % 2 === 0 ? HEX.mist : HEX.paper }, valign: "middle", align: j === 0 ? "left" : (d.align || "left"), margin: [0.05, 0.12, 0.05, 0.12] },
  })));
  const colW = d.colW ? d.colW.map((f) => f * tw) : undefined;
  s.addTable(rows, { x: BODY.x, y: BODY.y, w: tw, colW, rowH: d.rowH || 0.46, border: { type: "solid", pt: 0.75, color: HEX.line }, fontFace: "Inter" });
  if (d.fig) placeImage(s, d.fig, { x: BODY.x + tw + gap, y: BODY.y, w: fw, h: (hasTake ? 5.6 : 6.45) - BODY.y }, { align: "ct" });
  if (d.note) caption(s, d.note, { x: BODY.x, y: d.noteY || 5.2, w: tw, h: 0.4, size: d.noteSize });
  if (hasTake) takeaway(s, d.takeaway);
};
// the summary: result tiles with a thumbnail each, and an outlook line
P.summary = (s, d) => {
  const n = d.items.length, gap = 0.3, cw = (BODY.w - (n - 1) * gap) / n, hasTake = !!d.takeaway, bottom = hasTake ? 5.6 : 6.45;
  const imgH = d.imgH || 2.2;
  d.items.forEach((it, i) => {
    const x = BODY.x + i * (cw + gap);
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: BODY.y, w: cw, h: bottom - BODY.y, rectRadius: 0.08, fill: { color: C.mist }, line: { color: C.mist, width: 0 } });
    if (it.fig) placeImage(s, it.fig, { x: x + 0.15, y: BODY.y + 0.15, w: cw - 0.3, h: imgH }, { fallback: it.fallback });
    s.addText(runs(it.head, { fontSize: 16, bold: true, color: C.ink }), { x: x + 0.2, y: BODY.y + imgH + 0.3, w: cw - 0.4, h: 0.62, margin: 0, valign: "top", isTextBox: true, fit: "none" });
    s.addText(runs(it.text, { fontSize: 14, color: C.slate }), { x: x + 0.2, y: BODY.y + imgH + 0.95, w: cw - 0.4, h: bottom - BODY.y - imgH - 1.05, margin: 0, valign: "top", isTextBox: true, fit: "none" });
  });
  if (hasTake) takeaway(s, d.takeaway);
};
// icon-free rows: a bold head and a line of text, optional figure on the right
P.rows = (s, d) => {
  const hasTake = !!d.takeaway, bottom = hasTake ? 5.6 : 6.45, fw = d.fig ? (d.figW || 5.2) : 0, gap = d.fig ? 0.45 : 0, tw = BODY.w - fw - gap;
  const n = d.items.length, rg = 0.16, rh = Math.min(1.2, (bottom - BODY.y - (n - 1) * rg) / n);
  d.items.forEach((it, i) => {
    const y = BODY.y + i * (rh + rg);
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: BODY.x, y, w: tw, h: rh, rectRadius: 0.08, fill: { color: C.mist }, line: { color: C.mist, width: 0 } });
    s.addText(runs(it.head, { fontSize: d.headSize || 17, bold: true, color: col(it.color || "ink") }), { x: BODY.x + 0.25, y, w: (d.headW || 0.32) * tw - 0.25, h: rh, margin: 0, valign: "middle", isTextBox: true, fit: "none" });
    s.addText(runs(it.text, { fontSize: d.fontSize || 15, color: C.ink }), { x: BODY.x + (d.headW || 0.32) * tw + 0.1, y, w: (1 - (d.headW || 0.32)) * tw - 0.3, h: rh, margin: 0, valign: "middle", isTextBox: true, fit: "none" });
  });
  if (d.fig) placeImage(s, d.fig, { x: BODY.x + tw + gap, y: BODY.y, w: fw, h: bottom - BODY.y });
  if (hasTake) takeaway(s, d.takeaway);
};
// closing slide on the dark background: acknowledgements and references
P.closing = (s, d) => {
  const half = (BODY.w - 0.6) / 2;
  s.addText(runs(d.leftHead, { fontSize: 18, bold: true, color: HEX.amber }), { x: BODY.x, y: BODY.y, w: half, h: 0.4, margin: 0, isTextBox: true });
  textBox(s, paragraphs(d.left, { fontSize: d.leftSize || 16, color: C.paper, sub: HEX.line, gap: d.leftGap === undefined ? 9 : d.leftGap }), { x: BODY.x, y: BODY.y + 0.5, w: half, h: 4.7 });
  s.addText(runs(d.rightHead, { fontSize: 18, bold: true, color: HEX.amber }), { x: BODY.x + half + 0.6, y: BODY.y, w: half, h: 0.4, margin: 0, isTextBox: true });
  textBox(s, paragraphs(d.right, { fontSize: d.refSize || 12, color: HEX.line, gap: d.refGap === undefined ? 5 : d.refGap }), { x: BODY.x + half + 0.6, y: BODY.y + 0.5, w: half, h: 4.7 });
};

// ---------------------------------------------------------------- build
let current = null;
spec.slides.forEach((d, i) => {
  const sec = d.section || "Backup";
  if (sec !== current) { pres.addSection({ title: sec }); current = sec; }
  const dark = d.kind === "title" || d.kind === "closing" || d.dark;
  const master = d.kind === "title" ? "TITLE" : dark ? "DARK" : `CONTENT_${SECTIONS.includes(sec) ? sec : "Backup"}`;
  const s = pres.addSlide({ masterName: master, sectionTitle: sec });
  if (d.kind !== "title") s.addText(runs(d.title, {}), { placeholder: "title" });
  if (!P[d.kind]) throw new Error(`slide ${i + 1}: unknown kind ${d.kind}`);
  P[d.kind](s, d);
  sourceLine(s, d.source, dark);
  // [26 Nov] slide_details.json: the detailed explanations per slide (key: see detailKey), appended to the notes field
  const det = DETAILS[detailKey(d)];
  const detText = det ? "\n\n===== EXPLANATIONS (for questions; not to be read out) =====\n" + det.sections.map(([h, t]) => h.toUpperCase() + "\n" + t).join("\n\n") : "";
  if (d.notes || detText) s.addNotes((d.notes || "") + detText);
});

(async () => {
  await pres.writeFile({ fileName: OUT });
  const { applyTheme } = require(path.join(__dirname, "lib", "apply_theme.js")); // writes the theme colours into the file
  await applyTheme(OUT, THEME);
  console.log(`wrote ${OUT}: ${spec.slides.length} slides`);
  if (missing.length) console.log("MISSING ASSETS: " + [...new Set(missing)].join(", "));
})();
