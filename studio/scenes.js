// SPDX-License-Identifier: AGPL-3.0-or-later
// Scene SVG contains geometry only. The source paragraph owns all its text.
function sceneFor(s) {
  if (!/。[”」】）]?$/.test(s) || /讣告|遇难|逝世|去世|悼念|死亡|伤亡|不生成|不出|不做|不想|没有|不要|不再|不能|无法|并非|无需|禁止|没法|不会|别再|未能|不支持|失败|^\s*(请|你是|提示词|刚才这|就选)|[；;]\s*\d+[.、]/.test(s)) return;
  const tail = s.split(/[！？。]/).slice(-2)[0];
  const count = x => +x || "零一二三四五六七八九十".indexOf(x);
  let m;
  if ((m = tail.match(/(?:每天|定时|自动|预约|下午|上午|早上|晚上)[^\d]{0,15}(\d{1,2})(?:[:：]([0-5]\d)(?!\d)|点(?:([0-5]?\d)分)?)/)) && +m[1] < 24)
    return {
      type: "clock",
      word: m[0],
      hour: +m[1] % 12,
      minute: +(m[2] || m[3] || 0)
    };
  if ((m = tail.match(/(?:生成|做出|出|制作)\s*([1-6一二三四五六])\s*张(?:公众号)?封面/)))
    return {
      type: "covers",
      word: m[0],
      n: count(m[1])
    };
  if ((m = tail.match(/(?:合并|整合|汇总|把|将)\s*(10|[2-9二三四五六七八九十])\s*(?:份|个|张)\s*(?:PDF|文档|文件|表格|报告)/i)) && /合并|整合|汇总/.test(tail))
    return {
      type: "merge",
      word: m[0],
      n: count(m[1])
    };
  if ((m = tail.match(/(?:^|[^0-9十])([2-8二三四五六七八])\s*个\s*(?:Agent[s]?|智能体)/i)) && /协作|分工|同时|并行|协同/.test(tail))
    return {
      type: "agents",
      word: m[0].slice(m[0].indexOf(m[1])),
      n: count(m[1])
    };
  if ((m = tail.match(/翻(?:了|查)?记录|搜索全网|搜遍全网|检索资料|查找文件|搜索资料/))) return {
    type: "search",
    word: m[0]
  };
  if ((m = tail.match(/长期记忆|存入知识库|写入记忆/))) return {
    type: "memory",
    word: m[0]
  };
  if ((m = tail.match(/(?:生成|做出)(?:了)?(?:一段|一个)?视频/))) return {
    type: "video",
    word: m[0]
  };
  if ((m = tail.match(/(?:耗尽|占满|占用|占|塞满)上下文|上下文(?:窗口)?(?:满了|溢出)/))) return {
    type: "context",
    word: m[0]
  };
  if ((m = tail.match(/(?:速度|效率)(?:提升|提高|加快)(?:了)?\s*([2-9二三四五六七八九])\s*倍/))) return {
    type: "speed",
    word: m[0],
    n: count(m[2])
  };
}

// An agent may compose a new scene from bounded polygons and strokes.
// No raw markup, user-provided CSS, paths, URLs or timing expressions.
function validDrawing(item) {
  const within = (v, max) => Number.isFinite(v) && v >= 0 && v <= max;
  return Array.isArray(item.parts) && item.parts.length > 0 && item.parts.length <= 36 && item.parts.some(p => p && (p.dx || p.dy)) &&
    item.parts.every(p => p && Array.isArray(p.points) && p.points.length >= 4 &&
      p.points.length <= 64 && !(p.points.length % 2) &&
      within(p.delay ?? 0, 2) && p.points.every((v, i) => {
        const delta = (i % 2 ? p.dy : p.dx) ?? 0,
          edge = i % 2 ? 80 : 300;
        return Number.isFinite(delta) && within(v, edge) && within(v + delta, edge);
      }));
}

function drawScene(scene, t) {
  const c = t.primary,
    g = t.secondary,
    ink = t.ink,
    paper = t.canvas;
  const loop = (attr, values, delay = 0) => '<animate attributeName="' + attr + '" values="' + values + '" keyTimes="0;.12;.36;.76;1" dur="7s" begin="' + delay + 's" repeatCount="indefinite"/>';
  const travel = (s, x, y, d = 0) => '<g><animateTransform attributeName="transform" type="translate" values="0 0;0 0;' + x + ' ' + y + ';' + x + ' ' + y + ';0 0" keyTimes="0;.1;.34;.76;1" dur="7s" begin="' + d + 's" repeatCount="indefinite"/>' + s + '</g>';
  const dot = (x, y, r, color, fill = paper, anim = "") => '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" stroke="' + color + '" fill="' + fill + '">' + anim + '</circle>';
  const path = (d, color, fill = "none") => '<path d="' + d + '" stroke="' + color + '" fill="' + fill + '"/>';
  const ring = dot(5, 17, 3, c),
    n = scene.n;
  let w = 32,
    h = 24,
    art = "",
    block = false;
  switch (scene.type) {
    case "drawing":
      if (!validDrawing(scene)) return "";
      block = true;
      w = 300;
      h = 80;
      for (const p of scene.parts) {
        const color = [ink, c, g, paper][
          [0, 1, 2, 3].includes(p.ink) ? p.ink : 0
        ];
        const shape = path("M" + p.points.join(" ") + (p.fill ? "Z" : ""), color, p.fill ? color : "none");
        art += travel(shape, p.dx ?? 0, p.dy ?? 0, p.delay ?? 0);
      }
      break;
    case "covers":
      block = true;
      w = 300;
      const cols = n <= 3 ? n : Math.ceil(n / 2),
        width = Math.min(138, 294 / cols - 5);
      let hops = ["150 4"];
      h = n <= 3 ? 68 : 134;
      for (let i = 0; i < n; i++) {
        const x = (300 - cols * (width + 5)) / 2 + 2.5 + i % cols * (width + 5),
          y = 2 + 66 * Math.floor(i / cols);
        const sunX = width * (i % 2 ? .72 : .28),
          sunY = 16 + i % 3 * 4;
        hops.push((x + sunX) + " " + (y + sunY));
        const sky = i % 2 ? g : t.surface;
        let land = path("M0 0H" + width + "V60H0Z", sky, sky);
        land += travel(dot(width / 2, 32, 3, c, c, loop("r", "3;3;10;10;3", i * .24)), sunX - width / 2, sunY - 32, i * .24);
        const ridge = i % 2 ? paper : g;
        if (i % 4 === 1) {
          for (let j = 0; j < 6; j++) land += path("M" + (4 + j * 5) + " 54v-21q0 -24 24 -24", paper);
          land += path("M0 54h12v-7h12v-7h12v-7h12v-7h12V60H0Z", paper, paper);
        } else if (i % 4 === 2) {
          for (let j = 0; j < 6; j++) land += path("M0 " + (35 + j * 3) + "q" + width / 4 + " -12 " + width / 2 + " 0t" + width / 2 + " 0", g);
        } else if (i % 4 === 3) {
          for (let j = 0; j < 9; j++) land += path("M" + j * width / 9 + " 57l14 -" + (18 + j % 4 * 8) + "v" + (18 + j % 4 * 8) + "Z", ink, ink);
        } else land += path("M0 44L" + width * .31 + " " + (29 + i % 3 * 5) + "L" + width * .55 + " 43L" + width * .8 + " " + (25 + i % 4 * 4) + "L" + width + " 39V60H0Z", ridge, ridge);
        land += path("M0 54Q" + width * .42 + " " + (33 + i * 3) + " " + width + " 51V60H0Z", ink, ink);
        land += path("M9 54h16m4 0h7", paper);
        art += '<g transform="translate(' + x + ' ' + y + ')">' + land + '</g>';
      }
      const route = hops.concat(Array(8).fill(hops[n]), hops[0]);
      art += '<g><animateTransform attributeName="transform" type="translate" values="' + route.join(";") + '" dur="7s" repeatCount="indefinite"/>' + dot(0, 0, 3, c, paper, loop("opacity", "1;1;1;0;0")) + '</g>';
      break;
    case "clock":
      w = 25;
      art = dot(12, 12, 9, c);
      for (const [length, angle] of [
          [5, scene.hour * 30 + scene.minute / 2],
          [7, scene.minute * 6]
        ]) {
        art += '<g transform="rotate(' + angle + ' 12 12)"><animateTransform attributeName="transform" type="rotate" values="0 12 12;' + angle + ' 12 12;' + angle + ' 12 12;0 12 12" keyTimes="0;.25;.9;1" dur="7s" repeatCount="indefinite"/>' + path("M12 12v-" + length, g) + '</g>';
      }

      break;
    case "agents":
    case "merge":
      w = 53;
      art = ring;
      for (let i = 0; i < n; i++) {
        const x = 15 + (i % 5) * 8,
          y = n > 5 ? 6 + 12 * Math.floor(i / 5) : 5 + Math.abs(i - (n - 1) / 2) * 5;
        if (scene.type === "agents") {
          art += path("M8 16L" + x + " " + y, g) + travel(dot(5, 17, 2, c, c), x - 5, y - 17, i * .08);
        } else art += travel(path("M" + (x - 2) + " " + (y - 3) + "h5v7h-5Z", g, paper), 5 - x, 17 - y, i * .08);
      }
      break;
    case "search":
      art = path("M6 17v-4m5 4V8m5 9V5m5 12v-7", g) + travel(dot(9, 12, 6, c, "none") + path("M14 16l5 5", c), 8, -3);
      break;
    case "memory":
      for (let i = 0; i < 3; i++) art += travel(path("M6 8h16v11H6Z", g, paper) + path("M9 12h9m-9 3h6", c), i * 3, -i * 3, i * .2);
      break;
    case "context":
      w = 36;
      art = path("M2 5h32v14H2Z", g);
      for (let i = 0; i < 5; i++) art += '<g>' + loop("opacity", ".18;.18;1;1;.18", i * .24) + path("M" + (5 + i * 5.6) + " 8h3v8h-3Z", i < 3 ? g : c, i < 3 ? g : c) + '</g>';
      break;
    case "video":
      art = path("M3 4h26v16H3Z", g) + travel(path("M7 8l7 4-7 4Z", c, c), 6, 0);
      break;
    case "speed":
      w = 48;
      art = path("M2 9h17m-13 4h11m-14 4h14", g) + travel(dot(21, 13, 3, c), scene.n * 2.5, 0);
      break;
    default:
      return "";
  }
  const style = block ? 'display:block;width:100%;max-width:340px;margin:14px auto 0;' : 'display:inline-block;vertical-align:-.32em;width:' + w + 'px;';
  return '<span data-ignore-width="" style="' + style + 'line-height:1"><svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 ' + w + ' ' + h + '" style="display:block" stroke-linejoin="round" stroke-linecap="round" stroke-width="1.5">' + art + '</svg></span>';
}

// Full HTML templates can reuse the same artwork with a trusted theme palette.
if (typeof module !== "undefined" && module.exports) module.exports = {
  sceneFor,
  drawScene,
  validDrawing
};
