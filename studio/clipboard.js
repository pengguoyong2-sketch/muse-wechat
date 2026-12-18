// SPDX-License-Identifier: AGPL-3.0-or-later
async function copyRich(node, plain, notify, rawHtml) {
  const raw = typeof rawHtml === "string" && rawHtml.trim() ? rawHtml.trim() : node.innerHTML.trim();
  // Expand empty SMIL elements for HTML importers that ignore XML self-closing syntax.
  let source = raw;
  if (typeof document.createElement === "function" && /<(svg|img)\b/i.test(raw)) {
    const box = document.createElement("template");
    box.innerHTML = raw;
    for (const el of box.content.querySelectorAll("span img, span svg")) {
      if (el.style.display === "block") {
        el.style.display = "inline-block";
        el.style.verticalAlign = "middle";
      }
      const wrap = el.parentElement;
      alignMotionWord(el);
      if (wrap.tagName === "SPAN" && wrap.style.display === "block") {
        wrap.style.display = "inline-block";
      }
    }
    source = box.innerHTML;
  }
  source=source.replace(/<section\b[^>]*\brole="checkbox"[^>]*>/g,s=>s.replace(/ (?:role|tabindex|aria-label|aria-checked)="[^"]*"/g,"").replace(/cursor: pointer;/g,""));
  const html = source.replace(/<(animateTransform|animateMotion|animate|set)\b([^<>]*?)\s*\/>/gi,
    "<$1$2></$1>").replace(/<svg\b(?![^>]*\bxmlns=)/gi, '<svg xmlns="http://www.w3.org/2000/svg"');
  const success = () => notify("富文本已复制，请在「动图助手」回贴核验，并用手机预览。");
  const selection = getSelection();
  const range = document.createRange();
  range.selectNodeContents(node);
  selection.removeAllRanges();
  selection.addRange(range);
  let written = false;

  function copy(event) {
    if (!event.clipboardData) return;
    event.clipboardData.setData("text/html", html);
    event.clipboardData.setData("text/plain", plain);
    event.preventDefault();
    written = true;
  }
  document.addEventListener("copy", copy);
  try {
    if (document.execCommand("copy") && written) {
      selection.removeAllRanges();
      return success();
    }
  } catch {} finally {
    document.removeEventListener("copy", copy);
  }
  try {
    const item = new ClipboardItem({
      "text/html": new Blob([html], {
        type: "text/html"
      }),
      "text/plain": new Blob([plain], {
        type: "text/plain"
      })
    });
    await navigator.clipboard.write([item]);
    selection.removeAllRanges();
    return success();
  } catch {}
  if(typeof document.createElement==="function" && html.includes("data:image/gif")){
    const dlg=document.createElement("dialog"), content=document.createElement("div");
    content.innerHTML=html;
    const close=document.createElement("button");close.textContent="关闭";
    close.onclick=()=>dlg.close();dlg.onclose=()=>dlg.remove();
    dlg.append("已选中 GIF 版，请按 ⌘C 或 Ctrl+C 复制。",close,content);
    document.body.append(dlg);dlg.showModal();
    range.selectNodeContents(content);selection.removeAllRanges();selection.addRange(range);
  }
  notify("自动复制失败，已选中正文，请按 ⌘C 或 Ctrl+C 手动复制");
}
const museGIF = (()=>{const exports={}; /* gifenc 1.0.3
The MIT License (MIT)
Copyright (c) 2017 Matt DesLauriers

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM,
DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR
OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE
OR OTHER DEALINGS IN THE SOFTWARE.

*/
var __defProp = Object.defineProperty;
var __markAsModule = (target) => __defProp(target, "__esModule", {value: true});
var __export = (target, all) => {
  for (var name in all)
    __defProp(target, name, {get: all[name], enumerable: true});
};

// src/index.js
__markAsModule(exports);
__export(exports, {
  GIFEncoder: () => GIFEncoder,
  applyPalette: () => applyPalette,
  default: () => src_default,
  nearestColor: () => nearestColor,
  nearestColorIndex: () => nearestColorIndex,
  nearestColorIndexWithDistance: () => nearestColorIndexWithDistance,
  prequantize: () => prequantize,
  quantize: () => quantize,
  snapColorsToPalette: () => snapColorsToPalette
});

// src/constants.js
var constants_default = {
  signature: "GIF",
  version: "89a",
  trailer: 59,
  extensionIntroducer: 33,
  applicationExtensionLabel: 255,
  graphicControlExtensionLabel: 249,
  imageSeparator: 44,
  signatureSize: 3,
  versionSize: 3,
  globalColorTableFlagMask: 128,
  colorResolutionMask: 112,
  sortFlagMask: 8,
  globalColorTableSizeMask: 7,
  applicationIdentifierSize: 8,
  applicationAuthCodeSize: 3,
  disposalMethodMask: 28,
  userInputFlagMask: 2,
  transparentColorFlagMask: 1,
  localColorTableFlagMask: 128,
  interlaceFlagMask: 64,
  idSortFlagMask: 32,
  localColorTableSizeMask: 7
};

// src/stream.js
function createStream(initialCapacity = 256) {
  let cursor = 0;
  let contents = new Uint8Array(initialCapacity);
  return {
    get buffer() {
      return contents.buffer;
    },
    reset() {
      cursor = 0;
    },
    bytesView() {
      return contents.subarray(0, cursor);
    },
    bytes() {
      return contents.slice(0, cursor);
    },
    writeByte(byte) {
      expand(cursor + 1);
      contents[cursor] = byte;
      cursor++;
    },
    writeBytes(data, offset = 0, byteLength = data.length) {
      expand(cursor + byteLength);
      for (let i = 0; i < byteLength; i++) {
        contents[cursor++] = data[i + offset];
      }
    },
    writeBytesView(data, offset = 0, byteLength = data.byteLength) {
      expand(cursor + byteLength);
      contents.set(data.subarray(offset, offset + byteLength), cursor);
      cursor += byteLength;
    }
  };
  function expand(newCapacity) {
    var prevCapacity = contents.length;
    if (prevCapacity >= newCapacity)
      return;
    var CAPACITY_DOUBLING_MAX = 1024 * 1024;
    newCapacity = Math.max(newCapacity, prevCapacity * (prevCapacity < CAPACITY_DOUBLING_MAX ? 2 : 1.125) >>> 0);
    if (prevCapacity != 0)
      newCapacity = Math.max(newCapacity, 256);
    const oldContents = contents;
    contents = new Uint8Array(newCapacity);
    if (cursor > 0)
      contents.set(oldContents.subarray(0, cursor), 0);
  }
}

// src/lzwEncode.js
var BITS = 12;
var DEFAULT_HSIZE = 5003;
var MASKS = [
  0,
  1,
  3,
  7,
  15,
  31,
  63,
  127,
  255,
  511,
  1023,
  2047,
  4095,
  8191,
  16383,
  32767,
  65535
];
function lzwEncode(width, height, pixels, colorDepth, outStream = createStream(512), accum = new Uint8Array(256), htab = new Int32Array(DEFAULT_HSIZE), codetab = new Int32Array(DEFAULT_HSIZE)) {
  const hsize = htab.length;
  const initCodeSize = Math.max(2, colorDepth);
  accum.fill(0);
  codetab.fill(0);
  htab.fill(-1);
  let cur_accum = 0;
  let cur_bits = 0;
  const init_bits = initCodeSize + 1;
  const g_init_bits = init_bits;
  let clear_flg = false;
  let n_bits = g_init_bits;
  let maxcode = (1 << n_bits) - 1;
  const ClearCode = 1 << init_bits - 1;
  const EOFCode = ClearCode + 1;
  let free_ent = ClearCode + 2;
  let a_count = 0;
  let ent = pixels[0];
  let hshift = 0;
  for (let fcode = hsize; fcode < 65536; fcode *= 2) {
    ++hshift;
  }
  hshift = 8 - hshift;
  outStream.writeByte(initCodeSize);
  output(ClearCode);
  const length = pixels.length;
  for (let idx = 1; idx < length; idx++) {
    next_block: {
      const c = pixels[idx];
      const fcode = (c << BITS) + ent;
      let i = c << hshift ^ ent;
      if (htab[i] === fcode) {
        ent = codetab[i];
        break next_block;
      }
      const disp = i === 0 ? 1 : hsize - i;
      while (htab[i] >= 0) {
        i -= disp;
        if (i < 0)
          i += hsize;
        if (htab[i] === fcode) {
          ent = codetab[i];
          break next_block;
        }
      }
      output(ent);
      ent = c;
      if (free_ent < 1 << BITS) {
        codetab[i] = free_ent++;
        htab[i] = fcode;
      } else {
        htab.fill(-1);
        free_ent = ClearCode + 2;
        clear_flg = true;
        output(ClearCode);
      }
    }
  }
  output(ent);
  output(EOFCode);
  outStream.writeByte(0);
  return outStream.bytesView();
  function output(code) {
    cur_accum &= MASKS[cur_bits];
    if (cur_bits > 0)
      cur_accum |= code << cur_bits;
    else
      cur_accum = code;
    cur_bits += n_bits;
    while (cur_bits >= 8) {
      accum[a_count++] = cur_accum & 255;
      if (a_count >= 254) {
        outStream.writeByte(a_count);
        outStream.writeBytesView(accum, 0, a_count);
        a_count = 0;
      }
      cur_accum >>= 8;
      cur_bits -= 8;
    }
    if (free_ent > maxcode || clear_flg) {
      if (clear_flg) {
        n_bits = g_init_bits;
        maxcode = (1 << n_bits) - 1;
        clear_flg = false;
      } else {
        ++n_bits;
        maxcode = n_bits === BITS ? 1 << n_bits : (1 << n_bits) - 1;
      }
    }
    if (code == EOFCode) {
      while (cur_bits > 0) {
        accum[a_count++] = cur_accum & 255;
        if (a_count >= 254) {
          outStream.writeByte(a_count);
          outStream.writeBytesView(accum, 0, a_count);
          a_count = 0;
        }
        cur_accum >>= 8;
        cur_bits -= 8;
      }
      if (a_count > 0) {
        outStream.writeByte(a_count);
        outStream.writeBytesView(accum, 0, a_count);
        a_count = 0;
      }
    }
  }
}
var lzwEncode_default = lzwEncode;

// src/rgb-packing.js
function rgb888_to_rgb565(r, g, b) {
  return r << 8 & 63488 | g << 2 & 992 | b >> 3;
}
function rgba8888_to_rgba4444(r, g, b, a) {
  return r >> 4 | g & 240 | (b & 240) << 4 | (a & 240) << 8;
}
function rgb888_to_rgb444(r, g, b) {
  return r >> 4 << 8 | g & 240 | b >> 4;
}

// src/pnnquant2.js
function clamp(value, min, max) {
  return value < min ? min : value > max ? max : value;
}
function sqr(value) {
  return value * value;
}
function find_nn(bins, idx, hasAlpha) {
  var nn = 0;
  var err = 1e100;
  const bin1 = bins[idx];
  const n1 = bin1.cnt;
  const wa = bin1.ac;
  const wr = bin1.rc;
  const wg = bin1.gc;
  const wb = bin1.bc;
  for (var i = bin1.fw; i != 0; i = bins[i].fw) {
    const bin = bins[i];
    const n2 = bin.cnt;
    const nerr2 = n1 * n2 / (n1 + n2);
    if (nerr2 >= err)
      continue;
    var nerr = 0;
    if (hasAlpha) {
      nerr += nerr2 * sqr(bin.ac - wa);
      if (nerr >= err)
        continue;
    }
    nerr += nerr2 * sqr(bin.rc - wr);
    if (nerr >= err)
      continue;
    nerr += nerr2 * sqr(bin.gc - wg);
    if (nerr >= err)
      continue;
    nerr += nerr2 * sqr(bin.bc - wb);
    if (nerr >= err)
      continue;
    err = nerr;
    nn = i;
  }
  bin1.err = err;
  bin1.nn = nn;
}
function create_bin() {
  return {
    ac: 0,
    rc: 0,
    gc: 0,
    bc: 0,
    cnt: 0,
    nn: 0,
    fw: 0,
    bk: 0,
    tm: 0,
    mtm: 0,
    err: 0
  };
}
function create_bin_list(data, format) {
  const bincount = format === "rgb444" ? 4096 : 65536;
  const bins = new Array(bincount);
  const size = data.length;
  if (format === "rgba4444") {
    for (let i = 0; i < size; ++i) {
      const color = data[i];
      const a = color >> 24 & 255;
      const b = color >> 16 & 255;
      const g = color >> 8 & 255;
      const r = color & 255;
      const index = rgba8888_to_rgba4444(r, g, b, a);
      let bin = index in bins ? bins[index] : bins[index] = create_bin();
      bin.rc += r;
      bin.gc += g;
      bin.bc += b;
      bin.ac += a;
      bin.cnt++;
    }
  } else if (format === "rgb444") {
    for (let i = 0; i < size; ++i) {
      const color = data[i];
      const b = color >> 16 & 255;
      const g = color >> 8 & 255;
      const r = color & 255;
      const index = rgb888_to_rgb444(r, g, b);
      let bin = index in bins ? bins[index] : bins[index] = create_bin();
      bin.rc += r;
      bin.gc += g;
      bin.bc += b;
      bin.cnt++;
    }
  } else {
    for (let i = 0; i < size; ++i) {
      const color = data[i];
      const b = color >> 16 & 255;
      const g = color >> 8 & 255;
      const r = color & 255;
      const index = rgb888_to_rgb565(r, g, b);
      let bin = index in bins ? bins[index] : bins[index] = create_bin();
      bin.rc += r;
      bin.gc += g;
      bin.bc += b;
      bin.cnt++;
    }
  }
  return bins;
}
function quantize(rgba, maxColors, opts = {}) {
  const {
    format = "rgb565",
    clearAlpha = true,
    clearAlphaColor = 0,
    clearAlphaThreshold = 0,
    oneBitAlpha = false
  } = opts;
  if (!rgba || !rgba.buffer) {
    throw new Error("quantize() expected RGBA Uint8Array data");
  }
  if (!(rgba instanceof Uint8Array) && !(rgba instanceof Uint8ClampedArray)) {
    throw new Error("quantize() expected RGBA Uint8Array data");
  }
  const data = new Uint32Array(rgba.buffer);
  let useSqrt = opts.useSqrt !== false;
  const hasAlpha = format === "rgba4444";
  const bins = create_bin_list(data, format);
  const bincount = bins.length;
  const bincountMinusOne = bincount - 1;
  const heap = new Uint32Array(bincount + 1);
  var maxbins = 0;
  for (var i = 0; i < bincount; ++i) {
    const bin = bins[i];
    if (bin != null) {
      var d = 1 / bin.cnt;
      if (hasAlpha)
        bin.ac *= d;
      bin.rc *= d;
      bin.gc *= d;
      bin.bc *= d;
      bins[maxbins++] = bin;
    }
  }
  if (sqr(maxColors) / maxbins < 0.022) {
    useSqrt = false;
  }
  var i = 0;
  for (; i < maxbins - 1; ++i) {
    bins[i].fw = i + 1;
    bins[i + 1].bk = i;
    if (useSqrt)
      bins[i].cnt = Math.sqrt(bins[i].cnt);
  }
  if (useSqrt)
    bins[i].cnt = Math.sqrt(bins[i].cnt);
  var h, l, l2;
  for (i = 0; i < maxbins; ++i) {
    find_nn(bins, i, false);
    var err = bins[i].err;
    for (l = ++heap[0]; l > 1; l = l2) {
      l2 = l >> 1;
      if (bins[h = heap[l2]].err <= err)
        break;
      heap[l] = h;
    }
    heap[l] = i;
  }
  var extbins = maxbins - maxColors;
  for (i = 0; i < extbins; ) {
    var tb;
    for (; ; ) {
      var b1 = heap[1];
      tb = bins[b1];
      if (tb.tm >= tb.mtm && bins[tb.nn].mtm <= tb.tm)
        break;
      if (tb.mtm == bincountMinusOne)
        b1 = heap[1] = heap[heap[0]--];
      else {
        find_nn(bins, b1, false);
        tb.tm = i;
      }
      var err = bins[b1].err;
      for (l = 1; (l2 = l + l) <= heap[0]; l = l2) {
        if (l2 < heap[0] && bins[heap[l2]].err > bins[heap[l2 + 1]].err)
          l2++;
        if (err <= bins[h = heap[l2]].err)
          break;
        heap[l] = h;
      }
      heap[l] = b1;
    }
    var nb = bins[tb.nn];
    var n1 = tb.cnt;
    var n2 = nb.cnt;
    var d = 1 / (n1 + n2);
    if (hasAlpha)
      tb.ac = d * (n1 * tb.ac + n2 * nb.ac);
    tb.rc = d * (n1 * tb.rc + n2 * nb.rc);
    tb.gc = d * (n1 * tb.gc + n2 * nb.gc);
    tb.bc = d * (n1 * tb.bc + n2 * nb.bc);
    tb.cnt += nb.cnt;
    tb.mtm = ++i;
    bins[nb.bk].fw = nb.fw;
    bins[nb.fw].bk = nb.bk;
    nb.mtm = bincountMinusOne;
  }
  let palette = [];
  var k = 0;
  for (i = 0; ; ++k) {
    let r = clamp(Math.round(bins[i].rc), 0, 255);
    let g = clamp(Math.round(bins[i].gc), 0, 255);
    let b = clamp(Math.round(bins[i].bc), 0, 255);
    let a = 255;
    if (hasAlpha) {
      a = clamp(Math.round(bins[i].ac), 0, 255);
      if (oneBitAlpha) {
        const threshold = typeof oneBitAlpha === "number" ? oneBitAlpha : 127;
        a = a <= threshold ? 0 : 255;
      }
      if (clearAlpha && a <= clearAlphaThreshold) {
        r = g = b = clearAlphaColor;
        a = 0;
      }
    }
    const color = hasAlpha ? [r, g, b, a] : [r, g, b];
    const exists = existsInPalette(palette, color);
    if (!exists)
      palette.push(color);
    if ((i = bins[i].fw) == 0)
      break;
  }
  return palette;
}
function existsInPalette(palette, color) {
  for (let i = 0; i < palette.length; i++) {
    const p = palette[i];
    let matchesRGB = p[0] === color[0] && p[1] === color[1] && p[2] === color[2];
    let matchesAlpha = p.length >= 4 && color.length >= 4 ? p[3] === color[3] : true;
    if (matchesRGB && matchesAlpha)
      return true;
  }
  return false;
}

// src/color.js
function euclideanDistanceSquared(a, b) {
  var sum = 0;
  var n;
  for (n = 0; n < a.length; n++) {
    const dx = a[n] - b[n];
    sum += dx * dx;
  }
  return sum;
}

// src/palettize.js
function roundStep(byte, step) {
  return step > 1 ? Math.round(byte / step) * step : byte;
}
function prequantize(rgba, {roundRGB = 5, roundAlpha = 10, oneBitAlpha = null} = {}) {
  const data = new Uint32Array(rgba.buffer);
  for (let i = 0; i < data.length; i++) {
    const color = data[i];
    let a = color >> 24 & 255;
    let b = color >> 16 & 255;
    let g = color >> 8 & 255;
    let r = color & 255;
    a = roundStep(a, roundAlpha);
    if (oneBitAlpha) {
      const threshold = typeof oneBitAlpha === "number" ? oneBitAlpha : 127;
      a = a <= threshold ? 0 : 255;
    }
    r = roundStep(r, roundRGB);
    g = roundStep(g, roundRGB);
    b = roundStep(b, roundRGB);
    data[i] = a << 24 | b << 16 | g << 8 | r << 0;
  }
}
function applyPalette(rgba, palette, format = "rgb565") {
  if (!rgba || !rgba.buffer) {
    throw new Error("quantize() expected RGBA Uint8Array data");
  }
  if (!(rgba instanceof Uint8Array) && !(rgba instanceof Uint8ClampedArray)) {
    throw new Error("quantize() expected RGBA Uint8Array data");
  }
  if (palette.length > 256) {
    throw new Error("applyPalette() only works with 256 colors or less");
  }
  const data = new Uint32Array(rgba.buffer);
  const length = data.length;
  const bincount = format === "rgb444" ? 4096 : 65536;
  const index = new Uint8Array(length);
  const cache = new Array(bincount);
  const hasAlpha = format === "rgba4444";
  if (format === "rgba4444") {
    for (let i = 0; i < length; i++) {
      const color = data[i];
      const a = color >> 24 & 255;
      const b = color >> 16 & 255;
      const g = color >> 8 & 255;
      const r = color & 255;
      const key = rgba8888_to_rgba4444(r, g, b, a);
      const idx = key in cache ? cache[key] : cache[key] = nearestColorIndexRGBA(r, g, b, a, palette);
      index[i] = idx;
    }
  } else {
    const rgb888_to_key = format === "rgb444" ? rgb888_to_rgb444 : rgb888_to_rgb565;
    for (let i = 0; i < length; i++) {
      const color = data[i];
      const b = color >> 16 & 255;
      const g = color >> 8 & 255;
      const r = color & 255;
      const key = rgb888_to_key(r, g, b);
      const idx = key in cache ? cache[key] : cache[key] = nearestColorIndexRGB(r, g, b, palette);
      index[i] = idx;
    }
  }
  return index;
}
function nearestColorIndexRGBA(r, g, b, a, palette) {
  let k = 0;
  let mindist = 1e100;
  for (let i = 0; i < palette.length; i++) {
    const px2 = palette[i];
    const a2 = px2[3];
    let curdist = sqr2(a2 - a);
    if (curdist > mindist)
      continue;
    const r2 = px2[0];
    curdist += sqr2(r2 - r);
    if (curdist > mindist)
      continue;
    const g2 = px2[1];
    curdist += sqr2(g2 - g);
    if (curdist > mindist)
      continue;
    const b2 = px2[2];
    curdist += sqr2(b2 - b);
    if (curdist > mindist)
      continue;
    mindist = curdist;
    k = i;
  }
  return k;
}
function nearestColorIndexRGB(r, g, b, palette) {
  let k = 0;
  let mindist = 1e100;
  for (let i = 0; i < palette.length; i++) {
    const px2 = palette[i];
    const r2 = px2[0];
    let curdist = sqr2(r2 - r);
    if (curdist > mindist)
      continue;
    const g2 = px2[1];
    curdist += sqr2(g2 - g);
    if (curdist > mindist)
      continue;
    const b2 = px2[2];
    curdist += sqr2(b2 - b);
    if (curdist > mindist)
      continue;
    mindist = curdist;
    k = i;
  }
  return k;
}
function snapColorsToPalette(palette, knownColors, threshold = 5) {
  if (!palette.length || !knownColors.length)
    return;
  const paletteRGB = palette.map((p) => p.slice(0, 3));
  const thresholdSq = threshold * threshold;
  const dim = palette[0].length;
  for (let i = 0; i < knownColors.length; i++) {
    let color = knownColors[i];
    if (color.length < dim) {
      color = [color[0], color[1], color[2], 255];
    } else if (color.length > dim) {
      color = color.slice(0, 3);
    } else {
      color = color.slice();
    }
    const r = nearestColorIndexWithDistance(paletteRGB, color.slice(0, 3), euclideanDistanceSquared);
    const idx = r[0];
    const distanceSq = r[1];
    if (distanceSq > 0 && distanceSq <= thresholdSq) {
      palette[idx] = color;
    }
  }
}
function sqr2(a) {
  return a * a;
}
function nearestColorIndex(colors, pixel, distanceFn = euclideanDistanceSquared) {
  let minDist = Infinity;
  let minDistIndex = -1;
  for (let j = 0; j < colors.length; j++) {
    const paletteColor = colors[j];
    const dist = distanceFn(pixel, paletteColor);
    if (dist < minDist) {
      minDist = dist;
      minDistIndex = j;
    }
  }
  return minDistIndex;
}
function nearestColorIndexWithDistance(colors, pixel, distanceFn = euclideanDistanceSquared) {
  let minDist = Infinity;
  let minDistIndex = -1;
  for (let j = 0; j < colors.length; j++) {
    const paletteColor = colors[j];
    const dist = distanceFn(pixel, paletteColor);
    if (dist < minDist) {
      minDist = dist;
      minDistIndex = j;
    }
  }
  return [minDistIndex, minDist];
}
function nearestColor(colors, pixel, distanceFn = euclideanDistanceSquared) {
  return colors[nearestColorIndex(colors, pixel, distanceFn)];
}

// src/index.js
function GIFEncoder(opt = {}) {
  const {initialCapacity = 4096, auto = true} = opt;
  const stream = createStream(initialCapacity);
  const HSIZE = 5003;
  const accum = new Uint8Array(256);
  const htab = new Int32Array(HSIZE);
  const codetab = new Int32Array(HSIZE);
  let hasInit = false;
  return {
    reset() {
      stream.reset();
      hasInit = false;
    },
    finish() {
      stream.writeByte(constants_default.trailer);
    },
    bytes() {
      return stream.bytes();
    },
    bytesView() {
      return stream.bytesView();
    },
    get buffer() {
      return stream.buffer;
    },
    get stream() {
      return stream;
    },
    writeHeader,
    writeFrame(index, width, height, opts = {}) {
      const {
        transparent = false,
        transparentIndex = 0,
        delay = 0,
        palette = null,
        repeat = 0,
        colorDepth = 8,
        dispose = -1
      } = opts;
      let first = false;
      if (auto) {
        if (!hasInit) {
          first = true;
          writeHeader();
          hasInit = true;
        }
      } else {
        first = Boolean(opts.first);
      }
      width = Math.max(0, Math.floor(width));
      height = Math.max(0, Math.floor(height));
      if (first) {
        if (!palette) {
          throw new Error("First frame must include a { palette } option");
        }
        encodeLogicalScreenDescriptor(stream, width, height, palette, colorDepth);
        encodeColorTable(stream, palette);
        if (repeat >= 0) {
          encodeNetscapeExt(stream, repeat);
        }
      }
      const delayTime = Math.round(delay / 10);
      encodeGraphicControlExt(stream, dispose, delayTime, transparent, transparentIndex);
      const useLocalColorTable = Boolean(palette) && !first;
      encodeImageDescriptor(stream, width, height, useLocalColorTable ? palette : null);
      if (useLocalColorTable)
        encodeColorTable(stream, palette);
      encodePixels(stream, index, width, height, colorDepth, accum, htab, codetab);
    }
  };
  function writeHeader() {
    writeUTFBytes(stream, "GIF89a");
  }
}
function encodeGraphicControlExt(stream, dispose, delay, transparent, transparentIndex) {
  stream.writeByte(33);
  stream.writeByte(249);
  stream.writeByte(4);
  if (transparentIndex < 0) {
    transparentIndex = 0;
    transparent = false;
  }
  var transp, disp;
  if (!transparent) {
    transp = 0;
    disp = 0;
  } else {
    transp = 1;
    disp = 2;
  }
  if (dispose >= 0) {
    disp = dispose & 7;
  }
  disp <<= 2;
  const userInput = 0;
  stream.writeByte(0 | disp | userInput | transp);
  writeUInt16(stream, delay);
  stream.writeByte(transparentIndex || 0);
  stream.writeByte(0);
}
function encodeLogicalScreenDescriptor(stream, width, height, palette, colorDepth = 8) {
  const globalColorTableFlag = 1;
  const sortFlag = 0;
  const globalColorTableSize = colorTableSize(palette.length) - 1;
  const fields = globalColorTableFlag << 7 | colorDepth - 1 << 4 | sortFlag << 3 | globalColorTableSize;
  const backgroundColorIndex = 0;
  const pixelAspectRatio = 0;
  writeUInt16(stream, width);
  writeUInt16(stream, height);
  stream.writeBytes([fields, backgroundColorIndex, pixelAspectRatio]);
}
function encodeNetscapeExt(stream, repeat) {
  stream.writeByte(33);
  stream.writeByte(255);
  stream.writeByte(11);
  writeUTFBytes(stream, "NETSCAPE2.0");
  stream.writeByte(3);
  stream.writeByte(1);
  writeUInt16(stream, repeat);
  stream.writeByte(0);
}
function encodeColorTable(stream, palette) {
  const colorTableLength = 1 << colorTableSize(palette.length);
  for (let i = 0; i < colorTableLength; i++) {
    let color = [0, 0, 0];
    if (i < palette.length) {
      color = palette[i];
    }
    stream.writeByte(color[0]);
    stream.writeByte(color[1]);
    stream.writeByte(color[2]);
  }
}
function encodeImageDescriptor(stream, width, height, localPalette) {
  stream.writeByte(44);
  writeUInt16(stream, 0);
  writeUInt16(stream, 0);
  writeUInt16(stream, width);
  writeUInt16(stream, height);
  if (localPalette) {
    const interlace = 0;
    const sorted = 0;
    const palSize = colorTableSize(localPalette.length) - 1;
    stream.writeByte(128 | interlace | sorted | 0 | palSize);
  } else {
    stream.writeByte(0);
  }
}
function encodePixels(stream, index, width, height, colorDepth = 8, accum, htab, codetab) {
  lzwEncode_default(width, height, index, colorDepth, stream, accum, htab, codetab);
}
function writeUInt16(stream, short) {
  stream.writeByte(short & 255);
  stream.writeByte(short >> 8 & 255);
}
function writeUTFBytes(stream, text) {
  for (var i = 0; i < text.length; i++) {
    stream.writeByte(text.charCodeAt(i));
  }
}
function colorTableSize(length) {
  return Math.max(Math.ceil(Math.log2(length)), 1);
}
var src_default = GIFEncoder;
return exports})();

const motionTags = "animate,animateTransform,animateMotion,set";
async function motionGif(svg,job) {
  const rect = svg.getBoundingClientRect();
  if (!rect.width || !rect.height) throw Error("请先显示动画");
  const scale = Math.min(2,720/rect.width,640/rect.height);
  const canvas = document.createElement("canvas");
  const w = canvas.width = Math.max(1,Math.round(rect.width*scale));
  const h = canvas.height = Math.max(1,Math.round(rect.height*scale));
  const ctx = canvas.getContext("2d",{willReadFrequently:true});
  let bg = "white";
  for(let el=svg.parentElement;el;el=el.parentElement){
    const color=getComputedStyle(el).backgroundColor;
    if(color!=="rgba(0, 0, 0, 0)"){bg=color;break}
  }
  const anims = [...svg.querySelectorAll(motionTags)];
  const seconds = Math.min(15,Math.max(1,...anims.map(a=>{
    try{return a.getSimpleDuration()}catch{return 0}
  })));
  const frames = Math.ceil(seconds*12);
  const gif = museGIF.GIFEncoder();
  const time = svg.getCurrentTime(), paused = svg.animationsPaused();
  svg.pauseAnimations();
  const nodes = [svg,...svg.querySelectorAll("*")];
  let first, changed=false;
  try {
    for(let i=0;i<frames;i++){
      if(job?.cancelled)throw Error("稿件已更新");
      svg.setCurrentTime(seconds*i/frames);
      const copy=svg.cloneNode(true);
      const targets=[copy,...copy.querySelectorAll("*")];
      for(const a of anims){
        const el=a.targetElement || a.parentElement;
        const dest=targets[nodes.indexOf(el)];
        const key=a.localName==="animateMotion"?"transform":a.getAttribute("attributeName");
        if(!dest || !key) continue;
        const value=getComputedStyle(el).getPropertyValue(key);
        if(value) dest.style.setProperty(key,value,"important");
        else if(el[key]?.animVal?.valueAsString) dest.setAttribute(key,el[key].animVal.valueAsString);
      }
      copy.querySelectorAll(motionTags).forEach(a=>a.remove());
      copy.setAttribute("width",w); copy.setAttribute("height",h);
      copy.style.width=w+"px"; copy.style.height=h+"px";
      copy.style.color=getComputedStyle(svg).color;
      copy.style.fontFamily=getComputedStyle(svg).fontFamily;
      if(!copy.hasAttribute("viewBox")) copy.setAttribute("viewBox","0 0 "+rect.width+" "+rect.height);
      const url=URL.createObjectURL(new Blob([new XMLSerializer().serializeToString(copy)],{type:"image/svg+xml"}));
      try {
        const img=new Image(); img.src=url; await img.decode();
        ctx.fillStyle=bg; ctx.fillRect(0,0,w,h); ctx.drawImage(img,0,0,w,h);
      } finally {URL.revokeObjectURL(url)}
      const pixels=ctx.getImageData(0,0,w,h).data;
      if(!first) first=pixels;
      else if(!changed) changed=pixels.some((v,j)=>v!==first[j]);
      const palette=museGIF.quantize(pixels,256);
      gif.writeFrame(museGIF.applyPalette(pixels,palette),w,h,{palette,delay:Math.round(100*seconds/frames)*10,repeat:0});
    }
    if(!changed) throw Error("未检测到画面变化，点击交互请保留 SVG");
    gif.finish();
    return new Blob([gif.bytes()],{type:"image/gif"});
  } finally {svg.setCurrentTime(time); if(!paused) svg.unpauseAnimations()}
}

function motionPanel(root){
  const dlg=document.createElement("dialog");
  dlg.style.cssText="width:min(490px,89vw);max-height:78vh;overflow:auto;border:0;border-radius:16px;padding:22px;color:#263734;background:white;font:14px/1.6 sans-serif";
  dlg.innerHTML='<button style="float:right">关闭</button><b>动图助手</b><p>复制后在下框粘贴全文。也可复制公众号草稿正文回来对比。数量一致仍需手机预览。</p><input style="width:95%;padding:8px" placeholder="点这里粘贴核验，不保存内容"><p></p><hr><p>若手机预览仍静止，生成动图并检查效果。下载后用公众号「图片」上传 GIF 原文件，替换对应位置。也可填入已上传的微信图片链接，再复制全文。留空保留 SVG。</p><p>GIF 仅保留自动播放画面，最长截取 15 秒，背景固定，无法点击。</p>';
  document.body.append(dlg);
  const urls=[], replacements=[];
  dlg.querySelector("button").onclick=()=>dlg.close();
  dlg.onclose=()=>{urls.forEach(u=>URL.revokeObjectURL(u));dlg.remove()};
  const field=dlg.querySelector("input"), status=field.nextElementSibling;
  const stats=r=>[r.querySelectorAll('img[src^="data:image/gif"]').length,r.querySelectorAll("svg").length,r.querySelectorAll("img").length];
  const expected=document.createElement("template");
  expected.innerHTML=gifJobs.get(root)?.html||root.innerHTML;
  const before=stats(expected.content);
  status.textContent="默认版本 GIF / SVG / 全部图片 "+before.join(" / ");
  field.onpaste=e=>{
    e.preventDefault();
    const t=document.createElement("template");
    t.innerHTML=e.clipboardData.getData("text/html");
    const after=stats(t.content);
    status.textContent="GIF / SVG / 全部图片 "+before.join(" / ")+" → 回贴 "+after.join(" / ")+(after[0]<before[0]?"，内嵌 GIF 减少，可能已转为图片链接，请核对手机预览。":"，请核对手机预览。");
  };
  root.querySelectorAll("svg").forEach((svg,i)=>{
    if(!svg.querySelector(motionTags)) return;
    const row=document.createElement("div");
    row.style.cssText="border-top:1px solid #ddd;padding:12px 0";
    const label=svg.getAttribute("aria-label")||svg.textContent.trim()||svg.closest("p,section")?.innerText||"插图";
    row.textContent=(i+1)+" · "+label.slice(0,32)+" ";
    const btn=document.createElement("button"), input=document.createElement("input");
    btn.textContent="生成 GIF"; input.placeholder="可选，粘贴微信 GIF 链接"; input.style.width="95%";
    replacements.push({i,input,svg});
    btn.onclick=async()=>{
      btn.disabled=true;btn.textContent="生成中…";
      try{
        const blob=await motionGif(svg);
        if(!dlg.open) return;
        const url=URL.createObjectURL(blob); urls.push(url);
        const img=new Image(); img.src=url;img.style.cssText="display:block;max-width:100%";
        const link=document.createElement("a");link.href=url;link.download="muse-"+(i+1)+".gif";link.textContent="下载 GIF";
        btn.replaceWith(img,link);
      }catch(e){btn.textContent="重试 · "+e.message;btn.disabled=false}
    };
    row.append(btn,document.createElement("br"),input);dlg.append(row);
  });
  const copy=document.createElement("button");copy.textContent="按填写的链接复制全文";
  copy.onclick=()=>{
    const clone=root.cloneNode(true), list=clone.querySelectorAll("svg");
    for(const {i,input,svg} of replacements){
      const url=input.value.trim(); if(!url)continue;
      if(!/^https:\/\/[\w.-]+\.qpic\.cn\//i.test(url)){input.focus();copy.textContent="请填写 HTTPS 微信图片链接";return}
      const img=new Image();img.src=url;img.alt=svg.getAttribute("aria-label")||svg.textContent.trim();
      img.style.cssText="display:block;max-width:100%;height:auto;width:"+svg.getBoundingClientRect().width+"px";
      list[i].replaceWith(img);
    }
    copyRich(root,root.innerText,msg=>copy.textContent=msg,clone.innerHTML);
  };
  const native=document.createElement("button");
  native.textContent="复制原始 SVG 版";
  native.onclick=()=>copyRich(root,root.innerText,msg=>status.textContent=msg);
  status.after(native);
  dlg.append(copy);dlg.showModal();
}
// Prepare before the click so clipboard access stays inside the user gesture.
// Inline SVG wrappers already supply the baseline offset. Avoid a second
// alignment against the parent font's x-height when replacing SVG with GIF.
function alignMotionWord(el){
  const span=el.parentElement;
  if(!span?.matches("span[data-ignore-width]") || !span.style.verticalAlign ||
     span.style.display!=="inline-block" || span.children.length!==1)return;
  span.style.lineHeight="0";
  el.style.setProperty("vertical-align","baseline","important");
}
// C07: one painted, independent SVG per row. The group's fill is inherited
// only by the circle. The background and label also bubble clicks to it.
const checklistSelector='svg > g > animate[attributeName="fill"][begin="click"][restart="never"]';
function checklistRows(root){
  return [...root.querySelectorAll(checklistSelector)].map(a=>a.parentElement)
    .filter(g=>g.querySelector("polyline") && g.querySelector("circle") && g.querySelector("text"));
}
function upgradeChecklist(root){
  for(const svg of root.querySelectorAll('span[data-ignore-width] > svg')){
    const old=svg.querySelector(':scope > g[opacity="0"]');
    if(!old?.querySelector('animate[begin*="click"][attributeName="opacity"]') ||
       !old.querySelector('rect[fill-opacity="0"]') || svg.querySelectorAll(motionTags).length!==1)continue;
    const rect=svg.querySelector(':scope > rect'), ring=svg.querySelector(':scope > circle');
    const label=svg.querySelector(':scope > text'), check=old.querySelector('polyline');
    const color=old.querySelector('circle')?.getAttribute('fill');
    if(!rect || !ring || !label || !check || !color || svg.children.length!==4)continue;
    const group=document.createElementNS(svg.namespaceURI,"g");
    group.setAttribute("fill",ring.getAttribute("fill")||"#FFFFFF");
    ring.removeAttribute("fill");
    const anim=document.createElementNS(svg.namespaceURI,"animate");
    for(const [name,val] of Object.entries({attributeName:"fill",from:group.getAttribute("fill"),to:color,
        begin:"click",restart:"never",dur:"0.12s",fill:"freeze"}))anim.setAttribute(name,val);
    group.append(anim,rect,ring,label,check);
    svg.replaceChildren(group);
  }
  for(const g of checklistRows(root)){
    const wrapper=g.ownerSVGElement.parentElement;
    if(wrapper.matches("span[data-ignore-width]") && wrapper.childElementCount===1){
      const section=document.createElement("section");
      section.style.cssText=wrapper.style.cssText;
      section.append(g.ownerSVGElement);
      wrapper.replaceWith(section);
    }
  }
}
function staticChecklist(root){
  for(const g of checklistRows(root)){
    const svg=g.ownerSVGElement;
    const box=svg.parentElement.closest("section")?.parentElement;
    const row=document.createElement("p"), leaf=document.createElement("span");
    row.style.cssText="margin:0 0 8px;padding:9px 12px;background-color:#fff;border:1px solid #E5E7EB;border-radius:10px;font-size:14px;line-height:1.65;color:#1F2937";
    leaf.setAttribute("leaf","");
    leaf.textContent="□　"+g.querySelector("text").textContent;
    row.append(leaf);
    svg.replaceWith(row);
    if(box)for(const el of box.querySelectorAll("span[leaf]")){
      const t=el.textContent.trim();
      if(/^(轻点圆[环圈]打勾|轻触任意一行点亮圆环|点击整行打勾)/.test(t))el.remove();
      else if(t.includes("照着清单点一遍"))el.textContent=t.replace("照着清单点一遍","对照清单逐项检查");
    }
  }
}
function copyStaticChecks(root,notify){
  const job=gifJobs.get(root);
  if(!job?.html)return notify("请等待动图生成完成");
  const t=document.createElement("template");
  t.innerHTML=job.html;
  staticChecklist(t.content);
  return copyRich(root,t.content.textContent,notify,t.innerHTML);
}

const gifJobs = new WeakMap();
function prepareWechat(root,button,empty=false){
  const previous=gifJobs.get(root);
  if(previous) previous.cancelled=true;
  const job={count:0,failed:[],html:null};
  gifJobs.set(root,job);
  button.title="";
  button.disabled=true;
  button.textContent="准备动图…";
  upgradeChecklist(root);
  const checks=checklistRows(root).length;
  const backup=document.getElementById("staticChecks");
  if(backup){
    backup.hidden=!checks;
    backup.disabled=true;
    if(checks)document.querySelector(".mw-tip").textContent="点整行打勾，刷新重置。复制后请用手机预览。若微信无法打勾，点「复制静态清单」复制全文，其他 GIF 保留。";
  }
  const output=root.cloneNode(true);
  const targets=[...output.querySelectorAll("svg")].filter(s=>!s.ownerSVGElement && s.querySelector(motionTags));
  function ready(){
    if(job.cancelled)return;
    job.html=output.innerHTML;
    if(backup)backup.disabled=empty;
    button.disabled=empty;
    button.textContent=job.failed.length?"查看未转换项":checks?"复制互动版":job.count?"复制到公众号 · GIF":"复制到公众号";
    button.title=job.failed.join("\n") || ("已准备 "+job.count+" 个 GIF");
  }
  if(!targets.length)return ready();
  setTimeout(async()=>{
    if(job.cancelled)return;
    const stage=document.createElement("div");
    stage.style.cssText="position:fixed;left:-10000px;top:0;pointer-events:none;overflow:hidden;opacity:0;width:"+(root.clientWidth||390)+"px";
    stage.setAttribute("inert","");
    const sandbox=root.cloneNode(true);
    sandbox.removeAttribute("id");
    sandbox.querySelectorAll("img").forEach(img=>img.removeAttribute("src"));
    stage.append(sandbox);
    document.body.append(stage);
    try{
      const sources=[...sandbox.querySelectorAll("svg")].filter(s=>!s.ownerSVGElement && s.querySelector(motionTags));
      for(let i=0;i<targets.length;i++){
        if(job.cancelled)return;
        button.textContent="生成 GIF "+(i+1)+"/"+targets.length;
        const svg=sources[i];
        try{
          if(checklistRows(svg).length)continue;
          if(svg.querySelector('[begin*="click"],[begin*="touch"]'))throw Error("含点击交互");
          const blob=await motionGif(svg,job);
          const src=await new Promise((resolve,reject)=>{
            const reader=new FileReader();
            reader.onload=()=>resolve(reader.result);
            reader.onerror=()=>reject(reader.error);
            reader.readAsDataURL(blob);
          });
          const img=document.createElement("img");
          img.src=src;
          img.alt=svg.getAttribute("aria-label")||svg.textContent.trim();
          img.style.cssText="display:inline-block;vertical-align:middle;max-width:100%;height:auto;width:"+svg.getBoundingClientRect().width+"px";
          targets[i].replaceWith(img);
          alignMotionWord(img);
          job.count++;
        }catch(e){
          if(job.cancelled)return;
          job.failed.push("第 "+(i+1)+" 处 · "+e.message);
        }
      }
      ready();
    }finally{stage.remove()}
  },300);
}
function copyWechat(root,plain,notify){
  const job=gifJobs.get(root);
  if(!job?.html)return notify("请等待动图生成完成");
  if(job.failed.length && !confirm(job.failed.join("\n")+"\n已转换 "+job.count+" 处。其余保留 SVG，微信中可能静止。继续复制？"))return;
  return copyRich(root,plain,notify,job.html);
}
