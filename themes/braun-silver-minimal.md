# 白银极简（Silver Minimal · `braun-silver-minimal`）

> 银灰细线、橙色刻度与宽留白。适合工业设计、硬件观察和简洁的产品说明。

---

## 1. 视觉令牌（Design Tokens）

| 令牌名 | 色值 / 参数 | 用途规范 |
| :--- | :--- | :--- |
| `canvas` | `#FFFFFF` | 占全篇 95% 面积的纯白留白主画布 |
| `whisper_surface` | `#FAFAFA` | 极浅银雾浮层（仅用于胶囊微标与开关底栏） |
| `silver_hairline` | `#E4E4E7` | 全篇唯一允许使用的 `1px` 极细雾银分割线与卡片框 |
| `ink` / `body` | `#18181B` / `#3F3F46` | 纯净深灰黑标题与 `15px / 2.0` 超高呼吸感正文 |
| `muted` | `#71717A` / `#A1A1AA` | 等宽极细编号与辅助说明灰 |
| `point_orange` / `mint` | `#EA580C` / `#10B981` | 全篇克制至 1% 面积的单点信号橙与激活态薄荷绿 |

---

## 2. 组件目录（Component Catalog）

### C01 · 95% 纯白高留白主画布容器

```html
<section style="max-width:677px;margin:0 auto;padding:18px 16px 28px 16px;background-color:#FFFFFF;font-family:-apple-system,BlinkMacSystemFont,PingFang SC,Hiragino Sans GB,Microsoft YaHei,sans-serif;color:#3F3F46;line-height:2.0;letter-spacing:0.45px;box-sizing:border-box;overflow-x:hidden;">
  <p style="margin:0;"><span leaf="">少，但是更好（Less, but better）——把视觉噪音降到零，让内容自己发光。</span></p>
</section>
```

### C02 · 无框银线单橙点呼吸报头（零黑框压迫感）

```html
<section style="margin:4px 0 26px 0;padding:0 0 18px 0;border-bottom:1px solid #E4E4E7;">
  <section style="display:flex;align-items:center;justify-content:space-between;margin-bottom:12px;">
    <section style="display:flex;align-items:center;gap:7px;">
      <span data-ignore-width="" style="display:inline-block;line-height:1;">
        <svg xmlns="http://www.w3.org/2000/svg" width="8" height="8" viewBox="0 0 8 8" style="display:block;overflow:hidden;">
          <circle cx="4" cy="4" r="3.5" fill="#EA580C">
            <animate attributeName="opacity" values="1;0.28;1" dur="2.6s" repeatCount="indefinite" />
          </circle>
        </svg>
      </span>
      <span style="font-family:Menlo,Consolas,monospace;font-size:10.5px;color:#71717A;letter-spacing:1px;"><span leaf="">06 / MINIMAL EDITION</span></span>
    </section>
    <span style="font-family:Menlo,Consolas,monospace;font-size:10px;color:#A1A1AA;flex-shrink:0;"><span leaf="">PURE WHITE</span></span>
  </section>
  <p style="margin:0 0 8px 0;font-size:21px;font-weight:800;color:#18181B;line-height:1.38;letter-spacing:0.2px;"><span leaf="">越强大的工作流，越安静无感</span></p>
  <p style="margin:0;font-size:13px;color:#71717A;line-height:1.7;"><span leaf="">去掉一切粗重黑框与多余装饰，只留纯白呼吸空间与恰到好处的微响应。</span></p>
</section>
```

### C03 · 极简等宽序号银线章节头（`01 / SECTION`）

```html
<section style="margin:34px 0 18px 0;padding-bottom:8px;border-bottom:1px solid #E4E4E7;">
  <span style="display:block;font-family:Menlo,Consolas,monospace;font-size:10px;color:#EA580C;letter-spacing:1.2px;margin-bottom:4px;"><span leaf="">01 / WORKFLOW</span></span>
  <span style="font-size:18.5px;font-weight:800;color:#18181B;line-height:1.4;"><span leaf="">用一句话替代繁琐的手动配置</span></span>
</section>
```

### C04 · 八种不重复「白银微指示器」行内胶囊组（图文物理隔离零撞字）

```html
<section style="margin:0 0 20px 0;">
  <p style="margin:0 0 12px 0;font-size:15px;line-height:2.0;color:#3F3F46;text-align:justify;">
    <span leaf="">第一组极简胶囊：</span>
    <span style="background-color:#FAFAFA;border:1px solid #E4E4E7;padding:1px 7px;border-radius:999px;margin:0 2px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-3px;margin-right:4px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="20" height="14" viewBox="0 0 20 14" style="display:block;overflow:hidden;"><rect x="0.5" y="1.5" width="19" height="11" rx="5.5" fill="#F4F4F5" stroke="#D4D4D8" stroke-width="1" /><circle cx="6" cy="7" r="3.8" fill="#10B981"><animate attributeName="cx" values="6;14;14;6" keyTimes="0;0.3;0.85;1" dur="4.2s" repeatCount="indefinite" /></circle></svg></span><strong style="color:#18181B;font-weight:600;font-size:14px;"><span leaf="">37种画风直出</span></strong></span>
    <span leaf="">、</span>
    <span style="background-color:#FAFAFA;border:1px solid #E4E4E7;padding:1px 7px;border-radius:999px;margin:0 2px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-3px;margin-right:4px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="14" viewBox="0 0 16 14" style="display:block;overflow:hidden;"><path d="M3,11 L3,3" stroke="#EA580C" stroke-width="1.6" stroke-linecap="round"><animate attributeName="d" values="M3,11 L3,3;M3,8.5 L3,5.5;M3,11 L3,3" dur="1.8s" repeatCount="indefinite" /></path><line x1="8" y1="12" x2="8" y2="2" stroke="#18181B" stroke-width="1.6" stroke-linecap="round" /><path d="M13,9.5 L13,4.5" stroke="#10B981" stroke-width="1.6" stroke-linecap="round"><animate attributeName="d" values="M13,9.5 L13,4.5;M13,12 L13,2;M13,9.5 L13,4.5" dur="1.8s" repeatCount="indefinite" /></path></svg></span><strong style="color:#18181B;font-weight:600;font-size:14px;"><span leaf="">音画自动卡点</span></strong></span>
    <span leaf="">、</span>
    <span style="background-color:#FAFAFA;border:1px solid #E4E4E7;padding:1px 7px;border-radius:999px;margin:0 2px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-3px;margin-right:4px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="15" height="14" viewBox="0 0 15 14" style="display:block;overflow:hidden;"><circle cx="7.5" cy="7" r="5.2" fill="none" stroke="#E4E4E7" stroke-width="1.5" /><circle cx="7.5" cy="7" r="5.2" fill="none" stroke="#10B981" stroke-width="1.5" stroke-dasharray="32.6" stroke-dashoffset="32.6"><animate attributeName="stroke-dashoffset" values="32.6;0;0;32.6" keyTimes="0;0.35;0.85;1" dur="4s" repeatCount="indefinite" /></circle></svg></span><strong style="color:#18181B;font-weight:600;font-size:14px;"><span leaf="">零积分跑通</span></strong></span>
    <span leaf="">、</span>
    <span style="background-color:#FAFAFA;border:1px solid #E4E4E7;padding:1px 7px;border-radius:999px;margin:0 2px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-3px;margin-right:4px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="15" height="14" viewBox="0 0 15 14" style="display:block;overflow:hidden;"><circle cx="7.5" cy="7" r="5.5" fill="none" stroke="#D4D4D8" stroke-width="1" /><circle cx="7.5" cy="7" r="2.5" fill="#EA580C"><animate attributeName="r" values="1.8;3.6;1.8" dur="2.4s" repeatCount="indefinite" /></circle></svg></span><strong style="color:#18181B;font-weight:600;font-size:14px;"><span leaf="">精准锁定</span></strong></span>
    <span leaf="">。</span>
  </p>
  <p style="margin:0;font-size:15px;line-height:2.0;color:#3F3F46;text-align:justify;">
    <span leaf="">第二组极简胶囊：</span>
    <span style="background-color:#FAFAFA;border:1px solid #E4E4E7;padding:1px 7px;border-radius:999px;margin:0 2px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-3px;margin-right:4px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="18" height="14" viewBox="0 0 18 14" style="display:block;overflow:hidden;"><circle cx="3.5" cy="7" r="2" fill="#18181B" /><circle cx="9" cy="7" r="2" fill="#EA580C"><animate attributeName="opacity" values="0.2;1;0.2" dur="2s" repeatCount="indefinite" /></circle><circle cx="14.5" cy="7" r="2" fill="#10B981" /></svg></span><strong style="color:#18181B;font-weight:600;font-size:14px;"><span leaf="">三步闭环</span></strong></span>
    <span leaf="">、</span>
    <span style="background-color:#FAFAFA;border:1px solid #E4E4E7;padding:1px 7px;border-radius:999px;margin:0 2px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-3px;margin-right:4px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="15" height="14" viewBox="0 0 15 14" style="display:block;overflow:hidden;"><circle cx="7.5" cy="7" r="5.5" fill="none" stroke="#D4D4D8" stroke-width="1.2" /><g><animateTransform attributeName="transform" type="rotate" from="0 7.5 7" to="360 7.5 7" dur="6s" repeatCount="indefinite" /><line x1="7.5" y1="7" x2="7.5" y2="2.5" stroke="#18181B" stroke-width="1.4" stroke-linecap="round" /></g></svg></span><strong style="color:#18181B;font-weight:600;font-size:14px;"><span leaf="">静默执行</span></strong></span>
    <span leaf="">、</span>
    <span style="background-color:#FAFAFA;border:1px solid #E4E4E7;padding:1px 7px;border-radius:999px;margin:0 2px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-3px;margin-right:4px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="18" height="14" viewBox="0 0 18 14" style="display:block;overflow:hidden;"><line x1="1" y1="7" x2="17" y2="7" stroke="#E4E4E7" stroke-width="1.4" /><circle cx="3" cy="7" r="2.4" fill="#EA580C"><animate attributeName="cx" values="3;15;3" dur="3.2s" repeatCount="indefinite" /></circle></svg></span><strong style="color:#18181B;font-weight:600;font-size:14px;"><span leaf="">流式传输</span></strong></span>
    <span leaf="">、</span>
    <span style="background-color:#FAFAFA;border:1px solid #E4E4E7;padding:1px 7px;border-radius:999px;margin:0 2px;"><span data-ignore-width="" style="display:inline-block;vertical-align:-3px;margin-right:4px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 14 14" style="display:block;overflow:hidden;"><rect x="2" y="2" width="4" height="4" rx="1" fill="#18181B" /><rect x="8" y="2" width="4" height="4" rx="1" fill="#EA580C"><animate attributeName="opacity" values="0.25;1;0.25" dur="2.2s" repeatCount="indefinite" /></rect><rect x="2" y="8" width="4" height="4" rx="1" fill="#D4D4D8" /><rect x="8" y="8" width="4" height="4" rx="1" fill="#10B981" /></svg></span><strong style="color:#18181B;font-weight:600;font-size:14px;"><span leaf="">多模态矩阵</span></strong></span>
    <span leaf="">。</span>
  </p>
</section>
```

### C05 · 纯白极细银线线性脉冲架构卡

```html
<section style="margin:22px 0 24px 0;background-color:#FFFFFF;border:1px solid #E4E4E7;border-radius:12px;padding:16px;">
  <section style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;">
    <span style="font-family:Menlo,Consolas,monospace;font-size:10px;color:#71717A;"><span leaf="">01 / LINEAR PIPELINE</span></span>
    <span style="font-family:Menlo,Consolas,monospace;font-size:10px;color:#10B981;font-weight:700;flex-shrink:0;"><span leaf="">0.00 PTS</span></span>
  </section>
  <span data-ignore-width="" style="display:block;line-height:1;">
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 88" style="width:100%;height:auto;display:block;overflow:hidden;" width="100%">
      <line x1="48" y1="40" x2="472" y2="40" stroke="#E4E4E7" stroke-width="1.5" />
      <circle cx="48" cy="40" r="4" fill="#EA580C">
        <animate attributeName="cx" values="48;190;332;472" keyTimes="0;0.33;0.66;1" dur="4.2s" repeatCount="indefinite" />
      </circle>
      <circle cx="48" cy="40" r="5" fill="#FFFFFF" stroke="#18181B" stroke-width="1.5" />
      <text x="48" y="68" text-anchor="middle" font-size="11.5" fill="#18181B" font-family="PingFang SC,sans-serif">单句输入</text>
      <circle cx="190" cy="40" r="5" fill="#FFFFFF" stroke="#D4D4D8" stroke-width="1.5" />
      <text x="190" y="68" text-anchor="middle" font-size="11.5" fill="#71717A" font-family="PingFang SC,sans-serif">脚本分镜</text>
      <circle cx="332" cy="40" r="5" fill="#FFFFFF" stroke="#D4D4D8" stroke-width="1.5" />
      <text x="332" y="68" text-anchor="middle" font-size="11.5" fill="#71717A" font-family="PingFang SC,sans-serif">排版自检</text>
      <circle cx="472" cy="40" r="5" fill="#10B981" />
      <text x="472" y="68" text-anchor="middle" font-size="11.5" font-weight="700" fill="#10B981" font-family="PingFang SC,sans-serif">高清成片</text>
    </svg>
  </span>
</section>
```

### C06 · 无感银雾细边截图画框

```html
<section style="margin:18px 0 22px 0;background-color:#FFFFFF;border:1px solid #E4E4E7;border-radius:12px;padding:8px;">
  <section style="line-height:0;border-radius:8px;overflow:hidden;">
    <span leaf=""><img src="https://mmbiz.qpic.cn/mmbiz_png/XXRDicaNweLoqvUQVEwNpA6h6ZGqpk5SF3ibWQicNRicw3NiaLbIeas0D9FKTZo7yD1iag6ibkGdOBUibDUNJPyjHrp4gbIdFLI72hibuKYcgNZNSPks/640?wx_fmt=png&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=0" referrerpolicy="no-referrer" alt="极简界面展示" style="max-width:100%;height:auto;display:block;margin:0 auto;" /></span>
  </section>
</section>
```

### C07 · 白银圆角胶囊 `begin="click"` 轻触开关面板

```html
<section style="margin:22px 0 14px 0;border-top:1px solid #F4F4F5;padding-top:14px;">
  <p style="margin:0 0 10px 0;font-family:Menlo,Consolas,monospace;font-size:10.5px;color:#71717A;letter-spacing:0.6px;"><span leaf="">QUICK SWITCHES · 轻触右侧银色胶囊开关</span></p>
  <span data-ignore-width="" style="display:block;line-height:1;margin-bottom:8px;">
    <svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 520 48" style="width:100%;height:auto;display:block;cursor:pointer;overflow:hidden;">
      <rect x="1" y="1" width="518" height="46" rx="10" fill="#FAFAFA" stroke="#E4E4E7" stroke-width="1" />
      <text x="18" y="29" font-size="13.5" font-weight="500" fill="#18181B" font-family="PingFang SC,sans-serif">优先切混元 4 免费模型跑常规 2D 科普</text>
      <rect x="458" y="13" width="44" height="22" rx="11" fill="#E4E4E7" />
      <circle cx="469" cy="24" r="8.5" fill="#FFFFFF" />
      <g opacity="0">
        <animate attributeName="opacity" from="0" to="1" dur="0.2s" begin="touchstart; click" fill="freeze" />
        <rect x="458" y="13" width="44" height="22" rx="11" fill="#10B981" />
        <g>
          <animateTransform attributeName="transform" type="translate" from="-22,0" to="0,0" dur="0.2s" begin="touchstart; click" fill="freeze" />
          <circle cx="491" cy="24" r="8.5" fill="#FFFFFF" />
          <rect x="0" y="0" width="550" height="48" fill="#FFFFFF" fill-opacity="0" />
        </g>
      </g>
    </svg>
  </span>
</section>
```

---

## 3. 装配蓝图（Assembly Blueprint）

1. **大量留白**：全篇严格禁止大面积黑底条或粗黑框，保持 95% 纯白面积与 `line-height: 2.0` 的通透呼吸感。
2. **极细银线**：所有卡片、流程图与开关统一采用 `1px solid #E4E4E7` 圆角 `10~12px` 银雾细线。
3. **1% 单点色彩**：仅在状态呼吸圆点、流程图当前脉冲节点与胶囊激活态点缀信号橙（`#EA580C`）或薄荷绿（`#10B981`）。

---

## 4. 题材配方（Genre Recipes）

- **AI 工具极简实操 / 效率工作流分享**：启用 `C02 单橙点无框报头` + `C05 线性脉冲架构卡` + `C07 白银胶囊开关`。
- **产品发布日志 / 开源项目介绍 / 年度技术总结**：启用 `C03 等宽序号章节头` + `C04 白银胶囊微指示器` + `C06 无感银雾画框`。

---

## 5. 语义映射（Semantic Mapping）

| 原稿语义元素 | 映射组件编号 | 极简与防撞字铁律 |
| :--- | :--- | :--- |
| 文章顶部导语 | `C02` 无框银线单橙点报头 | 严禁加外框，仅留底部 1px 银线 |
| 一级分节标题 | `C03` `01 / SECTION` 银线头 | 等宽小标 + 纯净黑体标题 |
| 关键功能与指标词 | `C04` 8 种白银圆角微指示器胶囊 | **纯图形 SVG + 原生 HTML 文字** |
| 步骤流程拆解 | `C05` 纯白极细线性脉冲图 | 最多 4 个节点，保持大间距 |
| 截图展示 | `C06` `1px #E4E4E7` 无感画框 | 不加任何浏览器顶栏干扰 |
| 文末核心建议开关 | `C07` 白银圆角胶囊 `begin="click"` 面板 | 点击丝滑变绿/变橙 |
