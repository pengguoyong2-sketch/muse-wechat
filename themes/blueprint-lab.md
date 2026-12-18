# 主题 02 · 蓝图实验室

## 1. 视觉令牌

图纸蓝 #0D3772，正文墨 #102F55，标注蓝 #1856BA，活动件橙 #F68549，底纸 #EDF5FF。白底，正文 16px，行高 1.9。示意图以手工坐标绘制，左侧分层组装，右侧扇形刻度转动。

## 2. 组件目录

### B01 · 装配图刊头

替换标题文字。优先调用 engine/blueprint.py 的 plate()，整篇只放一次。标题始终是独立 HTML，图形不承载关键信息。

```html
<section style="background-color:#0D3772;border-bottom:4px solid #F68549"><section style="line-height:0;background-color:#0D3772"><svg xmlns="http://www.w3.org/2000/svg" width="360" height="156" viewBox="0 0 360 156" style="display:block;width:100%;height:auto" stroke-linejoin="round"><rect width="360" height="156" fill="#0D3772"/><path d="M0 0v156M12 0v156M24 0v156M36 0v156M48 0v156M60 0v156M72 0v156M84 0v156M96 0v156M108 0v156M120 0v156M132 0v156M144 0v156M156 0v156M168 0v156M180 0v156M192 0v156M204 0v156M216 0v156M228 0v156M240 0v156M252 0v156M264 0v156M276 0v156M288 0v156M300 0v156M312 0v156M324 0v156M336 0v156M348 0v156M360 0v156M0 0h360M0 12h360M0 24h360M0 36h360M0 48h360M0 60h360M0 72h360M0 84h360M0 96h360M0 108h360M0 120h360M0 132h360M0 144h360M0 156h360" stroke="#1C4983" fill="none" stroke-width="0.55"/><path d="M12 21V12H21M339 12H348V21M348 135V144H339M21 144H12V135M233 12V144" stroke="#5F96CB" fill="none" stroke-width="1"/><g stroke-dasharray="3 4"><path d="M30 78H227M120 8V148M42 42V112M198 42V112M120 16V142" stroke="#78AFE0" fill="none" stroke-width="1"/></g><path d="M34 111L120 145 206 111 120 77Z" stroke="#5788C2" fill="none" stroke-width="1"/><g><animateTransform attributeName="transform" type="translate" values="0 0;0 0;0 0;0 0;0 0;0 0" keyTimes="0;0.12;0.39;0.56;0.85;1" dur="4s" repeatCount="indefinite"/><g transform="translate(120 104)"><path d="M-78 0V6L0 36V30Z" stroke="#469CD6" fill="#215299" stroke-width="1"/><path d="M0 30V36L78 6V0Z" stroke="#469CD6" fill="#0A2C60" stroke-width="1"/><path d="M-78 0L0 -30 78 0 0 30Z" stroke="#469CD6" fill="#135099" stroke-width="1"/></g></g><g><animateTransform attributeName="transform" type="translate" values="0 0;0 0;0 8;0 8;0 0;0 0" keyTimes="0;0.12;0.39;0.56;0.85;1" dur="4s" repeatCount="indefinite"/><g transform="translate(120 80)"><path d="M-78 0V6L0 36V30Z" stroke="#75DDFF" fill="#215299" stroke-width="1"/><path d="M0 30V36L78 6V0Z" stroke="#75DDFF" fill="#0A2C60" stroke-width="1"/><path d="M-78 0L0 -30 78 0 0 30Z" stroke="#75DDFF" fill="#147DB7" stroke-width="1"/></g></g><g><animateTransform attributeName="transform" type="translate" values="0 0;0 0;0 16;0 16;0 0;0 0" keyTimes="0;0.12;0.39;0.56;0.85;1" dur="4s" repeatCount="indefinite"/><g transform="translate(120 56)"><path d="M-78 0V6L0 36V30Z" stroke="#FFFFFF" fill="#215299" stroke-width="1"/><path d="M0 30V36L78 6V0Z" stroke="#FFFFFF" fill="#0A2C60" stroke-width="1"/><path d="M-78 0L0 -30 78 0 0 30Z" stroke="#FFFFFF" fill="#C7F0FF" stroke-width="1"/><path d="M-55 0L0 -21 55 0 0 21Z" stroke="#5289C4" fill="none" stroke-width="1"/><path d="M-45 4L-15 -8 13 3 39 -7M-30 10L-9 2 14 11 32 4" stroke="#115091" fill="none" stroke-width="1.7"/><path d="M-15 -8V-16L1 -22 17 -16V-8L1 -2Z" stroke="#114985" fill="#EF733F" stroke-width="1"/><path d="M-15 -16L1 -10 17 -16M1 -10V-2" stroke="#FFF2CA" fill="none" stroke-width="1"/><ellipse cx="-59" cy="0" rx="4" ry="2" fill="#164681"/><ellipse cx="59" cy="0" rx="4" ry="2" fill="#164681"/></g></g><path d="M121 33L174 17H220M213 14L220 17 213 20M201 101L221 110V129H192" stroke="#FFAC78" fill="none" stroke-width="1"/><circle cx="192" cy="129" r="3" fill="#FF9357"/><path d="M245 65H336M290 20V110" stroke="#588AC5" fill="none" stroke-width="1"/><circle cx="290" cy="65" r="35" fill="none" stroke="#92C8EE" stroke-width=".8"/><circle cx="290" cy="65" r="23" fill="none" stroke="#92C8EE" stroke-width=".8"/><circle cx="290" cy="65" r="10" fill="none" stroke="#92C8EE" stroke-width=".8"/><path d="M328.00 65.00l6.00 0.00" stroke="#B6E3FF" fill="none" stroke-width="1"/><path d="M327.27 72.41l1.96 0.39" stroke="#B6E3FF" fill="none" stroke-width="1"/><path d="M325.11 79.54l1.85 0.77" stroke="#B6E3FF" fill="none" stroke-width="1"/><path d="M321.60 86.11l1.66 1.11" stroke="#B6E3FF" fill="none" stroke-width="1"/><path d="M316.87 91.87l4.24 4.24" stroke="#B6E3FF" fill="none" stroke-width="1"/><path d="M311.11 96.60l1.11 1.66" stroke="#B6E3FF" fill="none" stroke-width="1"/><path d="M304.54 100.11l0.77 1.85" stroke="#B6E3FF" fill="none" stroke-width="1"/><path d="M297.41 102.27l0.39 1.96" stroke="#B6E3FF" fill="none" stroke-width="1"/><path d="M290.00 103.00l0.00 6.00" stroke="#B6E3FF" fill="none" stroke-width="1"/><path d="M282.59 102.27l-0.39 1.96" stroke="#B6E3FF" fill="none" stroke-width="1"/><path d="M275.46 100.11l-0.77 1.85" stroke="#B6E3FF" fill="none" stroke-width="1"/><path d="M268.89 96.60l-1.11 1.66" stroke="#B6E3FF" fill="none" stroke-width="1"/><path d="M263.13 91.87l-4.24 4.24" stroke="#B6E3FF" fill="none" stroke-width="1"/><path d="M258.40 86.11l-1.66 1.11" stroke="#B6E3FF" fill="none" stroke-width="1"/><path d="M254.89 79.54l-1.85 0.77" stroke="#B6E3FF" fill="none" stroke-width="1"/><path d="M252.73 72.41l-1.96 0.39" stroke="#B6E3FF" fill="none" stroke-width="1"/><path d="M252.00 65.00l-6.00 0.00" stroke="#B6E3FF" fill="none" stroke-width="1"/><path d="M252.73 57.59l-1.96 -0.39" stroke="#B6E3FF" fill="none" stroke-width="1"/><path d="M254.89 50.46l-1.85 -0.77" stroke="#B6E3FF" fill="none" stroke-width="1"/><path d="M258.40 43.89l-1.66 -1.11" stroke="#B6E3FF" fill="none" stroke-width="1"/><path d="M263.13 38.13l-4.24 -4.24" stroke="#B6E3FF" fill="none" stroke-width="1"/><path d="M268.89 33.40l-1.11 -1.66" stroke="#B6E3FF" fill="none" stroke-width="1"/><path d="M275.46 29.89l-0.77 -1.85" stroke="#B6E3FF" fill="none" stroke-width="1"/><path d="M282.59 27.73l-0.39 -1.96" stroke="#B6E3FF" fill="none" stroke-width="1"/><path d="M290.00 27.00l-0.00 -6.00" stroke="#B6E3FF" fill="none" stroke-width="1"/><path d="M297.41 27.73l0.39 -1.96" stroke="#B6E3FF" fill="none" stroke-width="1"/><path d="M304.54 29.89l0.77 -1.85" stroke="#B6E3FF" fill="none" stroke-width="1"/><path d="M311.11 33.40l1.11 -1.66" stroke="#B6E3FF" fill="none" stroke-width="1"/><path d="M316.87 38.13l4.24 -4.24" stroke="#B6E3FF" fill="none" stroke-width="1"/><path d="M321.60 43.89l1.66 -1.11" stroke="#B6E3FF" fill="none" stroke-width="1"/><path d="M325.11 50.46l1.85 -0.77" stroke="#B6E3FF" fill="none" stroke-width="1"/><path d="M327.27 57.59l1.96 -0.39" stroke="#B6E3FF" fill="none" stroke-width="1"/><g><animateTransform attributeName="transform" type="rotate" from="0 290 65" to="360 290 65" dur="4s" repeatCount="indefinite"/><path d="M290 65L303 33A35 35 0 0 1 325 65Z" stroke="#FF985E" fill="#F68549" stroke-width="1"/></g><circle cx="290" cy="65" r="4" fill="#FFFFFF"/><path d="M247 121H332M247 136H332M247 125V132M332 125V132" stroke="#8FC4F6" fill="none" stroke-width="1"/><path d="M252 129v-6M256 129v-3M260 129v-3M264 129v-3M268 129v-3M272 129v-6M276 129v-3M280 129v-3M284 129v-3M288 129v-3M292 129v-6M296 129v-3M300 129v-3M304 129v-3M308 129v-3M312 129v-6M316 129v-3M320 129v-3M324 129v-3M328 129v-3" stroke="#CDEAFF" fill="none" stroke-width="1"/></svg></section><section style="padding:16px 20px 20px;font-weight:700;font-size:24px;line-height:1.45;color:#FFFFFF"><span leaf="">把一张草图，搭成可以运行的原型</span></section></section>
```

### B02 · 章节标尺

```html
<section style="margin:30px 0 15px;padding-top:10px;border-top:1px solid #90B4DE;font-size:20px;font-weight:700;color:#102F55"><span leaf="">先固定输入条件</span></section>
```

### B03 · 观察记录

```html
<section style="margin:20px 0;padding:14px 16px;line-height:1.8;color:#102F55;background-color:#EDF5FF;border-left:4px solid #1856BA"><span leaf="">保持输入不变，再比对两次的结果。</span></section>
```

### B04 · 测量值

```html
<section style="display:inline-block;padding:6px 12px;border-bottom:3px solid #F68549;font-weight:700;color:#102F55"><span leaf="">样本量 32 份</span></section>
```

### B05 · 限制条件

```html
<section style="margin:20px 0;border-top:1px dashed #B94822;color:#923F1F;padding:10px 0"><span leaf="">本轮仅测试本地文件。</span></section>
```

### B06 · 图注

```html
<section style="font-size:13px;line-height:1.7;color:#485E76;margin:5px 0 18px"><span leaf="">图一　两版结构对照</span></section>
```

### B07 · 结论

```html
<section style="border:1px solid #90B4DE;padding:16px 18px;font-size:17px;color:#102F55;font-weight:700;line-height:1.65"><span leaf="">保留经过验证的步骤。</span></section>
```

### B08 · 拼接

```html
<p style="font-size:16px;line-height:1.95;margin:0 0 16px"><span data-ignore-width="" style="display:inline-block;vertical-align:-7px;line-height:0"><svg xmlns="http://www.w3.org/2000/svg" width="59" height="26" viewBox="0 0 59 26" style="display:block;letter-spacing:0"><g stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M2 20H22M12 4V6" stroke="#102F55" fill="none"/><g><animateTransform attributeName="transform" type="translate" values="0 0;0 0;2 0;2 0;0 0" dur="3.25s" repeatCount="indefinite" begin="-0.00s"/><path d="M3 9H7L10 13 7 17H3Z" stroke="#1856BA" fill="#1856BA"/></g><g><animateTransform attributeName="transform" type="translate" values="0 0;-1 0;-2 0;-2 0;0 0" dur="3.25s" repeatCount="indefinite" begin="-0.00s"/><path d="M13 9H21V17H13L16 13Z" stroke="#B94822" fill="#B94822"/></g></g><text x="26" y="18.4" fill="#102F55" font-family="PingFang SC,Microsoft YaHei,sans-serif" font-size="15.5" font-weight="700">拼接</text></svg></span></p>
```

### B09 · 分支

```html
<p style="font-size:16px;line-height:1.95;margin:0 0 16px"><span data-ignore-width="" style="display:inline-block;vertical-align:-7px;line-height:0"><svg xmlns="http://www.w3.org/2000/svg" width="59" height="26" viewBox="0 0 59 26" style="display:block;letter-spacing:0"><g stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22V14M4 7L12 15 20 7M12 15V4" stroke="#1856BA" fill="none"/><circle cx="12" cy="15" r="2" fill="#1856BA"/><g><animate attributeName="opacity" values="0.2;0.2;1;1;1;0.2;0.2;0.2;0.2;0.2" dur="3.5s" repeatCount="indefinite" begin="-0.00s"/><circle cx="4" cy="7" r="2.6" fill="#B94822"/></g><g><animate attributeName="opacity" values="0.2;0.2;0.2;1;1;1;0.2;0.2;0.2;0.2" dur="3.5s" repeatCount="indefinite" begin="-0.00s"/><circle cx="12" cy="4" r="2.6" fill="#B94822"/></g><g><animate attributeName="opacity" values="0.2;0.2;0.2;0.2;1;1;1;0.2;0.2;0.2" dur="3.5s" repeatCount="indefinite" begin="-0.00s"/><circle cx="20" cy="7" r="2.6" fill="#B94822"/></g></g><text x="26" y="18.4" fill="#102F55" font-family="PingFang SC,Microsoft YaHei,sans-serif" font-size="15.5" font-weight="700">分支</text></svg></span></p>
```

### B10 · 分流

```html
<p style="font-size:16px;line-height:1.95;margin:0 0 16px"><span data-ignore-width="" style="display:inline-block;vertical-align:-7px;line-height:0"><svg xmlns="http://www.w3.org/2000/svg" width="59" height="26" viewBox="0 0 59 26" style="display:block;letter-spacing:0"><g stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M1 13H7M7 19L11 6 16 19Z" stroke="#1856BA" fill="#DAE4F4"/><g><animate attributeName="opacity" values="0.2;0.2;1;1;1;0.2;0.2;0.2;0.2;0.2" dur="3s" repeatCount="indefinite" begin="-0.00s"/><path d="M14 13L22 6" stroke="#B94822" fill="none"/></g><g><animate attributeName="opacity" values="0.2;0.2;0.2;0.2;1;1;1;0.2;0.2;0.2" dur="3s" repeatCount="indefinite" begin="-0.00s"/><path d="M14 13L22 13" stroke="#1856BA" fill="none"/></g><g><animate attributeName="opacity" values="0.2;0.2;0.2;0.2;0.2;0.2;1;1;1;0.2" dur="3s" repeatCount="indefinite" begin="-0.00s"/><path d="M14 13L22 20" stroke="#B94822" fill="none"/></g></g><text x="26" y="18.4" fill="#102F55" font-family="PingFang SC,Microsoft YaHei,sans-serif" font-size="15.5" font-weight="700">分流</text></svg></span></p>
```

### B11 · 倒数

```html
<p style="font-size:16px;line-height:1.95;margin:0 0 16px"><span data-ignore-width="" style="display:inline-block;vertical-align:-7px;line-height:0"><svg xmlns="http://www.w3.org/2000/svg" width="59" height="26" viewBox="0 0 59 26" style="display:block;letter-spacing:0"><g stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="13" r="2.3" fill="#1856BA"/><g transform="rotate(0 12 13)"><g><animate attributeName="opacity" values="0.2;1;1;1;0.2;0.2;0.2;0.2;0.2;0.2" dur="4s" repeatCount="indefinite" begin="-0.00s"/><path d="M12 4V7" stroke="#1856BA" fill="none"/></g></g><g transform="rotate(45 12 13)"><g><animate attributeName="opacity" values="0.2;0.2;1;1;1;0.2;0.2;0.2;0.2;0.2" dur="4s" repeatCount="indefinite" begin="-0.00s"/><path d="M12 4V7" stroke="#B94822" fill="none"/></g></g><g transform="rotate(90 12 13)"><g><animate attributeName="opacity" values="0.2;0.2;0.2;1;1;1;0.2;0.2;0.2;0.2" dur="4s" repeatCount="indefinite" begin="-0.00s"/><path d="M12 4V7" stroke="#1856BA" fill="none"/></g></g><g transform="rotate(135 12 13)"><g><animate attributeName="opacity" values="0.2;0.2;0.2;0.2;1;1;1;0.2;0.2;0.2" dur="4s" repeatCount="indefinite" begin="-0.00s"/><path d="M12 4V7" stroke="#B94822" fill="none"/></g></g><g transform="rotate(180 12 13)"><g><animate attributeName="opacity" values="0.2;0.2;0.2;0.2;0.2;1;1;1;0.2;0.2" dur="4s" repeatCount="indefinite" begin="-0.00s"/><path d="M12 4V7" stroke="#1856BA" fill="none"/></g></g><g transform="rotate(225 12 13)"><g><animate attributeName="opacity" values="0.2;0.2;0.2;0.2;0.2;0.2;1;1;1;0.2" dur="4s" repeatCount="indefinite" begin="-0.00s"/><path d="M12 4V7" stroke="#B94822" fill="none"/></g></g><g transform="rotate(270 12 13)"><g><animate attributeName="opacity" values="0.2;0.2;0.2;0.2;0.2;0.2;0.2;1;1;0.2" dur="4s" repeatCount="indefinite" begin="-0.00s"/><path d="M12 4V7" stroke="#1856BA" fill="none"/></g></g><g transform="rotate(315 12 13)"><g><animate attributeName="opacity" values="0.2;0.2;0.2;0.2;0.2;0.2;0.2;0.2;1;0.2" dur="4s" repeatCount="indefinite" begin="-0.00s"/><path d="M12 4V7" stroke="#B94822" fill="none"/></g></g></g><text x="26" y="18.4" fill="#102F55" font-family="PingFang SC,Microsoft YaHei,sans-serif" font-size="15.5" font-weight="700">倒数</text></svg></span></p>
```

### B12 · 定位

```html
<p style="font-size:16px;line-height:1.95;margin:0 0 16px"><span data-ignore-width="" style="display:inline-block;vertical-align:-7px;line-height:0"><svg xmlns="http://www.w3.org/2000/svg" width="59" height="26" viewBox="0 0 59 26" style="display:block;letter-spacing:0"><g stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M3 10V5H8M16 21H21V16M3 16V21H8M16 5H21V10" stroke="#1856BA" fill="none"/><g><animateTransform attributeName="transform" type="translate" values="-5 4;3 -4;0 0;0 0;0 0;-5 4" dur="2.5s" repeatCount="indefinite" begin="-0.00s"/><circle cx="12" cy="13" r="3" fill="#B94822"/></g></g><text x="26" y="18.4" fill="#102F55" font-family="PingFang SC,Microsoft YaHei,sans-serif" font-size="15.5" font-weight="700">定位</text></svg></span></p>
```

## 3. 装配蓝图

B01 接导语。每节以 B02 引出问题，用正文描述操作，再按需插入 B03 观察、B04 数据或 B05 限制。B06 必须紧贴相应配图。结尾有明确判断才用 B07。

## 4. 题材配方

原型设计采用 B01、B02、B09、B03、B07。实验复盘采用 B01、B04、B06、B05、B07。长文按阅读节奏减少装饰，不要求把组件用齐。

## 5. 语义映射

合并用 B08，派生用 B09，多路输出用 B10，时长用 B11，查找位置用 B12。标题、代码和引文不嵌行内标记，所有示例文案与数字必须换成原稿内容。
