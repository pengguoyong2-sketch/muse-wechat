# 工作台与智能体选词

## 两个入口

- 原稿使用 `python3 engine/studio.py 文章.md -o 编辑.html`，可加 `--plan plan.json`、`--profile muse-profile.json`、`--embed-images`。导出的独立页面包含原稿，重开回到生成时的内容。修改后记得存版本或导出。
- 已有定制 HTML 走 [Skill 高级流程](../SKILL.md)。命令行默认保留旧的中文标点整理行为，有变化会警告。加 `--preserve-text` 保留原标点。

工作台直接展示创意动态。网页使用本地短语表，优先长词，略过常见否定语境、敏感事件和已有强调。自动选择时每种动作最多出现两次，避免连续重复同一动作，基础字效自动分配最多 14 处。[变身](kinetic-type.md)和[句号场景](scenes.md)另行计数，仍共用每段一处的限制。人工或智能体指定优先，可超出自动配额。静态 HTML 只在导出时移除字效，保留主题样式。点某段可以改用同段其他原词。直接编辑原稿时，变动行的指定动作会清除；原样保留的前后行跟随行号移动。

## 如何让智能体理解上下文

先读完全文，再按照[选择方案示例](../examples/letter-plan.json)为[这篇短文](../examples/letter.md)选词。第 9 行的种子真的在发芽，第 13 行有把照片接成时间线的动作，第 17 行把种子装包。第 19 行虽有「录音」，情感重心是外婆的笑声，留白。方案外的行由词库补充，`off` 阻止该段自动选择。每个词取行内首次出现的位置。

| 文意 | 键 |
| --- | --- |
| 机械与空间 | belt 传送、pack 封箱、press 回弹、compress 压缩、magnet 吸附、unlock 解锁，这六种带立体投影 |
| 编辑与查找 | code 光标、snap 划线、lens 放大、pencil 批注、select 拖选、crop 裁切、align 对齐 |
| 过程与变化 | rock 摆动、run 接力、pit 踩空、launch 起飞、balance 权衡、timer 计时、speed 提速 |
| 声画与自然 | voice 声波、grow 发芽、ripple 涟漪、link 连接、film 胶片 |

不必只选词库中的字。例如「几张散页合到一处」的「合到一处」可以用 magnet。若语境是学术引文或灾情描述，宁可不选。智能体方案通过物理行、原文子串、动作白名单、重复与保护区域检查。网页本身不会调用大模型。

## 维护与隐私

在主题注册表新增有效主题后重新生成工作台。工作台从引擎读取色板和 32 个基础动作与 12 个变身动作，为 2 到 7 字生成 SVG 字形模板。新主题自动获得基础标题和共享字效，需要专属标题时扩展 studio/render.js。复杂组件继续在 themes 里定义。

静态工作台没有正文上传接口。使用 HTTPS 图片前会提示加载，导出的 HTML 会引用对应地址。只对自己检查过的稿件使用本地图片打包，目录必须在稿件目录内。相对路径含空格、复杂嵌套 Markdown、HTML 和表格请用定制流程核对。版本与偏好按浏览器存储，离线文件存储行为取决于浏览器。分享仅传样式参数，偏好 JSON 另含署名和禁用词。内测站点变更访问范围需另行授权。

```bash
python3 -m unittest discover -s tests
python3 engine/theme_doctor.py .
python3 engine/studio.py examples/letter.md --plan examples/letter-plan.json -o muse.html
```

可选安装 Node 18+ 以运行 JS 渲染和复制故障回归。生成工作台本身不需要 Node。部署静态页时使用 `python3 engine/studio.py -o index.html` 的示例输出，不要上传个人文章的工作台。发布前重新检查 README 体验地址、可见范围和代码版本。
