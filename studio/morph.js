// SPDX-License-Identifier: AGPL-3.0-or-later
// The word is the only text node. Without SMIL it stays visible.
function morphSVG(word, kind, line, t, parts) {
  const {
    primary: c,
    secondary: g,
    ink,
    canvas: bg
  } = t;
  const w = Math.max(36, Array.from(word).reduce((n, ch) => n + (/[0-9]/.test(ch) ? 10 : 17), 0) + 3);
  const timing = ' dur="8s" begin="' + (line % 5 * .31).toFixed(2) + 's" repeatCount="indefinite"';
  const fade = values => '<animate attributeName="opacity" values="' + values + '" keyTimes="0;.375;.397;.603;.625;1"' + timing + '/>';

  function move(body, from, to, type = "translate", back = to) {
    return '<g><animateTransform attributeName="transform" type="' + type + '" values="' + [from, from, to, back, back].join(";") + '" keyTimes="0;.395;.54;.605;1"' + timing + '/>' + body + '</g>';
  }
  const path = (d, stroke = ink, fill = "none") => '<path d="' + d + '" stroke="' + stroke + '" fill="' + fill + '"/>';
  const dot = (x, y, r, stroke = ink, fill = bg) => '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" stroke="' + stroke + '" fill="' + fill + '"/>';
  const box = (x, y, a, b, color = bg) => '<rect x="' + x + '" y="' + y + '" width="' + a + '" height="' + b + '" rx="2" stroke="' + ink + '" fill="' + color + '"/>';
  const tick = path("M14 12l3 3 6-7", g);
  let art = "";
  switch (kind) {
    case "m_loop":
      art = move(path("M10 10a8 8 0 0 1 15-2m-4 0h5V3", c) + path("M26 14a8 8 0 0 1-15 2m4 0h-5v5", g), "0 18 12", "300 18 12", "rotate", "360 18 12") + dot(18, 12, 1, c, c);
      break;
    case "m_search":
      art = path("M4 8h17M4 12h21M4 16h12", g) + move(dot(13, 10, 6, c, "none") + path("M17 15l5 5", ink), "-4 0", "9 0", "translate", "5 0");
      break;
    case "m_book":
      art = path("M3 5Q11 3 18 7Q25 3 33 5V20Q25 18 18 22Q11 18 3 20Z", ink, bg) + path("M18 7v14M7 9l7 1m-7 3 7 1m8-4 7-1m-7 5 7-1", g) +
        move(path("M18 7l8-5v14l-8 5Z", c, bg), "0 18 20", "-30 18 20", "rotate", "0 18 20");
      break;
    case "m_save":
      art = path("M4 9h10l3 3h15v9H4Z", ink, c) + move(box(10, 3, 16, 15) + tick, "0 -2", "0 4") + path("M4 14h28l-3 7H4Z", ink, bg);
      break;
    case "m_time":
      art = path("M5 16V7H31V16M9 8V11M15 8V13M21 8V11M27 8V13",ink) + move(path("M3 20L6 15 9 20Z",c,c),"0 0","15 0","translate","24 0");
      break;
    case "m_code":
      art = box(1, 3, 34, 18) + path("M11 8l-5 4 5 4m14-8 5 4-5 4", g) + move(path("M20 7l-4 10", c), "-3 0", "3 0", "translate", "0 0");
      break;
    case "m_film":
      art = path("M2 4H34M2 20H34",ink)+ move(box(3,7,11,10,c),"-2 0","2 0") + move(box(22,7,10,10,g),"1 0","-4 0") + path("M17 2V22",ink);
      break;
    case "m_bloom":
      art = path("M3 21H33",ink) + move(path("M7 18L12 12 17 18Z",g,g),"0 0","0 -5") + move(path("M15 16L23 5 31 16Z",c,c),"0 3","0 -2");
      break;
    case "m_chat":
      art = move(path("M3 4h22v12h-9l-6 5v-5H3Z", ink, bg) + path("M8 9h12m-12 3h6", g), "-2 0", "2 0") + move(box(18, 10, 16, 9, c) + path("M22 14h8", bg), "0 4", "0 -2");
      break;
    case "m_stack":
      for (let i = 0; i < 3; i++) art += move(box(10, 3 + i * 3, 16, 12, i === 2 ? bg : g), ((i - 1) * 8) + " 0", "0 0");
      art += tick;
      break;
    case "m_audio":
      for (let i = 0; i < 7; i++) {
        const y = 3 + Math.abs(3 - i) * 2;
        art += move(path("M" + (6 + i * 4) + " " + y + "v" + (24 - 2 * y), i % 2 ? g : c), "0 " + (i % 2 ? 2 : -2), "0 " + (i % 2 ? -2 : 2), "translate", "0 0");
      }
      break;
    case "m_send":
      art = path("M1 10h9m-6 5h8", g) + move(path("M3 10L25 3l-6 17-7-6-4 3v-5Z", ink, bg) + path("M8 12L25 3", c), "0 3", "9 -1");
      break;
    case "m_draw":
      if (!validDrawing({
          parts
        })) return "";
      art = '<g transform="translate(-27 0) scale(.3)" stroke-width="5">' + parts.map(p => {
        const color = [ink, c, g, bg][
          [0, 1, 2, 3].includes(p.ink) ? p.ink : 0
        ];
        return move(path("M" + p.points.join(" ") + (p.fill ? "Z" : ""), color, p.fill ? color : "none"), "0 0", (p.dx ?? 0) + " " + (p.dy ?? 0));
      }).join("") + '</g>';
      break;
    default:
      return "";
  }
  const scale = kind === "m_draw" ? Math.min(1, w / 90) : 1;
  return '<span data-ignore-width="" style="display:inline-block;line-height:1;vertical-align:-.34em;width:' + w / 16 + 'em"><svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 ' + w + ' 24" style="display:block;letter-spacing:0"><g>' + fade("1;1;0;0;1;1") + '<text x="' + w / 2 + '" y="18" font-size="16" text-anchor="middle" fill="' + ink + '">' + esc(word) + '</text></g><g opacity="0" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round">' + fade("0;0;1;1;0;0") + '<g transform="translate(' + w / 2 + ' 12) scale(' + scale + ') translate(-18 -12)">' + art + '</g></g></svg></span>';
}
