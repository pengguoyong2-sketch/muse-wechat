# 宋韵天青画笺（Song Celadon Scroll · `song-celadon-scroll`）

> 以青瓷色、书卷式留白和器物轮廓组织随笔。

---

## 1. 视觉令牌（Design Tokens）

| 令牌名 | 色值 / 参数 | 用途规范 |
| :--- | :--- | :--- |
| `canvas` | `#FFFFFF` | 纯白外画布，无缝融入微信原生阅读界面 |
| `xuan_paper` / `deep` | `#FAF8F4` / `#F3EFE6` | 手工宣纸内卡底色与宋式绫绢装裱浅米灰 |
| `pine_ink` / `body_ink` | `#1F2423` / `#363C3A` | 松烟浓墨标题色与 `15.2px / 2.04` 茶墨正文 |
| `celadon` / `pale` | `#5B7A72` / `#DCE6E3` | 汝窑天青主点睛色与月白釉光远山填充 |
| `cinnabar` | `#B83B2A`（朱砂印泥） | 篆刻闲章、丝绦垂线、朱笔眉批点与拆信封签 |
| `ochre` / `rule` | `#9E7B4F` / `#DFD9CE` | 秋香古铜香炉月色与竹浆极细乌丝栏边线 |

---

## 2. 组件目录（Component Catalog）

### C01 · 疏朗宣白主画布容器

```html
<section style="max-width:677px;margin:0 auto;padding:12px 14px 24px 14px;background-color:#FFFFFF;font-family:-apple-system,BlinkMacSystemFont,PingFang SC,Hiragino Sans GB,Microsoft YaHei,sans-serif;color:#363C3A;line-height:2.04;letter-spacing:0.6px;box-sizing:border-box;overflow-x:hidden;">
  <p style="margin:0;"><span leaf="">疏可走马，字距微宽，让长文阅读如午后展卷般从容。</span></p>
</section>
```

### C02 · 13s 窗棂斜阳竹影慢移卷首 + 朱文篆刻闲章

```html
<section style="margin:4px 0 26px 0;background-color:#FAF8F4;border:1px solid #DFD9CE;padding:3px;">
  <section style="border:1px solid #C8C0B3;padding:0;position:relative;">
    <span data-ignore-width="" style="display:block;line-height:1;">
      <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 580 148" style="width:100%;height:auto;display:block;overflow:hidden;background-color:#FAF8F4;" width="100%">
        <!-- Imperceptibly Slow 13s Afternoon Window-Lattice Sunlight & Bamboo Shadow Casting Across Paper! -->
        <g opacity="0.11">
          <animateTransform attributeName="transform" type="translate" values="-18,0; 22,0; -18,0" dur="13s" repeatCount="indefinite" />
          <polygon points="330,0 385,0 315,148 260,148" fill="#5B7A72" />
          <polygon points="415,0 455,0 385,148 345,148" fill="#5B7A72" />
          <polygon points="480,0 535,0 465,148 410,148" fill="#9E7B4F" />
          <!-- Soft Bamboo Branch Silhouette in Sunlight -->
          <path d="M450,8 Q420,56 392,118" fill="none" stroke="#1F2423" stroke-width="3" />
          <ellipse cx="418" cy="48" rx="22" ry="4.5" transform="rotate(-26 418 48)" fill="#1F2423" />
          <ellipse cx="442" cy="68" rx="20" ry="4" transform="rotate(18 442 68)" fill="#1F2423" />
          <ellipse cx="396" cy="86" rx="24" ry="4.5" transform="rotate(-20 396 86)" fill="#1F2423" />
        </g>

        <!-- Song-Dynasty Hairline Corner Brackets -->
        <path d="M12,24 L12,12 L24,12 M556,12 L568,12 L568,24 M12,124 L12,136 L24,136 M556,136 L568,136 L568,124" fill="none" stroke="#5B7A72" stroke-width="1.2" />

        <!-- Left Kicker & Main Poetic Title (Generous 380px safe width) -->
        <text x="28" y="34" font-size="10.5" fill="#5B7A72" font-family="Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif" letter-spacing="2.5">宋韵画笺 · 岁时创作手记</text>
        <text x="28" y="72" font-size="22" font-weight="900" fill="#1F2423" font-family="Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif" letter-spacing="1">留一点慢手艺与弦外音</text>
        <text x="28" y="102" font-size="12.5" fill="#767F7C" font-family="Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif">在算法催所有人日更十条的年代，重新谈谈耐看与耐读</text>
        <line x1="28" y1="118" x2="246" y2="118" stroke="#C8C0B3" stroke-width="1" />
        <text x="28" y="133" font-size="10" fill="#9E7B4F" font-family="Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif" letter-spacing="1.5">甲辰冬月 · 展卷慢读</text>

        <!-- Right Carved Cinnabar Intaglio Seal (`阿胖手记` 2x2) -->
        <g>
          <rect x="506" y="44" width="44" height="44" rx="2.5" fill="#B83B2A" />
          <rect x="510" y="48" width="36" height="36" fill="none" stroke="#FAF8F4" stroke-width="1" />
          <text x="520" y="63" text-anchor="middle" font-size="11" font-weight="900" fill="#FAF8F4" font-family="Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif">阿</text>
          <text x="536" y="63" text-anchor="middle" font-size="11" font-weight="900" fill="#FAF8F4" font-family="Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif">胖</text>
          <text x="520" y="79" text-anchor="middle" font-size="11" font-weight="900" fill="#FAF8F4" font-family="Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif">手</text>
          <text x="536" y="79" text-anchor="middle" font-size="11" font-weight="900" fill="#FAF8F4" font-family="Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif">记</text>
        </g>
      </svg>
    </span>
  </section>
</section>
```

### C03 · 宋刻本双鱼尾丝绦微摆章节签（`卷一 .. 卷四`）

```html
<section style="margin:36px 0 20px 0;display:flex;align-items:center;gap:12px;">
  <span data-ignore-width="" style="display:inline-block;line-height:1;flex-shrink:0;">
    <svg xmlns="http://www.w3.org/2000/svg" width="26" height="44" viewBox="0 0 26 44" style="display:block;overflow:hidden;">
      <!-- Song Woodblock Upper Fishtail Notch (`鱼尾`) -->
      <polygon points="4,2 22,2 22,14 13,9.5 4,14" fill="#5B7A72" />
      <line x1="4" y1="17" x2="22" y2="17" stroke="#5B7A72" stroke-width="1" />
      <!-- Gently Swaying Cinnabar Silk Cord Below -->
      <g>
        <animateTransform attributeName="transform" type="rotate" values="-4 13 17; 4 13 17; -4 13 17" dur="8.5s" repeatCount="indefinite" />
        <line x1="13" y1="17" x2="13" y2="36" stroke="#B83B2A" stroke-width="1.2" />
        <circle cx="13" cy="38" r="2.2" fill="#B83B2A" />
      </g>
    </svg>
  </span>
  <section style="flex:1;border-bottom:1px solid #DFD9CE;padding-bottom:7px;">
    <span style="display:block;font-family:Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif;font-size:11px;color:#5B7A72;letter-spacing:2px;margin-bottom:3px;"><span leaf="">卷一 · 疏与密</span></span>
    <span style="font-family:Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif;font-size:19px;font-weight:900;color:#1F2423;letter-spacing:0.6px;line-height:1.4;"><span leaf="">排版如造园：把呼吸的余地还给眼睛</span></span>
  </section>
</section>
```

### C04 · 十二枚不重复「东方器物与自然光影」行内雅玩组（图文物理隔离零撞字）

```html
<section style="margin:0 0 18px 0;">
  <p style="margin:0 0 14px 0;font-size:15.2px;line-height:2.04;color:#363C3A;text-align:justify;">
    <span leaf="">第一组纸墨月竹意象：</span>
    <span style="background-color:#FAF8F4;border-bottom:1.2px solid #C8C0B3;padding:1px 5px 1px 4px;margin:0 2px;border-radius:2px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-4.5px;margin-right:4px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 20 20" style="display:block;overflow:hidden;">
  <circle cx="10" cy="10" r="8" fill="#5B7A72" opacity="0">
    <animate attributeName="r" values="2;8.5;8.5" keyTimes="0;0.55;1" dur="7.2s" repeatCount="indefinite" />
    <animate attributeName="opacity" values="0.45;0;0" keyTimes="0;0.55;1" dur="7.2s" repeatCount="indefinite" />
  </circle>
  <circle cx="10" cy="10" r="5" fill="#8FA8A1" opacity="0.28">
    <animate attributeName="r" values="2.2;6;2.2" dur="7.2s" repeatCount="indefinite" />
  </circle>
  <circle cx="10" cy="10" r="2.6" fill="#1F2423" />
</svg></span><strong style="font-family:Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif;color:#1F2423;font-weight:700;letter-spacing:0.5px;"><span leaf="">入木三分</span></strong></span>
    <span leaf="">、</span>
    <span style="background-color:#FAF8F4;border-bottom:1.2px solid #C8C0B3;padding:1px 5px 1px 4px;margin:0 2px;border-radius:2px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-4.5px;margin-right:4px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 20 20" style="display:block;overflow:hidden;">
  <rect x="2.5" y="2.5" width="15" height="15" rx="1.8" fill="#B83B2A">
    <animate attributeName="opacity" values="0.55;1;1;0.55" keyTimes="0;0.25;0.82;1" dur="8s" repeatCount="indefinite" />
  </rect>
  <rect x="4.8" y="4.8" width="10.4" height="10.4" fill="none" stroke="#FAF8F4" stroke-width="1" />
  <line x1="10" y1="4.8" x2="10" y2="15.2" stroke="#FAF8F4" stroke-width="1" />
  <line x1="4.8" y1="10" x2="15.2" y2="10" stroke="#FAF8F4" stroke-width="1" />
</svg></span><strong style="font-family:Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif;color:#1F2423;font-weight:700;letter-spacing:0.5px;"><span leaf="">见字如面</span></strong></span>
    <span leaf="">、</span>
    <span style="background-color:#FAF8F4;border-bottom:1.2px solid #C8C0B3;padding:1px 5px 1px 4px;margin:0 2px;border-radius:2px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-4.5px;margin-right:4px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 20 20" style="display:block;overflow:hidden;">
  <circle cx="10" cy="10" r="7" fill="#9E7B4F" opacity="0.85" />
  <circle cx="14" cy="9" r="6.8" fill="#FAF8F4">
    <animate attributeName="cx" values="5;16;5" dur="10.4s" repeatCount="indefinite" />
  </circle>
</svg></span><strong style="font-family:Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif;color:#1F2423;font-weight:700;letter-spacing:0.5px;"><span leaf="">时序流转</span></strong></span>
    <span leaf="">、</span>
    <span style="background-color:#FAF8F4;border-bottom:1.2px solid #C8C0B3;padding:1px 5px 1px 4px;margin:0 2px;border-radius:2px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-4.5px;margin-right:4px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="22" height="20" viewBox="0 0 22 20" style="display:block;overflow:hidden;">
  <line x1="4" y1="18" x2="9" y2="3" stroke="#5B7A72" stroke-width="1.2" stroke-linecap="round" />
  <g>
    <animateTransform attributeName="transform" type="rotate" values="-4 8 8; 5 8 8; -4 8 8" dur="8.6s" repeatCount="indefinite" />
    <path d="M8,7 Q15,4 19,8 Q14,9.5 8,7 Z" fill="#1F2423" />
    <path d="M7,12 Q14,10.5 18,14.5 Q12.5,15 7,12 Z" fill="#5B7A72" />
  </g>
</svg></span><strong style="font-family:Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif;color:#1F2423;font-weight:700;letter-spacing:0.5px;"><span leaf="">清风徐来</span></strong></span>
    <span leaf="">。</span>
  </p>
  <p style="margin:0 0 14px 0;font-size:15.2px;line-height:2.04;color:#363C3A;text-align:justify;">
    <span leaf="">第二组香扇丝涟意象：</span>
    <span style="background-color:#FAF8F4;border-bottom:1.2px solid #C8C0B3;padding:1px 5px 1px 4px;margin:0 2px;border-radius:2px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-4.5px;margin-right:4px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 20 20" style="display:block;overflow:hidden;">
  <path d="M5,15.5 L15,15.5 L13.5,18.5 L6.5,18.5 Z" fill="#9E7B4F" />
  <path d="M10,14.5 C6,11.5 14,8.5 9.5,4.5 C8,3 11,2 10.5,1" fill="none" stroke="#5B7A72" stroke-width="1.3" stroke-linecap="round" stroke-dasharray="22" stroke-dashoffset="22">
    <animate attributeName="stroke-dashoffset" values="22;0;-22" dur="7.8s" repeatCount="indefinite" />
  </path>
</svg></span><strong style="font-family:Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif;color:#1F2423;font-weight:700;letter-spacing:0.5px;"><span leaf="">静水深流</span></strong></span>
    <span leaf="">、</span>
    <span style="background-color:#FAF8F4;border-bottom:1.2px solid #C8C0B3;padding:1px 5px 1px 4px;margin:0 2px;border-radius:2px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-4.5px;margin-right:4px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="24" height="20" viewBox="0 0 24 20" style="display:block;overflow:hidden;">
  <path d="M4,16 A11,11 0 0,1 20,16 L12,17 Z" fill="#DCE6E3" stroke="#5B7A72" stroke-width="1" />
  <line x1="12" y1="17" x2="5" y2="14" stroke="#1F2423" stroke-width="1.1" />
  <line x1="12" y1="17" x2="12" y2="6" stroke="#1F2423" stroke-width="1.1" />
  <g>
    <animateTransform attributeName="transform" type="rotate" values="-38 12 17; 0 12 17; -38 12 17" dur="8.8s" repeatCount="indefinite" />
    <line x1="12" y1="17" x2="19" y2="14" stroke="#B83B2A" stroke-width="1.2" />
  </g>
  <circle cx="12" cy="17" r="1.6" fill="#9E7B4F" />
</svg></span><strong style="font-family:Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif;color:#1F2423;font-weight:700;letter-spacing:0.5px;"><span leaf="">留白三分</span></strong></span>
    <span leaf="">、</span>
    <span style="background-color:#FAF8F4;border-bottom:1.2px solid #C8C0B3;padding:1px 5px 1px 4px;margin:0 2px;border-radius:2px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-4.5px;margin-right:4px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="18" height="20" viewBox="0 0 18 20" style="display:block;overflow:hidden;">
  <circle cx="9" cy="3.5" r="2" fill="#B83B2A" />
  <g>
    <animateTransform attributeName="transform" type="rotate" values="-7 9 3.5; 7 9 3.5; -7 9 3.5" dur="7.6s" repeatCount="indefinite" />
    <line x1="9" y1="5.5" x2="9" y2="11" stroke="#B83B2A" stroke-width="1.3" />
    <circle cx="9" cy="11" r="1.5" fill="#9E7B4F" />
    <line x1="8" y1="12" x2="7.2" y2="18.5" stroke="#B83B2A" stroke-width="1" />
    <line x1="10" y1="12" x2="10.8" y2="18.5" stroke="#B83B2A" stroke-width="1" />
  </g>
</svg></span><strong style="font-family:Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif;color:#1F2423;font-weight:700;letter-spacing:0.5px;"><span leaf="">展卷慢读</span></strong></span>
    <span leaf="">、</span>
    <span style="background-color:#FAF8F4;border-bottom:1.2px solid #C8C0B3;padding:1px 5px 1px 4px;margin:0 2px;border-radius:2px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-4.5px;margin-right:4px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="24" height="20" viewBox="0 0 24 20" style="display:block;overflow:hidden;">
  <g transform="translate(12,14.5)"><g>
    <animateTransform attributeName="transform" type="scale" values="0.25,0.5;1.1,1;1.1,1" keyTimes="0;0.65;1" dur="6.8s" repeatCount="indefinite" />
    <animate attributeName="opacity" values="0.85;0;0" keyTimes="0;0.65;1" dur="6.8s" repeatCount="indefinite" />
    <ellipse cx="0" cy="0" rx="9" ry="2.8" fill="none" stroke="#5B7A72" stroke-width="1.1" />
  </g></g>
  <ellipse cx="12" cy="14.5" rx="5" ry="1.6" fill="none" stroke="#8FA8A1" stroke-width="1" />
  <circle cx="12" cy="6" r="2" fill="#B83B2A">
    <animate attributeName="cy" values="3;14;14" keyTimes="0;0.32;1" dur="6.8s" repeatCount="indefinite" />
    <animate attributeName="opacity" values="1;1;0" keyTimes="0;0.32;0.5" dur="6.8s" repeatCount="indefinite" />
  </circle>
</svg></span><strong style="font-family:Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif;color:#1F2423;font-weight:700;letter-spacing:0.5px;"><span leaf="">一叶知秋</span></strong></span>
    <span leaf="">。</span>
  </p>
  <p style="margin:0;font-size:15.2px;line-height:2.04;color:#363C3A;text-align:justify;">
    <span leaf="">第三组晷琴山笺意象：</span>
    <span style="background-color:#FAF8F4;border-bottom:1.2px solid #C8C0B3;padding:1px 5px 1px 4px;margin:0 2px;border-radius:2px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-4.5px;margin-right:4px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 20 20" style="display:block;overflow:hidden;">
  <circle cx="10" cy="10" r="7.8" fill="#F3EFE6" stroke="#C8C0B3" stroke-width="1.1" />
  <path d="M10,2.5v2 M17.5,10h-2 M10,17.5v-2 M2.5,10h2" stroke="#767F7C" stroke-width="1" />
  <g>
    <animateTransform attributeName="transform" type="rotate" from="0 10 10" to="360 10 10" dur="11s" repeatCount="indefinite" />
    <line x1="10" y1="10" x2="10" y2="4" stroke="#5B7A72" stroke-width="1.5" stroke-linecap="round" />
  </g>
  <circle cx="10" cy="10" r="1.6" fill="#9E7B4F" />
</svg></span><strong style="font-family:Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif;color:#1F2423;font-weight:700;letter-spacing:0.5px;"><span leaf="">寸阴尺璧</span></strong></span>
    <span leaf="">、</span>
    <span style="background-color:#FAF8F4;border-bottom:1.2px solid #C8C0B3;padding:1px 5px 1px 4px;margin:0 2px;border-radius:2px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-4.5px;margin-right:4px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="24" height="20" viewBox="0 0 24 20" style="display:block;overflow:hidden;">
  <path d="M2,7.5 Q12,7.5 22,7.5" fill="none" stroke="#5B7A72" stroke-width="1.5" stroke-linecap="round">
    <animate attributeName="d" values="M2,7.5 Q12,3 22,7.5; M2,7.5 Q12,12 22,7.5; M2,7.5 Q12,6.5 22,7.5; M2,7.5 Q12,7.5 22,7.5" keyTimes="0;0.18;0.36;1" dur="5.6s" repeatCount="indefinite" />
  </path>
  <line x1="2" y1="13.5" x2="22" y2="13.5" stroke="#1F2423" stroke-width="1.2" stroke-linecap="round" />
  <circle cx="18" cy="13.5" r="1.4" fill="#9E7B4F" />
</svg></span><strong style="font-family:Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif;color:#1F2423;font-weight:700;letter-spacing:0.5px;"><span leaf="">弦外之音</span></strong></span>
    <span leaf="">、</span>
    <span style="background-color:#FAF8F4;border-bottom:1.2px solid #C8C0B3;padding:1px 5px 1px 4px;margin:0 2px;border-radius:2px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-4.5px;margin-right:4px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="26" height="20" viewBox="0 0 26 20" style="display:block;overflow:hidden;">
  <polygon points="2,17 9,6 16,17" fill="#8FA8A1" opacity="0.65" />
  <polygon points="9,17 17,4.5 24,17" fill="#5B7A72" />
  <g>
    <animateTransform attributeName="transform" type="translate" values="-6,0; 6,0; -6,0" dur="10.8s" repeatCount="indefinite" />
    <line x1="4" y1="12.5" x2="18" y2="12.5" stroke="#FAF8F4" stroke-width="2.2" stroke-linecap="round" />
  </g>
</svg></span><strong style="font-family:Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif;color:#1F2423;font-weight:700;letter-spacing:0.5px;"><span leaf="">云深不知处</span></strong></span>
    <span leaf="">、</span>
    <span style="background-color:#FAF8F4;border-bottom:1.2px solid #C8C0B3;padding:1px 5px 1px 4px;margin:0 2px;border-radius:2px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-4.5px;margin-right:4px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 20 20" style="display:block;overflow:hidden;">
  <polygon points="3,2.5 13,2.5 17,6.5 17,17.5 3,17.5" fill="#FFFFFF" stroke="#5B7A72" stroke-width="1.2" stroke-linejoin="round" />
  <polygon points="13,2.5 13,6.5 17,6.5" fill="#DCE6E3" stroke="#5B7A72" stroke-width="1">
    <animate attributeName="points" values="13,2.5 13,6.5 17,6.5; 11.5,2.5 11.5,8 17,8; 13,2.5 13,6.5 17,6.5" dur="7.4s" repeatCount="indefinite" />
  </polygon>
  <line x1="6" y1="10" x2="13" y2="10" stroke="#C8C0B3" stroke-width="1.1" />
  <line x1="6" y1="13.5" x2="11" y2="13.5" stroke="#C8C0B3" stroke-width="1.1" />
</svg></span><strong style="font-family:Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif;color:#1F2423;font-weight:700;letter-spacing:0.5px;"><span leaf="">纸短情长</span></strong></span>
    <span leaf="">。</span>
  </p>
</section>
```

### C05 · 海棠圆窗远岫扁舟三联画屏（`三分字 · 七分气`）

```html
<section style="margin:22px 0 26px 0;background-color:#FAF8F4;border:1px solid #DFD9CE;padding:12px;">
  <section style="display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid #DFD9CE;padding-bottom:6px;margin-bottom:10px;">
    <span style="font-family:Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif;font-size:11px;font-weight:700;color:#5B7A72;letter-spacing:1.5px;"><span leaf="">画笺图考 · 满塞之噪与留白之境</span></span>
    <span style="font-family:Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif;font-size:10.5px;color:#767F7C;flex-shrink:0;"><span leaf="">三分字 · 七分气</span></span>
  </section>
  <span data-ignore-width="" style="display:block;line-height:1;">
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 176" style="width:100%;height:auto;display:block;overflow:hidden;" width="100%">
      <!-- Left Panel: Overcrowded Industrial Noise (x=10..176, w=166) -->
      <rect x="10" y="10" width="166" height="156" fill="#F3EFE6" stroke="#C8C0B3" stroke-width="1" />
      <text x="93" y="34" text-anchor="middle" font-size="11.5" font-weight="800" fill="#767F7C" font-family="Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif">流水线堆砌版式</text>
      <path d="M26,52h134 M26,64h134 M26,76h134 M26,88h134 M26,100h134 M26,112h134 M26,124h134" stroke="#A3ACA8" stroke-width="4" />
      <text x="93" y="149" text-anchor="middle" font-size="10.5" fill="#767F7C" font-family="Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif">满屏色块 · 过目即忘</text>

      <!-- Center Panel: Ru-Kiln Celadon Circular Moon-Gate Window (x=192..368, w=176) -->
      <rect x="192" y="10" width="176" height="156" fill="#FFFFFF" stroke="#5B7A72" stroke-width="1.2" />
      <circle cx="280" cy="84" r="56" fill="#FAF8F4" stroke="#5B7A72" stroke-width="1.5" />
      <!-- Waxing Moon & Distant Celadon Hills inside Moon-Gate -->
      <circle cx="304" cy="54" r="8" fill="#9E7B4F" opacity="0.55" />
      <path d="M228,104 Q256,74 286,98 Q312,78 332,104 Z" fill="#DCE6E3" />
      <path d="M236,112 Q272,88 326,112 Z" fill="#8FA8A1" opacity="0.65" />
      <!-- Slowly Gliding Skiff (`一叶扁舟`, dur=11.5s) -->
      <g>
        <animateTransform attributeName="transform" type="translate" values="-14,0; 16,0; -14,0" dur="11.5s" repeatCount="indefinite" />
        <path d="M266,120 L292,120 L287,124 L271,124 Z" fill="#1F2423" />
      </g>
      <text x="280" y="156" text-anchor="middle" font-size="10.5" font-weight="700" fill="#5B7A72" font-family="Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif">窗含远岫 · 气韵自生</text>

      <!-- Right Panel: Spacious Editorial Rhythm (x=384..550, w=166) -->
      <rect x="384" y="10" width="166" height="156" fill="#FFFFFF" stroke="#C8C0B3" stroke-width="1" />
      <text x="467" y="34" text-anchor="middle" font-size="11.5" font-weight="800" fill="#1F2423" font-family="Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif">宋刻疏朗书卷</text>
      <line x1="412" y1="62" x2="522" y2="62" stroke="#1F2423" stroke-width="2" />
      <line x1="412" y1="84" x2="496" y2="84" stroke="#5B7A72" stroke-width="1.5" />
      <circle cx="416" cy="112" r="3" fill="#B83B2A">
        <animate attributeName="opacity" values="0.45;1;0.45" dur="6.5s" repeatCount="indefinite" />
      </circle>
      <line x1="426" y1="112" x2="512" y2="112" stroke="#767F7C" stroke-width="1.3" />
      <text x="467" y="149" text-anchor="middle" font-size="10.5" fill="#1F2423" font-family="Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif">疏可走马 · 久读不倦</text>
    </svg>
  </span>
</section>
```

### C06 · 乌丝栏朱笔眉批手札卡

```html
<section style="margin:22px 0 26px 0;background-color:#FAF8F4;border-top:2px solid #5B7A72;border-bottom:1px solid #DFD9CE;border-left:1px solid #DFD9CE;border-right:1px solid #DFD9CE;padding:12px 16px 14px 16px;">
  <section style="display:flex;align-items:center;gap:6px;margin-bottom:8px;padding-bottom:6px;border-bottom:1px dashed #C8C0B3;">
    <span style="display:inline-block;width:6px;height:6px;border-radius:50%;background-color:#B83B2A;"><span leaf=""><br></span></span>
    <span style="font-family:Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif;font-size:11px;font-weight:700;color:#B83B2A;letter-spacing:1.2px;"><span leaf="">朱笔眉批 · 卷中偶得</span></span>
  </section>
  <p style="margin:0 0 8px 0;font-family:Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif;font-size:16px;font-weight:700;line-height:1.95;color:#1F2423;letter-spacing:0.6px;text-align:justify;"><span leaf="">真正高级的版式，从不喧宾夺主去抢文字的风头；它只是替作者拂去桌上的浮尘。</span></p>
  <p style="margin:0;font-size:12.5px;color:#767F7C;line-height:1.7;"><span leaf="">注：字距微宽半毫，行间多留一分气口，长文完读率远胜视觉轰炸。</span></p>
</section>
```

### C07 · 岁月年轮慢呼吸时效对照卷

```html
<section style="margin:22px 0 26px 0;background-color:#FAF8F4;border:1px solid #DFD9CE;padding:12px;">
  <span data-ignore-width="" style="display:block;line-height:1;">
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 158" style="width:100%;height:auto;display:block;overflow:hidden;" width="100%">
      <!-- Left Slow-Breathing Wood-Grain Tree Rings (cx=92, cy=80) -->
      <circle cx="92" cy="80" r="56" fill="none" stroke="#C8C0B3" stroke-width="1" stroke-dasharray="4 3" />
      <circle cx="92" cy="80" r="42" fill="none" stroke="#8FA8A1" stroke-width="1.2">
        <animate attributeName="r" values="39;44;39" dur="9.2s" repeatCount="indefinite" />
      </circle>
      <circle cx="92" cy="80" r="27" fill="none" stroke="#5B7A72" stroke-width="1.4" />
      <circle cx="92" cy="80" r="13" fill="#DCE6E3" stroke="#5B7A72" stroke-width="1.3" />
      <circle cx="92" cy="80" r="3.5" fill="#9E7B4F" />

      <!-- Vertical Woodblock Rule -->
      <line x1="178" y1="18" x2="178" y2="140" stroke="#DFD9CE" stroke-width="1" />

      <!-- Right Spacious Comparison (x=202..544, 342px wide!) -->
      <text x="202" y="34" font-size="11" font-weight="700" fill="#B83B2A" font-family="Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif" letter-spacing="1">时效之辨 · 流量泡沫与长效作品</text>
      <text x="202" y="66" font-size="13.5" font-weight="800" fill="#767F7C" font-family="Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif">热点搬运：半衰期仅 12 小时</text>
      <text x="202" y="88" font-size="11.5" fill="#767F7C" font-family="-apple-system,BlinkMacSystemFont,PingFang SC,Hiragino Sans GB,Microsoft YaHei,sans-serif">靠惊叹号博眼球，滑走即成数字尘埃</text>

      <text x="202" y="120" font-size="13.5" font-weight="900" fill="#1F2423" font-family="Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif">手艺长文：半衰期逾 3 年</text>
      <text x="202" y="142" font-size="11.5" fill="#5B7A72" font-family="-apple-system,BlinkMacSystemFont,PingFang SC,Hiragino Sans GB,Microsoft YaHei,sans-serif">有审美、有分寸、有真话，读者反复收藏回看</text>
    </svg>
  </span>
</section>
```

### C08 · `begin="touchstart; click"` 轻触启笺宣纸信函 + 天青远山浮云 `终卷` 尾署

```html
<section style="margin:24px 0 22px 0;">
  <span data-ignore-width="" style="display:block;line-height:1;">
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 136" style="width:100%;height:auto;display:block;cursor:pointer;overflow:hidden;" width="100%">
      <!-- Inner Unfolded Calligraphy Letter -->
      <rect x="1" y="1" width="558" height="134" rx="2" fill="#FAF8F4" stroke="#5B7A72" stroke-width="1.3" />
      <line x1="22" y1="34" x2="538" y2="34" stroke="#DFD9CE" stroke-width="1" />
      <text x="22" y="25" font-size="10.5" font-weight="700" fill="#5B7A72" font-family="Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif" letter-spacing="1.5">灯下跋文 · 致每一位认真打磨作品的朋友</text>
      <text x="22" y="68" font-size="15" font-weight="900" fill="#1F2423" font-family="Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif">「工具替我们省下赶路的脚力，不是为了让我们跑得更慌张，</text>
      <text x="22" y="102" font-size="15" font-weight="900" fill="#5B7A72" font-family="Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif">而是终于有闲心，把真正热爱的事做得更体面。」</text>

      <!-- Outer Folded Xuan-Paper Envelope Cover (`begin="touchstart; click"` opens letter!) -->
      <g>
        <animate attributeName="opacity" from="1" to="0" dur="0.45s" begin="touchstart; click" fill="freeze" />
        <animateTransform attributeName="transform" type="translate" from="0,0" to="0,150" dur="0.01s" begin="touchstart+0.45s; click+0.45s" fill="freeze" />
        <rect x="1" y="1" width="558" height="134" rx="2" fill="#F3EFE6" stroke="#C8C0B3" stroke-width="1.2" />
        <line x1="1" y1="1" x2="280" y2="68" stroke="#C8C0B3" stroke-width="1.1" />
        <line x1="559" y1="1" x2="280" y2="68" stroke="#C8C0B3" stroke-width="1.1" />
        <!-- Cinnabar Paper-Strip Seal (`封笺`) -->
        <rect x="252" y="34" width="56" height="54" rx="2" fill="#B83B2A" />
        <rect x="256" y="38" width="48" height="46" fill="none" stroke="#FAF8F4" stroke-width="0.9" />
        <text x="280" y="66" text-anchor="middle" font-size="13" font-weight="900" fill="#FAF8F4" font-family="Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif">启笺</text>
        <text x="280" y="114" text-anchor="middle" font-size="12" fill="#1F2423" font-family="Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif" letter-spacing="1">轻触朱砂封签 · 展读卷末手记跋文</text>
        <rect x="0" y="0" width="560" height="136" fill="#FFFFFF" opacity="0" />
      </g>
    </svg>
  </span>
</section>

<section style="margin:28px 0 10px 0;">
  <span data-ignore-width="" style="display:block;line-height:1;">
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 72" style="width:100%;height:auto;display:block;overflow:hidden;" width="100%">
      <!-- Three-Layer Ru-Kiln Celadon Distant Mountains (`天青远山三叠`) -->
      <path d="M0,68 L0,46 Q85,20 175,44 T360,36 T560,48 L560,68 Z" fill="#DCE6E3" opacity="0.65" />
      <path d="M0,68 L0,54 Q130,30 250,52 T460,40 T560,54 L560,68 Z" fill="#8FA8A1" opacity="0.45" />
      <!-- Slowly Drifting Mist Ribbons (`14s`) -->
      <g opacity="0.78">
        <animateTransform attributeName="transform" type="translate" values="-28,0; 28,0; -28,0" dur="14s" repeatCount="indefinite" />
        <rect x="80" y="47" width="140" height="4" rx="2" fill="#FFFFFF" />
        <rect x="330" y="42" width="120" height="3.5" rx="1.8" fill="#FFFFFF" />
      </g>
      <text x="16" y="24" font-size="11.5" fill="#767F7C" font-family="Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif" letter-spacing="2">山长水阔 · 展卷愉快</text>
      <rect x="506" y="10" width="38" height="18" rx="1.5" fill="#B83B2A" />
      <text x="525" y="22.5" text-anchor="middle" font-size="9.5" font-weight="700" fill="#FAF8F4" font-family="Songti SC,Noto Serif SC,STSong,SimSun,Georgia,serif">终卷</text>
    </svg>
  </span>
</section>
```

---

## 3. 装配蓝图（Assembly Blueprint）

1. **开卷静气**：首屏放置 `C02 13s 窗棂斜阳竹影慢移卷首`，不放喧闹跑马灯，让读者一秒沉静下来。
2. **一词一器、慢速呼吸**：全篇精选 8 ~ 12 处意象四字词或短语，逐一绑定 `C04` 中不重复的慢速器物 SVG（周期保持在 `6s ~ 11s`）。
3. **画屏与眉批相间**：章节间穿插 `C05 圆窗扁舟画屏`、`C06 朱笔眉批手札` 与 `C07 年轮时效卷`，兼顾书卷气与信息清晰度。
4. **启笺收束**：文末以 `C08 轻触朱砂封签拆读信函` 与 `山长水阔 · 展卷愉快` 远山浮云图收尾。

---

## 4. 题材配方（Genre Recipes）

- **读书随笔 / 文史哲专栏 / 人物深度特稿**：重点启用 `C02 竹影卷首` + `C03 宋刻鱼尾章头` + `C06 朱笔眉批手札` + `C04 墨晕/闲章/丝绦/折笺`。
- **心理成长 / 创作者手记 / 年终复盘散文**：重点启用 `C07 岁月年轮卷` + `C04 月相/日晷/琴弦/远山` + `C08 点击拆封灯下跋文`。
- **茶咖器物 / 新中式品牌故事 / 美学设计志**：重点启用 `C05 海棠圆窗画屏` + `C04 篆香/折扇/落花双涟/清风竹影`。

---

## 5. 语义映射（Semantic Mapping）

| 原稿语义元素 | 映射组件编号 | 慢呼吸与零撞字铁律 |
| :--- | :--- | :--- |
| 篇首题名与卷首语 | `C02` 窗棂竹影卷首 + 朱文印 | 光影透明度 ≤0.12，绝不干扰标题阅读 |
| 一级章节标题 | `C03` 宋刻双鱼尾丝绦章头 | 左侧 26×44px 独立鱼尾垂丝，右侧自适应折行 |
| 意象成语与点睛词 | `C04` 12 枚器物行内雅玩 | **固定尺寸纯图形 SVG + 原生 HTML 宋体词** |
| 审美对比或境界阐释 | `C05` 圆窗扁舟三联画屏 | 三栏等距留白，每栏文字 ≤8 字 |
| 核心金句摘录 | `C06` 乌丝栏朱笔眉批卡 | 纯原生 HTML 弹性排版，零越界 |
| 长期主义与时间对比 | `C07` 岁月年轮慢呼吸卷 | 右侧预留 340px 宽裕文字区 |
| 文末寄语与彩蛋 | `C08` 宣纸信函 + 天青远山尾署 | 支持微信内直接轻触拆封 |
