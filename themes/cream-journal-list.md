# 奶油贴纸清单（Cream Journal List · `cream-journal-list`）

> 奶油色纸张、圆角相框和手账式编号。适合工具清单、教程与配图较多的文章。

---

## 1. 视觉令牌（Design Tokens）

| 令牌名 | 色值 / 参数 | 用途规范 |
| :--- | :--- | :--- |
| `canvas` | `#FFFFFF` | 纯白主画布，与微信界面及白底截图无缝衔接 |
| `cream_card` / `mint_card` | `#FFFDF6` / `#F8FAF9` | 奶杏色收藏卡片底色与薄荷白打卡清单底色（圆角 `14px`） |
| `ink` / `body` | `#1F2937` / `#374151` | 柔和深炭标题色与 `15px / 1.96` 松弛感正文色 |
| `forest` / `forest_tint` | `#2E7D5B` / `#EAF5EF` | 森林抹茶绿主点睛色（编号胶囊、完成打勾、放大镜） |
| `honey` / `honey_tint` | `#F59E0B` / `#FEF3C7` | 暖琥珀黄五星评分与荧光马克笔高亮底色 |
| `coral` / `border` | `#E86F52` / `#EFE8D5` | 珊瑚橘丝带书签点缀与暖燕麦 `1px` 细柔边线 |

---

## 2. 组件目录（Component Catalog）

### C01 · 松弛感纯白主画布容器

```html
<section style="max-width:677px;margin:0 auto;padding:14px 15px 28px 15px;background-color:#FFFFFF;font-family:-apple-system,BlinkMacSystemFont,PingFang SC,Hiragino Sans GB,Microsoft YaHei,sans-serif;color:#374151;line-height:1.96;letter-spacing:0.4px;box-sizing:border-box;overflow-x:hidden;">
  <p style="margin:0;"><span leaf="">像翻阅一本周末午后的轻杂志手账，清爽、松弛、久看不累。</span></p>
</section>
```

### C02 · 半透明和纸胶带周刊刊头 + 呼吸五星徽章

```html
<section style="margin:6px 0 24px 0;background-color:#FFFDF6;border:1px solid #EFE8D5;border-radius:14px;padding:0 16px 16px 16px;">
  <span data-ignore-width="" style="display:block;line-height:1;text-align:center;">
    <svg xmlns="http://www.w3.org/2000/svg" width="110" height="18" viewBox="0 0 110 18" style="display:inline-block;margin-top:-6px;overflow:hidden;">
      <polygon points="4,2 106,0 103,16 1,17" fill="#CBE4D6" fill-opacity="0.85" />
    </svg>
  </span>
  <section style="display:flex;justify-content:space-between;align-items:center;margin:6px 0 8px 0;">
    <span style="font-size:11px;font-weight:700;color:#2E7D5B;background-color:#EAF5EF;padding:2px 9px;border-radius:999px;"><span leaf="">VOL.05 · 灵感工具手账</span></span>
    <span data-ignore-width="" style="display:inline-block;line-height:1;flex-shrink:0;">
      <svg xmlns="http://www.w3.org/2000/svg" width="68" height="16" viewBox="0 0 68 16" style="display:block;overflow:hidden;">
        <circle cx="8" cy="8" r="4" fill="#F59E0B" />
        <circle cx="21" cy="8" r="4" fill="#F59E0B" />
        <circle cx="34" cy="8" r="4" fill="#F59E0B" />
        <circle cx="47" cy="8" r="4" fill="#F59E0B" />
        <circle cx="60" cy="8" r="4" fill="#F59E0B">
          <animate attributeName="opacity" values="0.25;1;0.25" dur="2.2s" repeatCount="indefinite" />
        </circle>
      </svg>
    </span>
  </section>
  <p style="margin:0 0 6px 0;font-size:20px;font-weight:800;color:#1F2937;line-height:1.4;"><span leaf="">阿胖私藏的年度效率神器清单</span></p>
  <p style="margin:0;font-size:13px;color:#6B7280;line-height:1.65;"><span leaf="">扔掉厚重说明书，像贴手账一样轻松搭好你的个人自动化工作台。</span></p>
</section>
```

### C03 · 抹茶绿圆角胶囊章节标题

```html
<section style="margin:32px 0 16px 0;display:flex;align-items:center;gap:9px;">
  <span style="background-color:#2E7D5B;color:#FFFFFF;font-size:11px;font-weight:800;padding:3px 10px;border-radius:999px;flex-shrink:0;"><span leaf="">PART 01</span></span>
  <span style="font-size:18px;font-weight:800;color:#1F2937;line-height:1.4;"><span leaf="">三件每天高频打开的主力神器</span></span>
</section>
```

### C04 · 十二枚不重复「手账轻贴纸」行内微动效组（图文物理隔离零撞字）

```html
<section style="margin:0 0 18px 0;">
  <p style="margin:0 0 12px 0;font-size:15px;line-height:1.96;color:#374151;text-align:justify;">
    <span leaf="">第一组手账贴纸：</span>
    <span style="background-color:#FEF3C7;padding:1px 6px;border-radius:5px;margin:0 2px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-3.5px;margin-right:3.5px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="18" height="16" viewBox="0 0 18 16" style="display:block;overflow:hidden;"><line x1="3.5" y1="11.5" x2="14.5" y2="11.5" stroke="#F59E0B" stroke-width="4.6" stroke-linecap="round" stroke-dasharray="11" stroke-dashoffset="0"><animate attributeName="stroke-dashoffset" values="9;0;0;9" keyTimes="0;0.35;0.85;1" dur="4s" repeatCount="indefinite" /></line><polygon points="4,9 9,2 13,2 8,9" fill="#1F2937" /></svg></span><strong style="color:#1F2937;font-weight:700;"><span leaf="">两分钟上手</span></strong></span>
    <span leaf="">、</span>
    <span style="background-color:#EAF5EF;padding:1px 6px;border-radius:5px;margin:0 2px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-3.5px;margin-right:3.5px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="18" height="16" viewBox="0 0 18 16" style="display:block;overflow:hidden;"><g><animateTransform attributeName="transform" type="translate" values="-2,0; 3,0; -2,0" dur="3.2s" repeatCount="indefinite" /><circle cx="7.5" cy="7" r="4.5" fill="#FFFFFF" stroke="#2E7D5B" stroke-width="1.6" /><line x1="11" y1="10.5" x2="15" y2="14.5" stroke="#2E7D5B" stroke-width="1.8" stroke-linecap="round" /></g></svg></span><strong style="color:#1F2937;font-weight:700;"><span leaf="">隐藏玩法</span></strong></span>
    <span leaf="">、</span>
    <span style="background-color:#FFF1EE;padding:1px 6px;border-radius:5px;margin:0 2px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-3.5px;margin-right:3.5px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 16 16" style="display:block;overflow:hidden;"><polygon points="3,1 13,1 13,15 8,11.5 3,15" fill="#E86F52"><animateTransform attributeName="transform" type="translate" values="0,-3; 0,0; 0,-3" dur="3.6s" repeatCount="indefinite" /></polygon></svg></span><strong style="color:#1F2937;font-weight:700;"><span leaf="">建议收藏</span></strong></span>
    <span leaf="">、</span>
    <span style="background-color:#FEF3C7;padding:1px 6px;border-radius:5px;margin:0 2px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-3.5px;margin-right:3.5px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 16 16" style="display:block;overflow:hidden;"><circle cx="8" cy="7" r="4.5" fill="#F59E0B"><animate attributeName="opacity" values="0.35;1;0.35" dur="2s" repeatCount="indefinite" /></circle><rect x="6" y="12" width="4" height="2.5" rx="1" fill="#1F2937" /></svg></span><strong style="color:#1F2937;font-weight:700;"><span leaf="">新灵感</span></strong></span>
    <span leaf="">。</span>
  </p>
  <p style="margin:0 0 12px 0;font-size:15px;line-height:1.96;color:#374151;text-align:justify;">
    <span leaf="">第二组手账贴纸：</span>
    <span style="background-color:#FEF3C7;padding:1px 6px;border-radius:5px;margin:0 2px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-3.5px;margin-right:3.5px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 16 16" style="display:block;overflow:hidden;"><polygon points="8,1.5 10,6 14.8,6.4 11.2,9.6 12.3,14.3 8,11.8 3.7,14.3 4.8,9.6 1.2,6.4 6,6" fill="#F59E0B"><animateTransform attributeName="transform" type="scale" values="0.82,0.82; 1.05,1.05; 0.82,0.82" dur="2.8s" repeatCount="indefinite" /></polygon></svg></span><strong style="color:#1F2937;font-weight:700;"><span leaf="">五星推荐</span></strong></span>
    <span leaf="">、</span>
    <span style="background-color:#EAF5EF;padding:1px 6px;border-radius:5px;margin:0 2px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-3.5px;margin-right:3.5px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 16 16" style="display:block;overflow:hidden;"><circle cx="8" cy="8" r="6.5" fill="#2E7D5B" /><polyline points="4.8,8.2 7.1,10.6 11.4,5.6" fill="none" stroke="#FFFFFF" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="14" stroke-dashoffset="0"><animate attributeName="stroke-dashoffset" values="14;0;0;14" keyTimes="0;0.3;0.88;1" dur="3.8s" repeatCount="indefinite" /></polyline></svg></span><strong style="color:#1F2937;font-weight:700;"><span leaf="">亲测稳妥</span></strong></span>
    <span leaf="">、</span>
    <span style="background-color:#EAF5EF;padding:1px 6px;border-radius:5px;margin:0 2px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-3.5px;margin-right:3.5px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 16 16" style="display:block;overflow:hidden;"><g><animateTransform attributeName="transform" type="rotate" values="-8 8 8; 8 8 8; -8 8 8" dur="3.6s" repeatCount="indefinite" /><path d="M6,11V5a2.5,2.5 0 0,1 5,0v6.5a3.8,3.8 0 0,1 -7.6,0V5.5" fill="none" stroke="#2E7D5B" stroke-width="1.5" stroke-linecap="round" /></g></svg></span><strong style="color:#1F2937;font-weight:700;"><span leaf="">置顶固定</span></strong></span>
    <span leaf="">、</span>
    <span style="background-color:#FEF3C7;padding:1px 6px;border-radius:5px;margin:0 2px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-3.5px;margin-right:3.5px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="18" height="16" viewBox="0 0 18 16" style="display:block;overflow:hidden;"><rect x="3" y="7" width="9" height="7" rx="2" fill="#9E7B4F" /><path d="M12,8.5h2a1.5,1.5 0 0,1 0,3h-2" fill="none" stroke="#9E7B4F" stroke-width="1.3" /><path d="M5.5,5.5v-3 M9.5,5.5v-3" stroke="#D97706" stroke-width="1.3" stroke-linecap="round"><animate attributeName="opacity" values="0.2;1;0.2" dur="2.2s" repeatCount="indefinite" /></path></svg></span><strong style="color:#1F2937;font-weight:700;"><span leaf="">喝杯咖啡跑完</span></strong></span>
    <span leaf="">。</span>
  </p>
  <p style="margin:0;font-size:15px;line-height:1.96;color:#374151;text-align:justify;">
    <span leaf="">第三组手账贴纸：</span>
    <span style="background-color:#F3F4F6;padding:1px 6px;border-radius:5px;margin:0 2px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-3.5px;margin-right:3.5px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="18" height="16" viewBox="0 0 18 16" style="display:block;overflow:hidden;"><rect x="2" y="4" width="14" height="10" rx="2" fill="#1F2937" /><circle cx="9" cy="9" r="3" fill="#FFFFFF"><animate attributeName="r" values="3;1.2;3" keyTimes="0;0.18;1" dur="3.4s" repeatCount="indefinite" /></circle></svg></span><strong style="color:#1F2937;font-weight:700;"><span leaf="">一键定格</span></strong></span>
    <span leaf="">、</span>
    <span style="background-color:#FEF3C7;padding:1px 6px;border-radius:5px;margin:0 2px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-3.5px;margin-right:3.5px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 16 16" style="display:block;overflow:hidden;"><polygon points="2,2 11,2 14,5 14,14 2,14" fill="#FEF3C7" stroke="#D97706" stroke-width="1.2" /><polygon points="11,2 11,5 14,5" fill="#F59E0B"><animate attributeName="opacity" values="0.4;1;0.4" dur="3s" repeatCount="indefinite" /></polygon></svg></span><strong style="color:#1F2937;font-weight:700;"><span leaf="">随手便利贴</span></strong></span>
    <span leaf="">、</span>
    <span style="background-color:#FFF1EE;padding:1px 6px;border-radius:5px;margin:0 2px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-3.5px;margin-right:3.5px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="20" height="16" viewBox="0 0 20 16" style="display:block;overflow:hidden;"><path d="M1,10 Q5,5 9.5,10 T18.5,10" fill="none" stroke="#E86F52" stroke-width="2" stroke-linecap="round" stroke-dasharray="26" stroke-dashoffset="0"><animate attributeName="stroke-dashoffset" values="26;0;0;26" keyTimes="0;0.35;0.85;1" dur="4s" repeatCount="indefinite" /></path></svg></span><strong style="color:#1F2937;font-weight:700;"><span leaf="">重点划线</span></strong></span>
    <span leaf="">、</span>
    <span style="background-color:#FFF1EE;padding:1px 6px;border-radius:5px;margin:0 2px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-3.5px;margin-right:3.5px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 16 16" style="display:block;overflow:hidden;"><g><animateTransform attributeName="transform" type="translate" values="0,0; 0,-1.5; 0,0" dur="2.4s" repeatCount="indefinite" /><path d="M8,13.5 C8,13.5 2,9.5 2,5.5 A3,3 0 0,1 8,4.5 A3,3 0 0,1 14,5.5 C14,9.5 8,13.5 8,13.5 Z" fill="#E86F52" /></g></svg></span><strong style="color:#1F2937;font-weight:700;"><span leaf="">真香私藏</span></strong></span>
    <span leaf="">。</span>
  </p>
</section>
```

### C05 · 拍立得编号收藏卡（`No.01` 神器 / 书单 / 好物盘点专用）

```html
<section style="margin:20px 0 22px 0;background-color:#FFFDF6;border:1px solid #EFE8D5;border-radius:14px;padding:14px;">
  <section style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;">
    <span style="background-color:#2E7D5B;color:#FFFFFF;font-size:11px;font-weight:800;padding:2px 9px;border-radius:999px;"><span leaf="">No. 01 · 必装推荐</span></span>
    <span style="font-size:12px;font-weight:700;color:#D97706;flex-shrink:0;"><span leaf="">★★★★★ 9.8分</span></span>
  </section>
  <p style="margin:0 0 8px 0;font-size:16.5px;font-weight:800;color:#1F2937;"><span leaf="">WorkBuddy × 37种画风直出插件</span></p>
  <p style="margin:0 0 12px 0;font-size:13.5px;color:#4B5563;line-height:1.8;"><span leaf="">发一句大白话自动配齐解说词、动画分镜与自然旁白，切到免费模型还能 0 积分跑通。</span></p>
  <section style="background-color:#FFFFFF;border:1px solid #EAE4D3;border-radius:10px;padding:9px 12px;display:flex;justify-content:space-between;font-size:12px;color:#6B7280;">
    <span><span leaf="">上手：2 分钟</span></span>
    <span><span leaf="">消耗：0 积分</span></span>
    <span style="color:#2E7D5B;font-weight:700;"><span leaf="">亲测零乱码</span></span>
  </section>
</section>
```

### C06 · 相纸留白截图框与便利贴提示词卡

```html
<section style="margin:18px 0 22px 0;background-color:#FFFDF6;border:1px solid #EFE8D5;border-radius:12px;padding:10px;">
  <section style="line-height:0;border-radius:8px;overflow:hidden;">
    <span leaf=""><img src="https://mmbiz.qpic.cn/mmbiz_png/XXRDicaNweLoqvUQVEwNpA6h6ZGqpk5SF3ibWQicNRicw3NiaLbIeas0D9FKTZo7yD1iag6ibkGdOBUibDUNJPyjHrp4gbIdFLI72hibuKYcgNZNSPks/640?wx_fmt=png&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=0" referrerpolicy="no-referrer" alt="相纸实操截图" style="max-width:100%;height:auto;display:block;margin:0 auto;" /></span>
  </section>
  <p style="margin:8px 0 0 0;font-size:12px;color:#6B7280;text-align:center;"><span leaf="">▲ 贴纸记录：安装完成后直接自然语言调用</span></p>
</section>
```

### C07 ·  `begin="click"` 圆环轻触打勾清单

```html
<section style="margin:20px 0 16px 0;background-color:#F8FAF9;border:1px solid #E2ECE7;border-radius:14px;padding:14px;">
  <section style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;">
    <span style="font-size:13px;font-weight:800;color:#1F2937;"><span leaf="">出片前随手打卡清单</span></span>
    <span style="font-size:11.5px;color:#2E7D5B;font-weight:700;flex-shrink:0;"><span leaf="">点击整行打勾 ↓</span></span>
  </section>
  <section style="line-height:1;margin-bottom:8px;">
    <svg xmlns="http://www.w3.org/2000/svg" width="420" height="46" viewBox="0 0 420 46" style="width:100%;height:auto;display:block;cursor:pointer;">
      <g fill="#FFFFFF">
        <animate attributeName="fill" from="#FFFFFF" to="#2E7D5B" dur="0.12s" begin="click" restart="never" fill="freeze" />
        <rect x="1" y="1" width="418" height="44" rx="10" fill="#FFFFFF" stroke="#E5E7EB" />
        <circle cx="22" cy="23" r="10" stroke="#CBD5E1" stroke-width="1.5" />
        <text x="42" y="27.5" font-size="13.5" font-weight="600" fill="#1F2937" font-family="PingFang SC,sans-serif">直接对话让智能体全网拉取安装，别搜内置商城</text>
        <polyline points="17.6,23.2 20.8,26.6 26.2,20.2" fill="none" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />
      </g>
    </svg>
  </section>
</section>
```

### C08 · 440px 滑动手账资料框（长提示词 / 长对话摘录防刷屏专用，严禁将滚动样式写在 `<span leaf>` 上）

```html
<section style="margin:18px 0 22px 0;background-color:#FFFDF6;border:1px solid #EFE8D5;border-radius:14px;padding:12px;">
  <section style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;padding-bottom:6px;border-bottom:1px dashed #E5DEC9;">
    <span style="font-size:11.5px;font-weight:800;color:#2E7D5B;"><span leaf="">NOTEBOOK · 完整资料摘录</span></span>
    <span style="font-size:11px;color:#9CA3AF;"><span leaf="">↕ 框内上下滑动查看</span></span>
  </section>
  <section style="max-height:440px;overflow-y:auto;background-color:#FFFFFF;border:1px solid #EAE4D3;border-radius:10px;padding:12px 14px;">
    <p style="margin:0 0 10px 0;font-size:13.5px;line-height:1.85;color:#374151;"><span leaf="">第一段完整提示词或长对话记录，统一放在独立段落标签中，保持纯净无样式叶子包裹。</span></p>
    <p style="margin:0;font-size:13.5px;line-height:1.85;color:#374151;"><span leaf="">第二段补充参数或实操输出摘要，避免超长文本撑满整屏。</span></p>
  </section>
</section>
```

---

## 3. 装配蓝图（Assembly Blueprint）

1. **轻快开篇**：顶部使用 `C02 和纸胶带周刊刊头`，瞬间拉近与读者的距离。
2. **卡片盘点**：遇到多工具推荐、年度书单或步骤拆解时，依次排布 `C05 拍立得编号收藏卡（No.01..N）`。
3. **语义微贴纸**：正文重点词从 `C04` 12 枚不重复微贴纸中按词义取用，单段最多 2 处。
4. **治愈打卡收尾**：默认使用文字清单，只有明确要求试验交互时才用 C07。

---

## 4. 题材配方（Genre Recipes）

- **10 大神器合集 / 年度好物盘点 / 书单影单推荐**：主力使用 `C05 拍立得收藏卡` + 五星点亮评分。
- **新手零基础入门教程 / 周末灵感周刊**：主力使用 `C02 和纸胶带刊头` + `C06 相纸截图框` + `C07 圆环打勾清单`。

---

## 5. 语义映射（Semantic Mapping）

| 原稿语义元素 | 映射组件编号 | 防撞字与呼吸感约束 |
| :--- | :--- | :--- |
| 篇首导语与期号 | `C02` 和纸胶带奶杏刊头 | 圆角 `14px`，禁止粗黑边框 |
| 一级分节标题 | `C03` 抹茶绿胶囊标题 | 简洁明快 |
| 重点短语与推荐词 | `C04` 12 枚手账贴纸微动效 | **纯图形 SVG + 原生 HTML 文字**，一眼懂词义 |
| 单个工具/条目介绍 | `C05` `No.01` 拍立得收藏卡 | 底部三栏精简指标 |
| 截图展示 | `C06` 相纸留白截图框 | 柔和 `1px` 暖米边线 |
| 总结清单/行动项 | `C07` 圆环轻触打勾清单 | 逐行打勾，需手机预览，另有静态版 |
