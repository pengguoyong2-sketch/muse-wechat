# 主题 01 · 暖白陶土轻刊（`warm-cotta-craft`）

> **一句话定位**：纯白主底色 `#FFFFFF` 无缝贴合微信客户端原生界面，局部托起暖燕麦 `#F7F5F0` 轻浮卡、低饱和赤陶棕 `#C86443` 书卷衬线分章与行内纸签与折页标记——既不让老读者觉得换底突兀，又处处透着灵动巧思。

---

## 1. 视觉令牌（Design Tokens）

| 令牌角色 | 色值 / 参数 | 设计说明 |
| :--- | :--- | :--- |
| **主画布底色** | `#FFFFFF` | 纯白底，与微信顶栏、底栏及白底截图零边界融合 |
| **暖燕麦卡片底** | `#F7F5F0` | 刊头卡、指令气泡、导读卡、收尾卡主填充色 |
| **次级顶栏色** | `#F0EDE5` | 多步提示词卡顶栏、微型电脑屏幕内衬 |
| **常规细边框** | `#E6E2D8` | 卡片外框与内部分割线 |
| **强调实边框** | `#D4CFC3` | 章节顶部分割线、金句上下线、按钮线框 |
| **主墨黑（Ink）** | `#181715` | 标题、核心加粗、手绘图标描边 |
| **书卷正文色** | `#36332E` | `15.5px` 正文，行高 `1.95`，字距 `0.35px` |
| **次要说明色** | `#706C63` | 副标题、状态栏文字、卡片注脚 |
| **弱化元信息色** | `#9A958B` | 耗时角标、图注、英文引题辅助字 |
| **赤陶主色** | `#C86443` / 深字 `#AE4D2E` | 核心点睛色、左竖条、微动效高光 |
| **赤陶水彩下划线** | `#E7C2B3` | 正文关键词下划线：`border-bottom:2px solid #E7C2B3;font-weight:600;color:#181715;` |
| **鼠尾草绿** | `#4E735A`（浅底 `#F1F6F2`） | 零成本窍门卡、呼吸运行状态灯 |
| **标题衬线栈** | `'Songti SC','STSong','Noto Serif SC','Source Han Serif SC',Georgia,'Times New Roman',serif` | 用于章节标题、斜体序号、金句与变形词 |
| **正文无衬线栈** | `-apple-system,BlinkMacSystemFont,'PingFang SC','Hiragino Sans GB','Microsoft YaHei',sans-serif` | 用于正文叙述与说明 |
| **代码等宽栈** | `'SF Mono',Menlo,Monaco,Consolas,'Courier New',monospace` | 用于英文引题、代码胶囊与提示词模板 |

---

## 2. 组件目录（Component Catalog）

### C01 · 纯白全局画布容器

```html
<section style="max-width:677px;margin:0 auto;padding:16px 15px 24px 15px;background-color:#FFFFFF;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Hiragino Sans GB','Microsoft YaHei',sans-serif;color:#36332E;line-height:1.9;letter-spacing:0.35px;box-sizing:border-box;overflow-x:hidden;">

  <!-- 按第 3 节装配蓝图依次放入各组件 -->

</section>
```

### C02 · 暖燕麦刊头名片卡（全文首块唯一）

```html
<section style="margin:4px 0 28px 0;padding:18px 18px 16px 18px;background-color:#F7F5F0;border:1px solid #E6E2D8;border-radius:16px;">
  <section style="display:flex;align-items:center;justify-content:space-between;padding-bottom:12px;margin-bottom:14px;border-bottom:1px solid #E6E2D8;">
    <section style="display:flex;align-items:center;gap:7px;">
      <span data-ignore-width="" style="display:inline-block;vertical-align:-2px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="13" height="13" viewBox="0 0 16 16" style="display:block;"><polygon points="8,1.8 14.2,8 8,14.2 1.8,8" fill="#FBF3EF" stroke="#C86443" stroke-width="1.5" stroke-linejoin="round"><animate attributeName="opacity" values="0.65;1;0.65" dur="2.8s" repeatCount="indefinite" /></polygon><circle cx="8" cy="8" r="1.6" fill="#C86443" /></svg></span>
      <span style="font-size:11px;color:#AE4D2E;font-family:'SF Mono',Menlo,Monaco,Consolas,'Courier New',monospace;font-weight:600;letter-spacing:0.8px;"><span leaf="">APANG AI NOTES · 实操手记</span></span>
    </section>
    <span style="font-size:11px;color:#9A958B;font-family:'SF Mono',Menlo,Monaco,Consolas,'Courier New',monospace;"><span leaf="">Hands-on Guide</span></span>
  </section>
  <section style="display:flex;align-items:center;gap:14px;">
    <span data-ignore-width="" style="display:inline-block;flex-shrink:0;line-height:1;">
      <svg xmlns="http://www.w3.org/2000/svg" width="50" height="50" viewBox="0 0 58 58" style="display:block;">
        <rect x="2" y="2" width="54" height="54" rx="27" fill="#FFFFFF" stroke="#D4CFC3" stroke-width="1.2" />
        <g>
          <animateTransform attributeName="transform" type="translate" values="0,0;0,-1.2;0,0" dur="2.8s" repeatCount="indefinite" />
          <path d="M17,22 C17,13.5 41,13.5 41,22 L41,25 L17,25 Z" fill="#181715" />
          <rect x="18.5" y="22" width="21" height="17.5" rx="6" fill="#FDFBF7" stroke="#181715" stroke-width="1.4" />
          <rect x="20" y="26" width="7.8" height="5.8" rx="1.5" fill="#FFFFFF" stroke="#C86443" stroke-width="1.5" />
          <rect x="30.2" y="26" width="7.8" height="5.8" rx="1.5" fill="#FFFFFF" stroke="#C86443" stroke-width="1.5" />
          <line x1="27.8" y1="28.8" x2="30.2" y2="28.8" stroke="#C86443" stroke-width="1.5" />
          <g transform="translate(23.9,28.9)"><g><animateTransform attributeName="transform" type="scale" values="1,1;1,1;1,0.14;1,1;1,1" keyTimes="0;0.46;0.5;0.54;1" dur="4s" repeatCount="indefinite" /><ellipse cx="0" cy="0" rx="1.2" ry="1.4" fill="#181715" /></g></g>
          <g transform="translate(34.1,28.9)"><g><animateTransform attributeName="transform" type="scale" values="1,1;1,1;1,0.14;1,1;1,1" keyTimes="0;0.46;0.5;0.54;1" dur="4s" repeatCount="indefinite" /><ellipse cx="0" cy="0" rx="1.2" ry="1.4" fill="#181715" /></g></g>
          <path d="M26.2,34.8 Q29,36.8 31.8,34.8" fill="none" stroke="#181715" stroke-width="1.3" stroke-linecap="round" />
        </g>
      </svg>
    </span>
    <section style="flex:1;min-width:0;">
      <p style="margin:0 0 3px 0;font-size:16.5px;line-height:1.4;color:#181715;font-family:'Songti SC','STSong','Noto Serif SC','Source Han Serif SC',Georgia,'Times New Roman',serif;font-weight:700;"><span leaf="">阿胖 AI 手记 · 深度实测</span></p>
      <p style="margin:0;font-size:12.5px;line-height:1.6;color:#706C63;"><span leaf="">把复杂留给工具，把零门槛实操与真话留给大家</span></p>
    </section>
  </section>
</section>
```

### C03 · 书卷衬线编号章节标题（一级章节，末章复盘序号用 `∞`）

```html
<section style="margin:42px 0 22px 0;padding-top:18px;border-top:1px solid #D4CFC3;">
  <section style="display:flex;align-items:baseline;justify-content:space-between;margin-bottom:6px;">
    <span style="font-size:11px;color:#C86443;font-family:'SF Mono',Menlo,Monaco,Consolas,'Courier New',monospace;font-weight:600;letter-spacing:1.4px;"><span leaf="">STEP ONE · WORKFLOW</span></span>
    <span style="font-size:22px;color:#E7C2B3;font-family:'Songti SC','STSong','Noto Serif SC','Source Han Serif SC',Georgia,'Times New Roman',serif;font-style:italic;font-weight:700;"><span leaf="">01</span></span>
  </section>
  <p style="margin:0;font-size:20px;line-height:1.42;color:#181715;font-family:'Songti SC','STSong','Noto Serif SC','Source Han Serif SC',Georgia,'Times New Roman',serif;font-weight:700;letter-spacing:0.3px;"><span leaf="">第一步：核心技能安装与配置</span></p>
</section>
```

### C04 · 赤陶竖条次级小标题（二级子节）

```html
<section style="margin:26px 0 14px 0;padding-left:12px;border-left:3px solid #C86443;">
  <p style="margin:0;font-size:16.5px;line-height:1.5;color:#181715;font-family:'Songti SC','STSong','Noto Serif SC','Source Han Serif SC',Georgia,'Times New Roman',serif;font-weight:700;"><span leaf="">子节标题示例</span></p>
</section>
```

### C05 · 标准正文段与行内静态标记组

```html
<p style="margin:0 0 19px 0;font-size:15.5px;line-height:1.95;color:#36332E;letter-spacing:0.35px;text-align:justify;">
  <span leaf="">常规叙述段落，包含</span>
  <strong style="color:#181715;font-weight:700;"><span leaf="">墨黑加粗强调</span></strong>
  <span leaf="">、核心数据</span>
  <strong style="color:#AE4D2E;font-weight:700;"><span leaf="">赤陶深色锚点</span></strong>
  <span leaf="">、可选的</span>
  <span style="border-bottom:2px solid #E7C2B3;font-weight:600;color:#181715;"><span leaf="">赤陶水彩下划线短语</span></span>
  <span leaf="">，以及行内标识符</span>
  <span style="background-color:#F7F5F0;border:1px solid #D4CFC3;color:#AE4D2E;padding:1px 8px;margin:0 2px;border-radius:6px;font-family:'SF Mono',Menlo,Monaco,Consolas,'Courier New',monospace;font-size:13.5px;font-weight:600;"><span leaf="">muse-wechat-skill</span></span>
  <span leaf="">与填空槽位</span>
  <span style="display:inline-block;padding:0 8px;margin:0 2px;background-color:#F7F5F0;border:1px solid #D4CFC3;border-bottom:2px solid #D4CFC3;color:#181715;font-size:13px;font-weight:600;border-radius:5px;"><span leaf="">主题名</span></span>
  <span leaf="">。</span>
</p>
```

### C06 · 纸边索引

段内需要标记位置时，使用小型坐标标记。字形全程静止，图形留在词语左侧。每段至多一处。

```html
<p style="font-size:16px;line-height:1.95;margin:0 0 16px"><span data-ignore-width="" style="display:inline-block;vertical-align:-7px;line-height:0"><svg xmlns="http://www.w3.org/2000/svg" width="59" height="26" viewBox="0 0 59 26" style="display:block;letter-spacing:0"><g stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M3 10V5H8M16 21H21V16M3 16V21H8M16 5H21V10" stroke="#C86443" fill="none"/><g><animateTransform attributeName="transform" type="translate" values="-5 4;3 -4;0 0;0 0;0 0;-5 4" dur="2.5s" repeatCount="indefinite" begin="-0.00s"/><circle cx="12" cy="13" r="3" fill="#4E735A"/></g></g><text x="26" y="18.4" fill="#181715" font-family="Songti SC,Noto Serif SC,PingFang SC,serif" font-size="15.5" font-weight="700">定位</text></svg></span></p>
```

### C07 · 纸签

重点提示以左侧小方印和浅色纸签提示，数字与单位放在一起。保留原句，不插入额外标语。

```html
<p style="margin:14px 0;font-size:16px;line-height:1.9"><strong style="padding:3px 7px;background-color:#F7F5F0;border-left:4px solid #C86443;color:#713E2D"><span leaf="">记下第一次尝试的结果</span></strong></p>
```

### C08 · 暖燕麦读者收益承诺卡 + 横向脉冲路线图卡

```html
<section style="margin:22px 0 26px 0;padding:18px 20px;background-color:#F7F5F0;border:1px solid #E6E2D8;border-left:3.5px solid #C86443;border-radius:0 12px 12px 0;">
  <p style="margin:0;font-size:15.5px;line-height:1.95;color:#181715;font-family:'Songti SC','STSong','Noto Serif SC','Source Han Serif SC',Georgia,'Times New Roman',serif;font-weight:700;">
    <span leaf="">接下来手把手带大家两分钟上手，看完这篇马上就能在本地跑出同款效果！</span>
  </p>
</section>

<section style="margin:24px 0 34px 0;padding:16px 16px 14px 16px;background-color:#F7F5F0;border:1px solid #E6E2D8;border-radius:14px;">
  <section style="display:flex;align-items:center;justify-content:space-between;margin-bottom:10px;">
    <section style="display:flex;align-items:center;gap:7px;">
      <span data-ignore-width="" style="display:inline-block;vertical-align:-2px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="13" height="13" viewBox="0 0 16 16" style="display:block;"><polygon points="8,1.8 14.2,8 8,14.2 1.8,8" fill="#FBF3EF" stroke="#C86443" stroke-width="1.5" stroke-linejoin="round"><animate attributeName="opacity" values="0.65;1;0.65" dur="2.8s" repeatCount="indefinite" /></polygon><circle cx="8" cy="8" r="1.6" fill="#C86443" /></svg></span>
      <span style="font-size:13px;color:#181715;font-family:'Songti SC','STSong','Noto Serif SC','Source Han Serif SC',Georgia,'Times New Roman',serif;font-weight:700;"><span leaf="">全文实操脉络 · 四步闭环</span></span>
    </section>
    <span style="font-size:10.5px;color:#9A958B;font-family:'SF Mono',Menlo,Monaco,Consolas,'Courier New',monospace;"><span leaf="">ROADMAP</span></span>
  </section>
  <span data-ignore-width="" style="display:block;line-height:1;">
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 84" style="width:100%;height:auto;display:block;" width="100%">
      <path d="M68,44 L208,44 L348,44 L488,44" fill="none" stroke="#D4CFC3" stroke-width="1.6" stroke-dasharray="4 4" />
      <circle cx="68" cy="44" r="21" fill="none" stroke="#C86443" stroke-width="1.3" opacity="0.45">
        <animate attributeName="r" values="18;25;18" dur="2.2s" repeatCount="indefinite" />
        <animate attributeName="opacity" values="0.55;0;0.55" dur="2.2s" repeatCount="indefinite" />
      </circle>
      <circle cx="68" cy="44" r="17" fill="#C86443" stroke="#181715" stroke-width="1.4" />
      <text x="68" y="49" text-anchor="middle" font-size="13" font-weight="700" fill="#FFFFFF" font-family="Georgia,serif">I</text>
      <text x="68" y="76" text-anchor="middle" font-size="11" font-weight="700" fill="#AE4D2E" font-family="PingFang SC,sans-serif">安装技能</text>
      <circle cx="208" cy="44" r="17" fill="#181715" />
      <text x="208" y="49" text-anchor="middle" font-size="13" font-weight="700" fill="#FFFFFF" font-family="Georgia,serif">II</text>
      <text x="208" y="76" text-anchor="middle" font-size="11" font-weight="600" fill="#181715" font-family="PingFang SC,sans-serif">极简出片</text>
      <circle cx="348" cy="44" r="17" fill="#FFFFFF" stroke="#181715" stroke-width="1.3" />
      <text x="348" y="49" text-anchor="middle" font-size="12.5" font-weight="700" fill="#181715" font-family="Georgia,serif">III</text>
      <text x="348" y="76" text-anchor="middle" font-size="11" fill="#36332E" font-family="PingFang SC,sans-serif">防返工术</text>
      <circle cx="488" cy="44" r="17" fill="#F1F6F2" stroke="#4E735A" stroke-width="1.4" />
      <text x="488" y="49" text-anchor="middle" font-size="12.5" font-weight="700" fill="#4E735A" font-family="Georgia,serif">IV</text>
      <text x="488" y="76" text-anchor="middle" font-size="11" font-weight="700" fill="#4E735A" font-family="PingFang SC,sans-serif">一鱼多吃</text>
    </svg>
  </span>
</section>
```

### C09 · 口语指令复制气泡卡与结构化提示词卡

```html
<section style="margin:18px 0 22px 0;padding:15px 18px;background-color:#F7F5F0;border:1px solid #D4CFC3;border-radius:16px 16px 4px 16px;">
  <section style="display:flex;align-items:center;justify-content:space-between;margin-bottom:8px;">
    <section style="display:flex;align-items:center;gap:7px;">
      <span style="display:inline-block;width:20px;height:20px;line-height:20px;text-align:center;background-color:#181715;color:#FFFFFF;font-size:10.5px;font-weight:700;border-radius:50%;"><span leaf="">胖</span></span>
      <span style="font-size:11.5px;color:#706C63;font-weight:600;"><span leaf="">发给智能体的原话 · 整句复制</span></span>
    </section>
    <span style="font-size:10.5px;color:#AE4D2E;background-color:#FFFFFF;border:1px solid #E6E2D8;padding:1px 8px;border-radius:999px;font-family:'SF Mono',Menlo,Monaco,Consolas,'Courier New',monospace;font-weight:600;"><span leaf="">直接复制</span></span>
  </section>
  <p style="margin:0;font-size:14.5px;line-height:1.82;color:#181715;font-weight:600;"><span leaf="">请使用暖白陶土轻刊主题把这篇草稿编译成可直接粘贴的微信公众号排版。</span></p>
</section>
```

### C10 · 页边图记

图片保留原有纵横比，使用独立的短色条标记图注。只使用作者提供的图片与真实说明。

```html
<section style="margin:20px 0;padding:10px;border:1px solid #E6DFD5">
  <p style="margin:0"><span leaf=""><img src="figure.png" alt="示例配图" style="max-width:100%;height:auto"/></span></p>
  <p style="margin:10px 0 0;border-left:4px solid #C86443;padding-left:10px;font-size:13px;color:#635749"><span leaf="">图一　第一次打印的样张</span></p>
</section>
```

### C11 · 避坑提醒卡、省钱窍门卡与「泼冷水」客观复盘卡

```html
<section style="margin:18px 0 22px 0;padding:18px 20px;background-color:#F1F6F2;border:1px solid #C4D8CA;border-top:3px solid #4E735A;border-radius:12px;">
  <p style="margin:0 0 8px 0;font-size:12.5px;color:#4E735A;font-family:'SF Mono',Menlo,Monaco,Consolas,'Courier New',monospace;font-weight:700;"><span leaf="">◇ 省钱小窍门 · 零成本实测技巧</span></p>
  <p style="margin:0;font-size:14.5px;line-height:1.9;color:#36332E;"><span leaf="">日常 2D 排版与常规科普优先切换免费模型敞开测试，复杂场景再按需启用高阶模型兜底。</span></p>
</section>

<section style="margin:18px 0 26px 0;padding:18px 20px;background-color:#F7F5F0;border:1px solid #E6E2D8;border-left:3.5px solid #181715;border-radius:0 12px 12px 0;">
  <p style="margin:0 0 10px 0;font-size:14px;color:#181715;font-family:'Songti SC','STSong','Noto Serif SC','Source Han Serif SC',Georgia,'Times New Roman',serif;font-weight:700;"><span leaf="">客观复盘（先泼盆冷水）：</span></p>
  <p style="margin:0 0 8px 0;font-size:14.5px;line-height:1.88;color:#36332E;"><strong style="color:#181715;"><span leaf="">一、适用边界清晰：</span></strong><span leaf="">好用的地方讲透，局限的地方更要提前摊开说明白。</span></p>
  <p style="margin:0;font-size:14.5px;line-height:1.88;color:#36332E;"><strong style="color:#181715;"><span leaf="">二、把精力留给好选题：</span></strong><span leaf="">工具负责省去机械体力活，真正留住读者的永远是真话与独立思考。</span></p>
</section>
```

### C12 · 书卷金句卡 + 空心菱形分割线 + 暖燕麦三连互动收尾卡

```html
<section style="margin:22px 0 28px 0;padding:20px 20px;background-color:#F7F5F0;border-top:1.5px solid #D4CFC3;border-bottom:1.5px solid #D4CFC3;text-align:center;">
  <p style="margin:0;font-size:16.5px;line-height:1.85;color:#181715;font-family:'Songti SC','STSong','Noto Serif SC','Source Han Serif SC',Georgia,'Times New Roman',serif;font-weight:700;">
    <span leaf="">「不管工具怎么迭代，最后能留住读者的，永远是属于我们自己的思考和真话。」</span>
  </p>
</section>

<section style="margin:30px 0 24px 0;display:flex;align-items:center;justify-content:center;gap:12px;">
  <section style="width:64px;height:1px;background-color:#D4CFC3;"><span leaf=""><br></span></section>
  <span style="font-size:10px;color:#9A958B;"><span leaf="">·</span></span>
  <span data-ignore-width="" style="display:inline-block;vertical-align:-2px;line-height:1;"><svg xmlns="http://www.w3.org/2000/svg" width="15" height="15" viewBox="0 0 16 16" style="display:block;"><polygon points="8,1.8 14.2,8 8,14.2 1.8,8" fill="#FBF3EF" stroke="#C86443" stroke-width="1.5" stroke-linejoin="round"><animate attributeName="opacity" values="0.65;1;0.65" dur="2.8s" repeatCount="indefinite" /></polygon><circle cx="8" cy="8" r="1.6" fill="#C86443" /></svg></span>
  <span style="font-size:10px;color:#9A958B;"><span leaf="">·</span></span>
  <section style="width:64px;height:1px;background-color:#D4CFC3;"><span leaf=""><br></span></section>
</section>

<section style="margin:12px 0 24px 0;padding:24px 20px;background-color:#F7F5F0;border:1px solid #E6E2D8;border-radius:16px;text-align:center;">
  <p style="margin:0 0 8px 0;font-size:15px;line-height:1.85;color:#181715;font-family:'Songti SC','STSong','Noto Serif SC','Source Han Serif SC',Georgia,'Times New Roman',serif;font-weight:700;"><span leaf="">如果觉得这篇实操对你有用，随手点个</span><strong style="color:#AE4D2E;"><span leaf="">赞、在看、转发</span></strong><span leaf="">三连吧～欢迎关注，持续分享更多接地气的 AI 实操干货～</span></p>
  <p style="margin:0;font-size:13px;line-height:1.8;color:#706C63;"><span leaf="">有问题欢迎留言交流；想第一时间收到更新，记得加个</span><strong style="color:#181715;"><span leaf="">星标 ★</span></strong><span leaf="">～</span></p>
</section>
```

---

### C13 · 折页与接力

讲归档时将纸页折进收纳槽。协作场景用沿折线路径移动的圆点表现交接。选用时只替换原词。

```html
<p style="font-size:16px;line-height:1.95;margin:0 0 16px"><span data-ignore-width="" style="display:inline-block;vertical-align:-7px;line-height:0"><svg xmlns="http://www.w3.org/2000/svg" width="59" height="26" viewBox="0 0 59 26" style="display:block;letter-spacing:0"><g stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M3 15V21H21V15M9 18H15" stroke="#181715" fill="none"/><g><animateTransform attributeName="transform" type="translate" values="0 0;0 -2;0 2;0 2;0 0" dur="2.75s" repeatCount="indefinite" begin="-0.00s"/><path d="M5 5L12 9 19 5V10L12 14 5 10Z" stroke="#C86443" fill="#F6E3DA"/><path d="M12 9V14" stroke="#4E735A" fill="none"/></g></g><text x="26" y="18.4" fill="#181715" font-family="Songti SC,Noto Serif SC,PingFang SC,serif" font-size="15.5" font-weight="700">归档</text></svg></span></p>
```

```html
<p style="font-size:16px;line-height:1.95;margin:0 0 16px"><span data-ignore-width="" style="display:inline-block;vertical-align:-7px;line-height:0"><svg xmlns="http://www.w3.org/2000/svg" width="59" height="26" viewBox="0 0 59 26" style="display:block;letter-spacing:0"><g stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M2 18H9V7H21M17 3L21 7 17 11" stroke="#C86443" fill="none"/><g><animateTransform attributeName="transform" type="translate" values="0 0;7 0;7 -11;18 -11;7 -11;7 0;0 0" dur="3.75s" repeatCount="indefinite" begin="-0.00s"/><circle cx="2" cy="18" r="2.3" fill="#4E735A"/></g></g><text x="26" y="18.4" fill="#181715" font-family="Songti SC,Noto Serif SC,PingFang SC,serif" font-size="15.5" font-weight="700">交接</text></svg></span></p>
```

## 3. 装配蓝图

C02 刊头 → 原文导语 → C03 分章 → C05 正文。需要时穿插 C06、C07、C13。图片紧跟引用它的段落。文末沿用作者自己的结语。

## 4. 题材配方

教程优先展示 C09 指令与 C10 配图。经验总结用 C11 提醒卡。随笔可只保留正文和 C12 金句。

## 5. 语义映射

定位步骤用 C06，指标用 C07，归档和传递用 C13。无合适动作时保留原句。原稿未提供的链接、署名和推广语不要添加。
