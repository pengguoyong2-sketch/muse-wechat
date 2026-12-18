# 鲑粉商业内参（FT Salmon Briefing · `ft-salmon-briefing`）

> 以浅鲑色为背景，使用数据图形和分栏帮助读者对比指标。

---

## 1. 视觉令牌（Design Tokens）

| 令牌名 | 色值 / 参数 | 用途规范 |
| :--- | :--- | :--- |
| `canvas` | `#FFFFFF` | 纯白外层画布，无缝衔接微信客户端阅读背景 |
| `paper` / `deep` | `#FFF8F2` / `#FDEEE1` | 标志性暖鲑粉内参卡片底色与报头强调区 |
| `ink` / `body` | `#1C1917` / `#292524` | 炭黑报社标题墨色与 `15px / 1.96` 正文阅读石墨灰 |
| `claret` | `#990F3D`（牛津酒红） | 章节罗马编号、风险心电、页边批注竖线、朱红火漆印 |
| `teal` | `#0D7680`（金融松石绿） | 正向净利率、效率溢价曲线、高复利黄金象限与验算方印 |
| `brass` / `rule` | `#A16207` / `#E8D5C4` | 古铜金天平横梁与暖砂岩 `1px` 极细分割线 |

---

## 2. 组件目录（Component Catalog）

### C01 · 纯白高呼吸感内参主画布与首字下沉开篇段

```html
<section style="max-width:677px;margin:0 auto;padding:12px 12px 24px 12px;background-color:#FFFFFF;font-family:-apple-system,BlinkMacSystemFont,PingFang SC,Hiragino Sans GB,Microsoft YaHei,sans-serif;color:#292524;line-height:1.95;letter-spacing:0.4px;box-sizing:border-box;overflow-x:hidden;">
  <section style="display:flex;align-items:flex-start;gap:10px;margin:0 0 18px 0;"><section style="width:42px;height:44px;flex-shrink:0;background-color:#FFF8F2;border-top:2.5px solid #990F3D;border-bottom:1px solid #E8D5C4;display:flex;align-items:center;justify-content:center;margin-top:3px;"><span style="font-family:Songti SC,Noto Serif SC,STSong,Georgia,serif;font-size:26px;font-weight:900;color:#990F3D;line-height:1;"><span leaf="">过</span></span></section><p style="margin:0;flex:1;font-size:15px;line-height:1.94;color:#292524;letter-spacing:0.4px;text-align:justify;"><span leaf="">去半年跟踪 36 个真实独立创作者样本后发现，真正跑通高复利商业闭环的团队，都在用确定性自动化取代低效人力堆砌。</span></p></section>
</section>
```

### C02 · 百年财经大报双线刊头 + 实时效率溢价微折线看板

```html
<section style="margin:2px 0 22px 0;background-color:#FFF8F2;border-top:3px solid #1C1917;border-bottom:1.5px solid #1C1917;">
  <section style="border-top:1px solid #990F3D;margin-top:2px;padding:14px 14px 12px 14px;">
    <section style="display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid #E8D5C4;padding-bottom:6px;margin-bottom:10px;">
      <span style="font-family:DIN Alternate,SF Pro Display,Helvetica Neue,Arial,sans-serif;font-size:10px;font-weight:800;color:#990F3D;letter-spacing:1.2px;"><span leaf="">THE APANG BRIEFING · 商业模式深度内参</span></span>
      <span style="font-family:Menlo,SF Mono,Consolas,monospace;font-size:9.5px;color:#78716C;"><span leaf="">ISSUE 03</span></span>
    </section>
    <p style="margin:0 0 6px 0;font-family:Songti SC,Noto Serif SC,STSong,Georgia,serif;font-size:21px;font-weight:900;color:#1C1917;line-height:1.38;"><span leaf="">“一人 AI 公司”真实底牌拆解</span></p>
    <p style="margin:0 0 12px 0;font-size:12.5px;color:#78716C;line-height:1.65;"><span leaf="">跟踪 36 个真实独立创作者与微型工作室样本：为什么有人净利率高达 82%，有人却沦为算力打工仔？</span></p>
    <!-- Live Productivity Equity Sparkline Strip -->
    <section style="border-top:1px solid #E8D5C4;padding-top:8px;display:flex;align-items:center;justify-content:space-between;gap:10px;">
      <section>
        <span style="display:block;font-family:Menlo,SF Mono,Consolas,monospace;font-size:9px;color:#78716C;"><span leaf="">EFFICIENCY ALPHA · 单兵杠杆指数</span></span>
        <span style="font-family:DIN Alternate,SF Pro Display,Helvetica Neue,Arial,sans-serif;font-size:15px;font-weight:900;color:#0D7680;"><span leaf="">+18.5x 产能溢价</span></span>
      </section>
      <span data-ignore-width="" style="display:inline-block;line-height:1;flex-shrink:0;">
        <svg xmlns="http://www.w3.org/2000/svg" width="136" height="34" viewBox="0 0 136 34" style="display:block;overflow:hidden;">
          <line x1="4" y1="26" x2="132" y2="26" stroke="#D6BEA8" stroke-width="1" stroke-dasharray="2 2" />
          <polygon points="4,30 4,25 26,23 48,24 70,17 92,18 112,10 128,6 128,30" fill="#0D7680" opacity="0.14" />
          <polyline points="4,25 26,23 48,24 70,17 92,18 112,10 128,6" fill="none" stroke="#D6BEA8" stroke-width="1.2" />
          <polyline points="4,25 26,23 48,24 70,17 92,18 112,10 128,6" fill="none" stroke="#0D7680" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="150" stroke-dashoffset="150">
            <animate attributeName="stroke-dashoffset" values="150;0;0;150" keyTimes="0;0.36;0.88;1" dur="5.4s" repeatCount="indefinite" />
          </polyline>
          <circle cx="128" cy="6" r="4.5" fill="#0D7680" opacity="0.25">
            <animate attributeName="r" values="2.5;6;2.5" dur="1.8s" repeatCount="indefinite" />
          </circle>
          <circle cx="128" cy="6" r="2.4" fill="#0D7680" />
        </svg>
      </span>
    </section>
  </section>
</section>
```

### C03 · 罗马数字双线刊章节标题（`SECTION I .. IV`）

```html
<section style="margin:32px 0 16px 0;border-bottom:1px solid #E8D5C4;padding-bottom:8px;">
  <section style="display:flex;align-items:center;justify-content:space-between;margin-bottom:4px;">
    <span style="font-family:Georgia,serif;font-size:11px;font-weight:900;color:#990F3D;letter-spacing:1.4px;"><span leaf="">SECTION I · UNIT ECONOMICS</span></span>
    <span style="font-family:Georgia,serif;font-size:11px;color:#990F3D;"><span leaf="">◆</span></span>
  </section>
  <p style="margin:0;font-family:Songti SC,Noto Serif SC,STSong,Georgia,serif;font-size:18.5px;font-weight:900;color:#1C1917;line-height:1.42;"><span leaf="">一、算清一笔总账：为什么“一人公司”突然算得过账了？</span></p>
</section>
```

### C04 · 十二种不重复「数据活体」行内仪器组（纯几何 SVG + 原生 HTML 文字防撞字结构）

严禁在单个行内 `<svg xmlns="http://www.w3.org/2000/svg">` 中并排硬编码多段 `<text x="...">`！统一使用 `20~40px` 纯几何仪器 SVG 搭配右侧原生 HTML `<strong><span leaf="">...</span></strong>` 文字，确保任何安卓/苹果字体绝不重叠：

```html
<section style="margin:0 0 18px 0;">
  <p style="margin:0 0 14px 0;font-size:15px;line-height:1.96;color:#292524;text-align:justify;">
    <span leaf="">第一组指标形态：</span>
    <span style="background-color:#FFF8F2;border-bottom:1.5px solid #E8D5C4;padding:1px 5px 1px 4px;margin:0 2px;border-radius:3px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-4.5px;margin-right:4px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 20 20" style="display:block;overflow:hidden;">
  <circle cx="10" cy="10" r="6.8" fill="none" stroke="#FDEEE1" stroke-width="3.2" />
  <circle cx="10" cy="10" r="6.8" fill="none" stroke="#0D7680" stroke-width="3.2" transform="rotate(-90 10 10)" stroke-dasharray="35 42.7" stroke-dashoffset="35">
    <animate attributeName="stroke-dashoffset" values="35;0;0;35" keyTimes="0;0.34;0.86;1" dur="4.6s" repeatCount="indefinite" />
  </circle>
  <g>
    <animateTransform attributeName="transform" type="translate" values="0,0; 0,0; -1.2,-1.2; 0,0" keyTimes="0;0.34;0.62;1" dur="4.6s" repeatCount="indefinite" />
    <circle cx="10" cy="10" r="6.8" fill="none" stroke="#990F3D" stroke-width="3.2" transform="rotate(205 10 10)" stroke-dasharray="6.8 42.7" />
  </g>
</svg></span><strong style="color:#0D7680;font-weight:800;margin-right:2px;"><span leaf="">82%</span></strong><strong style="color:#1C1917;font-weight:700;"><span leaf="">净毛利</span></strong></span>
    <span leaf=""> 对比 </span>
    <span style="background-color:#FFF8F2;border-bottom:1.5px solid #E8D5C4;padding:1px 5px 1px 4px;margin:0 2px;border-radius:3px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-4.5px;margin-right:4px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="26" height="20" viewBox="0 0 26 20" style="display:block;overflow:hidden;">
  <polyline points="1,11 6,11 9,3.5 13,17.5 17,7.5 20,11 25,11" fill="none" stroke="#990F3D" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="42" stroke-dashoffset="42">
    <animate attributeName="stroke-dashoffset" values="42;0;0;42" keyTimes="0;0.35;0.85;1" dur="3.4s" repeatCount="indefinite" />
  </polyline>
</svg></span><strong style="color:#990F3D;font-weight:700;"><span leaf="">现金流断档</span></strong></span>
    <span leaf="">，拉开 </span>
    <span style="background-color:#FFF8F2;border-bottom:1.5px solid #E8D5C4;padding:1px 5px 1px 4px;margin:0 2px;border-radius:3px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-4.5px;margin-right:4px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="26" height="20" viewBox="0 0 26 20" style="display:block;overflow:hidden;">
  <g>
    <animateTransform attributeName="transform" type="rotate" values="0 3 10.5; -23 3 10.5; -23 3 10.5; 0 3 10.5" keyTimes="0;0.36;0.84;1" dur="4.5s" repeatCount="indefinite" />
    <line x1="3" y1="10.5" x2="22" y2="10.5" stroke="#0D7680" stroke-width="2" stroke-linecap="round" />
    <circle cx="22" cy="10.5" r="1.8" fill="#0D7680" />
  </g>
  <g>
    <animateTransform attributeName="transform" type="rotate" values="0 3 10.5; 20 3 10.5; 20 3 10.5; 0 3 10.5" keyTimes="0;0.36;0.84;1" dur="4.5s" repeatCount="indefinite" />
    <line x1="3" y1="10.5" x2="22" y2="10.5" stroke="#990F3D" stroke-width="1.7" stroke-dasharray="2.5 1.5" stroke-linecap="round" />
  </g>
  <line x1="21" y1="3" x2="21" y2="18" stroke="#A16207" stroke-width="1">
    <animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.35;0.84;1" dur="4.5s" repeatCount="indefinite" />
  </line>
</svg></span><strong style="color:#1C1917;font-weight:700;"><span leaf="">营收人力剪刀差</span></strong></span>
    <span leaf=""> 并压低至 </span>
    <span style="background-color:#FFF8F2;border-bottom:1.5px solid #E8D5C4;padding:1px 5px 1px 4px;margin:0 2px;border-radius:3px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-4.5px;margin-right:4px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="28" height="20" viewBox="0 0 28 20" style="display:block;overflow:hidden;">
  <g transform="translate(14,10)"><g>
    <animateTransform attributeName="transform" type="scale" values="1,1;0.12,1;0.12,1;1,1" keyTimes="0;0.35;0.84;1" dur="4.2s" repeatCount="indefinite" />
    <rect x="-9" y="-6" width="18" height="12" fill="#990F3D" />
  </g></g>
  <g>
    <animateTransform attributeName="transform" type="translate" values="4,0; 11.5,0; 11.5,0; 4,0" keyTimes="0;0.35;0.84;1" dur="4.2s" repeatCount="indefinite" />
    <line x1="0" y1="2.5" x2="0" y2="17.5" stroke="#1C1917" stroke-width="1.4" />
    <polygon points="-3,7.5 0,10 -3,12.5" fill="#1C1917" />
  </g>
  <g>
    <animateTransform attributeName="transform" type="translate" values="24,0; 16.5,0; 16.5,0; 24,0" keyTimes="0;0.35;0.84;1" dur="4.2s" repeatCount="indefinite" />
    <line x1="0" y1="2.5" x2="0" y2="17.5" stroke="#1C1917" stroke-width="1.4" />
    <polygon points="3,7.5 0,10 3,12.5" fill="#1C1917" />
  </g>
</svg></span><strong style="color:#990F3D;font-weight:800;margin-right:2px;"><span leaf="">¥0.04</span></strong><strong style="color:#1C1917;font-weight:700;"><span leaf="">单次成本</span></strong></span>
    <span leaf="">。</span>
  </p>
  <p style="margin:0 0 14px 0;font-size:15px;line-height:1.96;color:#292524;text-align:justify;">
    <span leaf="">第二组杠杆形态：实现 </span>
    <span style="background-color:#FFF8F2;border-bottom:1.5px solid #E8D5C4;padding:1px 5px 1px 4px;margin:0 2px;border-radius:3px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-4.5px;margin-right:4px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="40" height="20" viewBox="0 0 40 20" style="display:block;overflow:hidden;">
  <rect x="1" y="1.5" width="38" height="17" rx="2.5" fill="#FFFFFF" stroke="#1C1917" stroke-width="1.2" />
  <line x1="19.5" y1="1.5" x2="19.5" y2="18.5" stroke="#D6BEA8" stroke-width="1" />
  <text x="10.2" y="14.2" text-anchor="middle" font-size="11.5" font-weight="900" fill="#1C1917" font-family="Menlo,SF Mono,Consolas,monospace">1:</text>
  <g>
    <animateTransform attributeName="transform" type="translate" values="0,0; 0,-17; 0,-34; 0,-51; 0,-51; 0,0" keyTimes="0;0.12;0.24;0.36;0.88;1" dur="4.8s" repeatCount="indefinite" />
    <text x="29.5" y="14.2" text-anchor="middle" font-size="12" font-weight="900" fill="#78716C" font-family="Menlo,SF Mono,Consolas,monospace">1</text>
    <text x="29.5" y="31.2" text-anchor="middle" font-size="12" font-weight="900" fill="#78716C" font-family="Menlo,SF Mono,Consolas,monospace">3</text>
    <text x="29.5" y="48.2" text-anchor="middle" font-size="12" font-weight="900" fill="#A16207" font-family="Menlo,SF Mono,Consolas,monospace">5</text>
    <text x="29.5" y="65.2" text-anchor="middle" font-size="12" font-weight="900" fill="#0D7680" font-family="Menlo,SF Mono,Consolas,monospace">8</text>
  </g>
</svg></span><strong style="color:#1C1917;font-weight:700;"><span leaf="">人产值比</span></strong></span>
    <span leaf=""> 与 </span>
    <span style="background-color:#FFF8F2;border-bottom:1.5px solid #E8D5C4;padding:1px 5px 1px 4px;margin:0 2px;border-radius:3px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-4.5px;margin-right:4px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="24" height="20" viewBox="0 0 24 20" style="display:block;overflow:hidden;">
  <path d="M2.5,16.5 A9.5,9.5 0 0,1 21.5,16.5" fill="none" stroke="#D6BEA8" stroke-width="2.5" stroke-linecap="round" />
  <path d="M14,7.3 A9.5,9.5 0 0,1 21.5,16.5" fill="none" stroke="#0D7680" stroke-width="2.5" stroke-linecap="round" />
  <g>
    <animateTransform attributeName="transform" type="rotate" values="-70 12 16.5; 56 12 16.5; 50 12 16.5; 56 12 16.5; -70 12 16.5" keyTimes="0;0.32;0.55;0.84;1" dur="4.4s" repeatCount="indefinite" />
    <line x1="12" y1="16.5" x2="12" y2="7.5" stroke="#990F3D" stroke-width="1.7" stroke-linecap="round" />
  </g>
  <circle cx="12" cy="16.5" r="2.1" fill="#1C1917" />
</svg></span><strong style="color:#0D7680;font-weight:800;margin-right:2px;"><span leaf="">6.5x</span></strong><strong style="color:#1C1917;font-weight:700;"><span leaf="">盈亏赔率</span></strong></span>
    <span leaf="">，瞄准 </span>
    <span style="background-color:#FFF8F2;border-bottom:1.5px solid #E8D5C4;padding:1px 5px 1px 4px;margin:0 2px;border-radius:3px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-4.5px;margin-right:4px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="22" height="20" viewBox="0 0 22 20" style="display:block;overflow:hidden;">
  <circle cx="11" cy="10" r="7.8" fill="none" stroke="#D6BEA8" stroke-width="1" stroke-dasharray="2 2" />
  <circle cx="11" cy="10" r="4" fill="none" stroke="#990F3D" stroke-width="1.1" />
  <circle cx="3.5" cy="3.5" r="1.6" fill="#990F3D">
    <animate attributeName="cx" values="3.5;11;11;3.5" keyTimes="0;0.38;0.84;1" dur="4.4s" repeatCount="indefinite" />
    <animate attributeName="cy" values="3.5;10;10;3.5" keyTimes="0;0.38;0.84;1" dur="4.4s" repeatCount="indefinite" />
  </circle>
  <circle cx="18.5" cy="3.5" r="1.6" fill="#990F3D">
    <animate attributeName="cx" values="18.5;11;11;18.5" keyTimes="0;0.38;0.84;1" dur="4.4s" repeatCount="indefinite" />
    <animate attributeName="cy" values="3.5;10;10;3.5" keyTimes="0;0.38;0.84;1" dur="4.4s" repeatCount="indefinite" />
  </circle>
  <circle cx="3.5" cy="16.5" r="1.6" fill="#990F3D">
    <animate attributeName="cx" values="3.5;11;11;3.5" keyTimes="0;0.38;0.84;1" dur="4.4s" repeatCount="indefinite" />
    <animate attributeName="cy" values="16.5;10;10;16.5" keyTimes="0;0.38;0.84;1" dur="4.4s" repeatCount="indefinite" />
  </circle>
  <circle cx="18.5" cy="16.5" r="1.6" fill="#990F3D">
    <animate attributeName="cx" values="18.5;11;11;18.5" keyTimes="0;0.38;0.84;1" dur="4.4s" repeatCount="indefinite" />
    <animate attributeName="cy" values="16.5;10;10;16.5" keyTimes="0;0.38;0.84;1" dur="4.4s" repeatCount="indefinite" />
  </circle>
</svg></span><strong style="color:#990F3D;font-weight:700;"><span leaf="">高净值窄众靶心</span></strong></span>
    <span leaf=""> 筛出 </span>
    <span style="background-color:#FFF8F2;border-bottom:1.5px solid #E8D5C4;padding:1px 5px 1px 4px;margin:0 2px;border-radius:3px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-4.5px;margin-right:4px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="22" height="20" viewBox="0 0 22 20" style="display:block;overflow:hidden;">
  <polygon points="2,2.5 20,2.5 13.5,10.5 13.5,15 8.5,15 8.5,10.5" fill="#FDEEE1" stroke="#1C1917" stroke-width="1.1" stroke-linejoin="round" />
  <circle cx="7" cy="2" r="1.4" fill="#78716C">
    <animate attributeName="cy" values="1;8.5;8.5" keyTimes="0;0.35;1" dur="3.2s" repeatCount="indefinite" />
    <animate attributeName="opacity" values="1;0;0" keyTimes="0;0.35;1" dur="3.2s" repeatCount="indefinite" />
  </circle>
  <circle cx="15" cy="1.5" r="1.4" fill="#78716C">
    <animate attributeName="cy" values="1;8.5;8.5" keyTimes="0;0.40;1" dur="3.2s" repeatCount="indefinite" />
    <animate attributeName="opacity" values="1;0;0" keyTimes="0;0.40;1" dur="3.2s" repeatCount="indefinite" />
  </circle>
  <circle cx="11" cy="16" r="2.1" fill="#0D7680">
    <animate attributeName="cy" values="12;18.2;18.2" keyTimes="0;0.58;1" dur="3.2s" repeatCount="indefinite" />
    <animate attributeName="opacity" values="0;1;0" keyTimes="0;0.42;1" dur="3.2s" repeatCount="indefinite" />
  </circle>
</svg></span><strong style="color:#0D7680;font-weight:800;margin-right:2px;"><span leaf="">3.6%</span></strong><strong style="color:#1C1917;font-weight:700;"><span leaf="">高客单成交</span></strong></span>
    <span leaf="">。</span>
  </p>
  <p style="margin:0;font-size:15px;line-height:1.96;color:#292524;text-align:justify;">
    <span leaf="">第三组复利形态：跑通 </span>
    <span style="background-color:#FFF8F2;border-bottom:1.5px solid #E8D5C4;padding:1px 5px 1px 4px;margin:0 2px;border-radius:3px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-4.5px;margin-right:4px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="22" height="20" viewBox="0 0 22 20" style="display:block;overflow:hidden;">
  <line x1="1" y1="18" x2="21" y2="18" stroke="#1C1917" stroke-width="1.1" />
  <g transform="translate(6.25,18)"><g>
    <animateTransform attributeName="transform" type="scale" values="1,1;1,0.43;1,0.43;1,1" keyTimes="0;0.36;0.84;1" dur="4.3s" repeatCount="indefinite" />
    <rect x="-3.25" y="-15" width="6.5" height="15" fill="#990F3D" />
  </g></g>
  <g transform="translate(15.75,18)"><g>
    <animateTransform attributeName="transform" type="scale" values="1,0.4;1,1;1,1;1,0.4" keyTimes="0;0.36;0.84;1" dur="4.3s" repeatCount="indefinite" />
    <rect x="-3.25" y="-15" width="6.5" height="15" fill="#0D7680" />
  </g></g>
</svg></span><strong style="color:#1C1917;font-weight:700;"><span leaf="">获客砍半·复购翻倍</span></strong></span>
    <span leaf="">，沉淀 </span>
    <span style="background-color:#FFF8F2;border-bottom:1.5px solid #E8D5C4;padding:1px 5px 1px 4px;margin:0 2px;border-radius:3px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-4.5px;margin-right:4px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="24" height="20" viewBox="0 0 24 20" style="display:block;overflow:hidden;">
  <rect x="1.5" y="14" width="4" height="4.5" fill="#D6BEA8" />
  <rect x="7" y="10.5" width="4" height="8" fill="#0D7680" opacity="0">
    <animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.18;0.88;1" dur="4.4s" repeatCount="indefinite" />
  </rect>
  <rect x="12.5" y="6.5" width="4" height="12" fill="#0D7680" opacity="0">
    <animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;0.20;0.34;0.88;1" dur="4.4s" repeatCount="indefinite" />
  </rect>
  <rect x="18" y="2" width="4" height="16.5" fill="#990F3D" opacity="0">
    <animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;0.36;0.50;0.88;1" dur="4.4s" repeatCount="indefinite" />
  </rect>
</svg></span><strong style="color:#990F3D;font-weight:700;"><span leaf="">滚雪球复利资产</span></strong></span>
    <span leaf="">，经 </span>
    <span style="background-color:#FFF8F2;border-bottom:1.5px solid #E8D5C4;padding:1px 5px 1px 4px;margin:0 2px;border-radius:3px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-4.5px;margin-right:4px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 20 20" style="display:block;overflow:hidden;">
  <rect x="2" y="2" width="16" height="16" rx="2.5" fill="#FFFFFF" stroke="#0D7680" stroke-width="1.5">
    <animate attributeName="stroke-width" values="2.5;1.4;1.4" keyTimes="0;0.25;1" dur="4s" repeatCount="indefinite" />
  </rect>
  <polyline points="5.5,10.2 8.6,13.4 14.6,6.6" fill="none" stroke="#0D7680" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="18" stroke-dashoffset="18">
    <animate attributeName="stroke-dashoffset" values="18;0;0;18" keyTimes="0;0.28;0.88;1" dur="4s" repeatCount="indefinite" />
  </polyline>
</svg></span><strong style="color:#1C1917;font-weight:700;"><span leaf="">闭环已验算</span></strong></span>
    <span leaf=""> 守住 </span>
    <span style="background-color:#FFF8F2;border-bottom:1.5px solid #E8D5C4;padding:1px 5px 1px 4px;margin:0 2px;border-radius:3px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-4.5px;margin-right:4px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="22" height="20" viewBox="0 0 22 20" style="display:block;overflow:hidden;">
  <polygon points="8,18 14,18 11,11" fill="#1C1917" />
  <g>
    <animateTransform attributeName="transform" type="rotate" values="-14 11 11; 8 11 11; -10 11 11; -14 11 11" dur="4.2s" repeatCount="indefinite" />
    <line x1="2" y1="11" x2="20" y2="11" stroke="#A16207" stroke-width="2" stroke-linecap="round" />
    <circle cx="4" cy="8.5" r="2.5" fill="#0D7680" />
    <circle cx="18" cy="9.2" r="1.6" fill="#990F3D" />
  </g>
</svg></span><strong style="color:#A16207;font-weight:800;margin-right:2px;"><span leaf="">75:25</span></strong><strong style="color:#1C1917;font-weight:700;"><span leaf="">黄金精力配比</span></strong></span>
    <span leaf="">。</span>
  </p>
</section>
```

### C05 · 桑基现金流动态分流解剖图（`SANKEY CASHFLOW`）

```html
<section style="margin:18px 0 24px 0;background-color:#FFF8F2;border-top:2px solid #1C1917;border-bottom:1.5px solid #1C1917;padding:12px;">
  <section style="display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid #E8D5C4;padding-bottom:6px;margin-bottom:8px;">
    <span style="font-family:Menlo,SF Mono,Consolas,monospace;font-size:10px;font-weight:800;color:#990F3D;letter-spacing:0.8px;"><span leaf="">SANKEY CASHFLOW · 十万元月营收真实分流去向</span></span>
    <span style="font-family:Menlo,SF Mono,Consolas,monospace;font-size:9.5px;color:#0D7680;font-weight:700;"><span leaf="">UNIT: RMB</span></span>
  </section>
  <span data-ignore-width="" style="display:block;line-height:1;">
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 580 166" style="width:100%;height:auto;display:block;overflow:hidden;" width="100%">
      <!-- Left Source Trunk: x=8..112 (w=104) -->
      <rect x="8" y="40" width="104" height="88" rx="3" fill="#1C1917" />
      <text x="60" y="79" text-anchor="middle" font-size="15" font-weight="900" fill="#FFFFFF" font-family="Menlo,SF Mono,Consolas,monospace">¥100,000</text>
      <text x="60" y="101" text-anchor="middle" font-size="10.5" fill="#D6BEA8" font-family="-apple-system,BlinkMacSystemFont,PingFang SC,Hiragino Sans GB,Microsoft YaHei,sans-serif">月总营收 100%</text>

      <!-- Branch 1: 6% API & Tools -->
      <path d="M112,48 C210,48 245,26 346,26" fill="none" stroke="#990F3D" stroke-width="8" opacity="0.8" />
      <rect x="346" y="14" width="226" height="24" rx="2.5" fill="#FFFFFF" stroke="#990F3D" stroke-width="1" />
      <text x="358" y="30" font-size="11" font-weight="700" fill="#990F3D" font-family="-apple-system,BlinkMacSystemFont,PingFang SC,Hiragino Sans GB,Microsoft YaHei,sans-serif">算力与工具 · 6% (¥6,000)</text>

      <!-- Branch 2: 12% Channel Friction -->
      <path d="M112,64 C210,64 245,64 346,64" fill="none" stroke="#A16207" stroke-width="14" opacity="0.45" />
      <rect x="346" y="52" width="226" height="24" rx="2.5" fill="#FFFFFF" stroke="#D6BEA8" stroke-width="1" />
      <text x="358" y="68" font-size="11" font-weight="700" fill="#292524" font-family="-apple-system,BlinkMacSystemFont,PingFang SC,Hiragino Sans GB,Microsoft YaHei,sans-serif">渠道与损耗 · 12% (¥12,000)</text>

      <!-- Branch 3: 82% Net Profit River + Flowing Particles -->
      <path d="M112,102 C215,102 245,122 346,122" fill="none" stroke="#0D7680" stroke-width="48" opacity="0.22" />
      <path d="M112,102 C215,102 245,122 346,122" fill="none" stroke="#0D7680" stroke-width="2.2" stroke-dasharray="8 6">
        <animate attributeName="stroke-dashoffset" from="56" to="0" dur="1.8s" repeatCount="indefinite" />
      </path>
      <circle cx="120" cy="102" r="4" fill="#0D7680">
        <animate attributeName="cx" values="118;230;340" dur="2.4s" repeatCount="indefinite" />
        <animate attributeName="cy" values="102;112;122" dur="2.4s" repeatCount="indefinite" />
        <animate attributeName="opacity" values="0;1;0" dur="2.4s" repeatCount="indefinite" />
      </circle>
      <circle cx="120" cy="102" r="4" fill="#0D7680">
        <animate attributeName="cx" values="118;230;340" dur="2.4s" begin="1.2s" repeatCount="indefinite" />
        <animate attributeName="cy" values="102;112;122" dur="2.4s" begin="1.2s" repeatCount="indefinite" />
        <animate attributeName="opacity" values="0;1;0" dur="2.4s" repeatCount="indefinite" />
      </circle>

      <rect x="346" y="92" width="226" height="58" rx="3" fill="#0D7680" />
      <text x="360" y="118" font-size="14" font-weight="900" fill="#FFFFFF" font-family="-apple-system,BlinkMacSystemFont,PingFang SC,Hiragino Sans GB,Microsoft YaHei,sans-serif">净现金流 82% (¥82k)</text>
      <text x="360" y="138" font-size="10.5" fill="#E4F3F4" font-family="-apple-system,BlinkMacSystemFont,PingFang SC,Hiragino Sans GB,Microsoft YaHei,sans-serif">零坐班薪资 · 零场地租金</text>
    </svg>
  </span>
</section>
```

### C06 · 70/30 非对称主编页边审稿批注栏（`Editorial Marginalia`）

```html
<section style="margin:18px 0 22px 0;display:flex;align-items:stretch;gap:12px;">
  <section style="flex:19;min-width:0;">
    <p style="margin:0;font-size:15px;line-height:1.95;color:#292524;letter-spacing:0.4px;text-align:justify;"><span leaf="">真正值钱的从来不是省下几百块软件费，而是彻底砍掉跨工种沟通折损，让每一笔进账都具备极高赔率。</span></p>
  </section>
  <section style="flex:9;min-width:104px;background-color:#FFF8F2;border-left:2px solid #990F3D;padding:10px 9px;display:flex;flex-direction:column;justify-content:center;">
    <span style="font-family:Menlo,SF Mono,Consolas,monospace;font-size:8.5px;font-weight:800;color:#990F3D;letter-spacing:0.4px;margin-bottom:4px;"><span leaf="">审稿批注 · 01</span></span>
    <p style="margin:0;font-family:Songti SC,Noto Serif SC,STSong,Georgia,serif;font-size:12px;line-height:1.62;color:#1C1917;text-align:left;"><span leaf="">高毛利的本质是零沟通税：把跨工种返工变成确定性脚本。</span></p>
  </section>
</section>
```

### C07 · 2×2 商业变现战略四象限雷达图（`STRATEGIC 2×2 MATRIX`）

```html
<section style="margin:20px 0 24px 0;background-color:#FFF8F2;border-top:2px solid #1C1917;border-bottom:1.5px solid #1C1917;padding:12px;">
  <section style="display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid #E8D5C4;padding-bottom:6px;margin-bottom:8px;">
    <span style="font-family:Menlo,SF Mono,Consolas,monospace;font-size:10px;font-weight:800;color:#990F3D;letter-spacing:0.5px;"><span leaf="">2×2 MATRIX · 四类变现生存象限</span></span>
    <span style="font-size:10px;color:#0D7680;font-weight:700;flex-shrink:0;"><span leaf="">★ 右上黄金区</span></span>
  </section>
  <span data-ignore-width="" style="display:block;line-height:1;">
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 580 214" style="width:100%;height:auto;display:block;overflow:hidden;" width="100%">
      <!-- Left Axis Labels: x=0..46 | Left Col: x=48..310 (w=262) | Right Col: x=310..572 (w=262) -->
      <rect x="48" y="10" width="262" height="88" fill="#FFFFFF" stroke="#E8D5C4" stroke-width="1" />
      <rect x="310" y="10" width="262" height="88" fill="#E4F3F4" stroke="#0D7680" stroke-width="1.4" />
      <rect x="48" y="98" width="262" height="88" fill="#FDEEE1" stroke="#E8D5C4" stroke-width="1" />
      <rect x="310" y="98" width="262" height="88" fill="#FFFFFF" stroke="#E8D5C4" stroke-width="1" />

      <line x1="310" y1="6" x2="310" y2="192" stroke="#1C1917" stroke-width="1.4" />
      <line x1="42" y1="98" x2="576" y2="98" stroke="#1C1917" stroke-width="1.4" />

      <text x="22" y="58" text-anchor="middle" font-size="11" font-weight="800" fill="#1C1917" font-family="-apple-system,BlinkMacSystemFont,PingFang SC,Hiragino Sans GB,Microsoft YaHei,sans-serif">高溢价</text>
      <text x="22" y="146" text-anchor="middle" font-size="11" font-weight="700" fill="#78716C" font-family="-apple-system,BlinkMacSystemFont,PingFang SC,Hiragino Sans GB,Microsoft YaHei,sans-serif">低客单</text>
      <text x="179" y="206" text-anchor="middle" font-size="10.5" font-weight="700" fill="#78716C" font-family="-apple-system,BlinkMacSystemFont,PingFang SC,Hiragino Sans GB,Microsoft YaHei,sans-serif">◄ 重度人工介入</text>
      <text x="441" y="206" text-anchor="middle" font-size="10.5" font-weight="800" fill="#0D7680" font-family="-apple-system,BlinkMacSystemFont,PingFang SC,Hiragino Sans GB,Microsoft YaHei,sans-serif">标准化 SOP 复用 ►</text>

      <!-- Q2 Top-Left (x=66..298, avail=232px) -->
      <circle cx="68" cy="44" r="5" fill="#A16207" />
      <text x="82" y="48" font-size="12.5" font-weight="800" fill="#1C1917" font-family="-apple-system,BlinkMacSystemFont,PingFang SC,Hiragino Sans GB,Microsoft YaHei,sans-serif">传统重度定制外包</text>
      <text x="82" y="70" font-size="11" fill="#78716C" font-family="-apple-system,BlinkMacSystemFont,PingFang SC,Hiragino Sans GB,Microsoft YaHei,sans-serif">单价高但极耗精力，手停口停</text>

      <!-- Q3 Bottom-Left (x=66..298, avail=232px) -->
      <circle cx="68" cy="132" r="5" fill="#990F3D" />
      <text x="82" y="136" font-size="12.5" font-weight="800" fill="#990F3D" font-family="-apple-system,BlinkMacSystemFont,PingFang SC,Hiragino Sans GB,Microsoft YaHei,sans-serif">低价洗稿与廉价代做</text>
      <text x="82" y="158" font-size="11" fill="#292524" font-family="-apple-system,BlinkMacSystemFont,PingFang SC,Hiragino Sans GB,Microsoft YaHei,sans-serif">内卷价格战，月底倒贴算力费</text>

      <!-- Q4 Bottom-Right (x=328..560, avail=232px) -->
      <circle cx="332" cy="132" r="5" fill="#78716C" />
      <text x="346" y="136" font-size="12.5" font-weight="800" fill="#1C1917" font-family="-apple-system,BlinkMacSystemFont,PingFang SC,Hiragino Sans GB,Microsoft YaHei,sans-serif">纯泛流量矩阵搬运</text>
      <text x="346" y="158" font-size="11" fill="#78716C" font-family="-apple-system,BlinkMacSystemFont,PingFang SC,Hiragino Sans GB,Microsoft YaHei,sans-serif">同质化严重，极易触发限流</text>

      <!-- Q1 Top-Right Golden Quadrant with Radar Pulse (x=328..560, avail=232px) -->
      <circle cx="334" cy="44" r="12" fill="none" stroke="#0D7680" stroke-width="1.5">
        <animate attributeName="r" values="5;19;5" dur="2.5s" repeatCount="indefinite" />
        <animate attributeName="opacity" values="0.9;0.05;0.9" dur="2.5s" repeatCount="indefinite" />
      </circle>
      <circle cx="334" cy="44" r="5" fill="#0D7680" />
      <text x="350" y="48" font-size="12.5" font-weight="900" fill="#0D7680" font-family="-apple-system,BlinkMacSystemFont,PingFang SC,Hiragino Sans GB,Microsoft YaHei,sans-serif">开源引流 + 产品化服务</text>
      <text x="350" y="70" font-size="11" font-weight="600" fill="#1C1917" font-family="-apple-system,BlinkMacSystemFont,PingFang SC,Hiragino Sans GB,Microsoft YaHei,sans-serif">Skill 跑八成工序，人抓核心审美</text>
    </svg>
  </span>
</section>
```

### C08 · 浮动水位冰山护城河剖面图（`ICEBERG MOAT ANATOMY`）

```html
<section style="margin:20px 0 24px 0;border-top:2px solid #1C1917;border-bottom:1.5px solid #1C1917;background-color:#FFF8F2;">
  <section style="padding:10px 12px 6px 12px;border-bottom:1px solid #E8D5C4;">
    <span style="font-family:Menlo,SF Mono,Consolas,monospace;font-size:10px;font-weight:800;color:#990F3D;letter-spacing:0.8px;"><span leaf="">ICEBERG MOAT ANATOMY · 水面表象 15% 与水下壁垒 85%</span></span>
  </section>
  <span data-ignore-width="" style="display:block;line-height:1;">
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 580 206" style="width:100%;height:auto;display:block;overflow:hidden;" width="100%">
      <rect x="0" y="0" width="580" height="72" fill="#FFF8F2" />
      <rect x="0" y="72" width="580" height="134" fill="#E4F3F4" />

      <!-- Iceberg Polygon on Left (x=48..198) -->
      <polygon points="78,72 114,22 146,38 166,18 196,72" fill="#FFFFFF" stroke="#1C1917" stroke-width="1.3" />
      <polygon points="78,72 196,72 220,122 186,190 116,196 58,150 52,102" fill="#CBE4E7" stroke="#0D7680" stroke-width="1.3" />

      <!-- Gently Undulating Sine Waterline -->
      <g>
        <animateTransform attributeName="transform" type="translate" values="0,0; -36,0; 0,0" dur="5.6s" repeatCount="indefinite" />
        <path d="M-20,72 Q15,67 50,72 T120,72 T190,72 T260,72 T330,72 T400,72 T470,72 T540,72 T610,72" fill="none" stroke="#0D7680" stroke-width="2.1" />
      </g>
      <rect x="12" y="62" width="68" height="15" rx="2" fill="#0D7680" />
      <text x="46" y="72.5" text-anchor="middle" font-size="8.5" font-weight="800" fill="#FFFFFF" font-family="Menlo,SF Mono,Consolas,monospace">WATERLINE</text>

      <!-- Right Callouts (x=236..566, 330px room!) -->
      <text x="236" y="36" font-size="12" font-weight="800" fill="#1C1917" font-family="-apple-system,BlinkMacSystemFont,PingFang SC,Hiragino Sans GB,Microsoft YaHei,sans-serif">水面之上 15%：公开模型与通用提示词</text>
      <text x="236" y="55" font-size="11" fill="#78716C" font-family="-apple-system,BlinkMacSystemFont,PingFang SC,Hiragino Sans GB,Microsoft YaHei,sans-serif">零门槛易复制，今天火明天就被同行照搬</text>

      <text x="236" y="108" font-size="12" font-weight="800" fill="#0D7680" font-family="-apple-system,BlinkMacSystemFont,PingFang SC,Hiragino Sans GB,Microsoft YaHei,sans-serif">-20m 私有资产：自研 Skill 与高审美规范库</text>
      <text x="236" y="144" font-size="12" font-weight="800" fill="#1C1917" font-family="-apple-system,BlinkMacSystemFont,PingFang SC,Hiragino Sans GB,Microsoft YaHei,sans-serif">-45m 行业判断：懂哪两成绝不交给 AI</text>
      <text x="236" y="180" font-size="12" font-weight="800" fill="#990F3D" font-family="-apple-system,BlinkMacSystemFont,PingFang SC,Hiragino Sans GB,Microsoft YaHei,sans-serif">-75m 信任复利：长期真实踩坑攒下的读者背书</text>
    </svg>
  </span>
</section>
```

### C09 · 古铜金精力分配天平 + `begin="touchstart; click"` 朱红火漆印保密底稿信封 + 报社印记尾署

```html
<section style="margin:18px 0 12px 0;">
  <section style="margin:20px 0 22px 0;border-top:2px solid #1C1917;border-bottom:1.5px solid #1C1917;background-color:#FFF8F2;">
  <span data-ignore-width="" style="display:block;line-height:1;">
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 580 96" style="width:100%;height:auto;display:block;overflow:hidden;" width="100%">
      <text x="14" y="20" font-size="10" font-weight="800" fill="#990F3D" font-family="Menlo,SF Mono,Consolas,monospace" letter-spacing="0.8">CAPITAL ALLOCATION SCALE · 一人公司精力分配天平</text>
      <polygon points="282,88 298,88 290,48" fill="#1C1917" />
      <g>
        <animateTransform attributeName="transform" type="rotate" values="-6 290 50; -2.5 290 50; -6 290 50" dur="4.6s" repeatCount="indefinite" />
        <line x1="130" y1="50" x2="450" y2="50" stroke="#A16207" stroke-width="2.5" stroke-linecap="round" />
        <circle cx="290" cy="50" r="3.8" fill="#990F3D" />
        <rect x="98" y="64" width="104" height="20" rx="2.5" fill="#0D7680" />
        <text x="150" y="78" text-anchor="middle" font-size="10.5" font-weight="800" fill="#FFFFFF" font-family="-apple-system,BlinkMacSystemFont,PingFang SC,Hiragino Sans GB,Microsoft YaHei,sans-serif">选题与信任 75%</text>
        <rect x="378" y="64" width="104" height="20" rx="2.5" fill="#990F3D" />
        <text x="430" y="78" text-anchor="middle" font-size="10.5" font-weight="800" fill="#FFFFFF" font-family="-apple-system,BlinkMacSystemFont,PingFang SC,Hiragino Sans GB,Microsoft YaHei,sans-serif">机械执行 25%</text>
      </g>
    </svg>
  </span>
</section>

<section style="margin:20px 0 22px 0;">
  <span data-ignore-width="" style="display:block;line-height:1;">
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 580 132" style="width:100%;height:auto;display:block;cursor:pointer;overflow:hidden;" width="100%">
      <rect x="1" y="1" width="578" height="130" rx="3" fill="#FFF8F2" stroke="#990F3D" stroke-width="1.5" />
      <text x="20" y="26" font-size="10" font-weight="800" fill="#990F3D" font-family="Menlo,SF Mono,Consolas,monospace" letter-spacing="0.8">CONFIDENTIAL MEMO · 一人业务立项三问验算底稿</text>
      <line x1="20" y1="34" x2="560" y2="34" stroke="#E8D5C4" stroke-width="1" />
      <text x="20" y="62" font-size="13.5" font-weight="800" fill="#1C1917" font-family="Songti SC,Noto Serif SC,STSong,Georgia,serif">1. 客单底线：单笔净利大于 500 元，避免流量成本倒挂；</text>
      <text x="20" y="89" font-size="13.5" font-weight="800" fill="#0D7680" font-family="Songti SC,Noto Serif SC,STSong,Georgia,serif">2. 杠杆红线：七成以上重复工序可封装进 Skill 自动跑通；</text>
      <text x="20" y="116" font-size="13.5" font-weight="800" fill="#990F3D" font-family="Songti SC,Noto Serif SC,STSong,Georgia,serif">3. 复利检验：每次交付能否沉淀为开源声誉或长效资产？</text>

      <g>
        <animate attributeName="opacity" from="1" to="0" dur="0.32s" begin="touchstart; click" fill="freeze" />
        <animateTransform attributeName="transform" type="translate" from="0,0" to="0,145" dur="0.01s" begin="touchstart+0.32s; click+0.32s" fill="freeze" />
        <rect x="1" y="1" width="578" height="130" rx="3" fill="#FDEEE1" stroke="#1C1917" stroke-width="1.3" />
        <polygon points="2,2 290,64 578,2" fill="#FFF8F2" stroke="#D6BEA8" stroke-width="1.2" />
        <circle cx="290" cy="58" r="21" fill="#990F3D" />
        <circle cx="290" cy="58" r="17" fill="none" stroke="#FDEEE1" stroke-width="1" stroke-dasharray="3 2" />
        <text x="290" y="62" text-anchor="middle" font-size="11" font-weight="900" fill="#FFFFFF" font-family="Songti SC,Noto Serif SC,STSong,Georgia,serif">启封</text>
        <text x="290" y="108" text-anchor="middle" font-size="12.5" font-weight="700" fill="#1C1917" font-family="Songti SC,Noto Serif SC,STSong,Georgia,serif">轻触朱红火漆印 · 拆阅《立项三问验算底稿》</text>
        <rect x="0" y="0" width="580" height="132" fill="#FFFFFF" opacity="0" />
      </g>
    </svg>
  </span>
</section>
  <section style="margin:26px 0 10px 0;padding-top:10px;border-top:2.5px solid #1C1917;">
  <section style="border-top:1px solid #990F3D;padding-top:8px;display:flex;align-items:center;justify-content:space-between;">
    <span style="font-family:Songti SC,Noto Serif SC,STSong,Georgia,serif;font-size:11.5px;font-weight:900;color:#1C1917;letter-spacing:1px;"><span leaf="">∎ 阿胖 AI 手记 · 商业与效率内参样刊</span></span>
    <span style="font-family:Georgia,serif;font-style:italic;font-size:11px;color:#78716C;"><span leaf="">Live Data-Ink · v3.0</span></span>
  </section>
</section>
</section>
```

---

## 3. 装配蓝图（Assembly Blueprint）

1. **报头定调**：首屏放置 `C02 财经大报双线刊头` + `C01 首字下沉开篇段`，迅速建立严肃高客单研报气场。
2. **一处一态、绝不重复**：全篇挑选 8 ~ 12 处核心商业指标，从 `C04 十二种数据活体行内仪器` 中逐一取用**不同几何动作**（圆环切饼、心电脉冲、剪刀差、双端卡尺、滚轮翻牌、表盘摆针、靶心收敛、漏斗滴落、对冲双柱、阶梯垒砖、验算方印、天平摆锤），严禁同一个进度条重复刷屏。
3. **重型分析图表穿插**：每章配一张大尺寸分析图谱（`C05 桑基分流`、`C07 四象限雷达`、`C08 浮动冰山`），辅以 1 ~ 2 处 `C06 70/30 页边审稿批注` 调节阅读节奏。
4. **互动收束**：文末使用 `C09 古铜金天平 + 朱红火漆印点击启封底稿` 与 `∎` 报社印记收尾。

---

## 4. 题材配方（Genre Recipes）

- **商业拆解 / 搞钱副业复盘 / 一人公司账本**：重点启用 `C05 桑基现金流分流图` + `C07 四象限生存矩阵` + `C04 圆环切饼/卡尺夹逼/剪刀差`。
- **行业深度研报 / 财报解读 / 趋势洞察**：重点启用 `C02 效率溢价折线报头` + `C08 浮动水位冰山卡` + 多处 `C06 主编审稿批注`。
- **方法论沉淀 / 职场认知 / 产品立项评估**：重点启用 `C04 漏斗滴落/靶心聚焦/滚轮翻牌` + `C09 天平与火漆启封立项三问`。

---

## 5. 语义映射（Semantic Mapping）

| 原稿语义元素 | 映射组件编号 | 防撞字与审美铁律 |
| :--- | :--- | :--- |
| 全文刊头与核心摘要 | `C02` 双线大报刊头 + 微折线 | 右侧配常驻引导折线 + 动态松石绿脉冲 |
| 首段导语 | `C01` 首字下沉开篇段 | 42×44px 鲑粉酒红顶线衬线首字格 |
| 一级章节标题 | `C03` 罗马数字双线章节头 | `SECTION I..IV` + 右侧菱形锚点 |
| 毛利率/成本/转化率/复利等词 | `C04` 12 种数据活体行内芯片 | **固定尺寸纯图形 SVG + 原生 HTML 文字**，绝不撞字 |
| 营收成本结构拆解 | `C05` 桑基现金流动态分流图 | 右侧说明框预留 ≥220px 宽度 |
| 核心观点点拨 | `C06` 70/30 页边主编批注栏 | 原生 Flex 分栏，窄屏自动折行 |
| 模式优劣对比 | `C07` 2×2 四象限雷达图 | 每象限标题控制在 12 字以内 |
| 显性与隐性壁垒分析 | `C08` 浮动水位冰山剖面图 | 正弦波浪水位线 + 三层水下深度标尺 |
| 文末核心干货彩蛋 | `C09` 朱红火漆印 `begin="touchstart; click"` 信封 | 轻触破封展示三问底稿 |
