# Muse WeChat · 让公众号里的字动起来

**[在线体验排版工作台](https://pengguoyong2-sketch.github.io/muse-wechat/)**　·　[在线预览 32 种动效](https://pengguoyong2-sketch.github.io/muse-wechat/gallery.html)　·　**[下载 WorkBuddy 安装包](https://github.com/pengguoyong2-sketch/muse-wechat/releases/download/v1.1.0/muse-wechat-skill-1.1.0.zip)**

写到「打包」，纸箱在字后合上。写到「踩过坑」，字脚跟着一滑。把一篇 Markdown 或纯文本放进 Muse，挑出值得动的几个词，其他地方留给阅读。

![同一句话的原稿和排版对比，打包和踩过坑使用引擎生成的真实 SVG](assets/hero-banner.svg)

点击「写原稿」换成自己的文章，再点「看效果」预览排版。等动图生成后，点击「复制到公众号 · GIF」，粘贴到公众号草稿里，发布前请用手机微信预览。

**安装或离线使用**　将 ZIP 交给 WorkBuddy，告诉它「请安装 Muse WeChat，用蓝图实验室主题排版我的文章」。也可以下载[离线工作台](https://github.com/pengguoyong2-sketch/muse-wechat/releases/download/v1.1.0/Muse-Blueprint-1.1.0.html)或[离线动效画廊](https://github.com/pengguoyong2-sketch/muse-wechat/releases/download/v1.1.0/Muse-Motions-1.1.0.html)，用 Chrome 打开。

**1.1.0**　[蓝图实验室示例](examples/blueprint.md) · [生成方法](docs/svg-motion-cookbook.md) · [许可与变更](NOTICE.md)

使用 Python 3.9+ 在项目目录生成新版工作台。

~~~bash
python3 engine/studio.py examples/blueprint.md --profile examples/blueprint-profile.json --plan examples/blueprint-mixed.json -o lab.html
~~~

## 先试一篇自己的文章

在线工作台默认使用「专稿排版」。在本地识别开篇、转折、关键句、命令和收尾，按上下文选择字效。遇到线路、组织层级和时间安排，可生成相应的几何示意动图。示意图用于辅助理解，实际站点、人数、进度以原文为准。切换「杂志排版」可增加卡片和图框。

「AI 深度排版」是可选项。可以复制任务交给 WorkBuddy，再粘贴返回的 JSON。也可填写支持浏览器跨域访问的 Chat Completions 兼容接口，点击发送后会把稿件文字和排版任务传给该服务。页面不保存密钥。模型只能建议组件、原文选词和受限几何图形。检查后点击应用，可以撤销。敏感稿件请使用本地排版。

直接粘贴纯文字，或点「导入」选择 DOCX、Markdown、TXT。DOCX 在浏览器中读取正文和常用内嵌图片，不保留复杂表格、分页或页眉页脚。图片随工作台会话保留，导出原稿 MD 不会打包图片。更新安装包后请重新生成工作台，旧 HTML 不会自动升级。

- 在右栏打开「查看组件示例」，无需替换当前稿件。点预览段落可指定刊头、章节、重点、引用、批注、结语或图文画框。
- 横滑卡组、清单可设置连续行数。清单在网页中可勾选，复制时保留当前状态。资料框超过 440 像素可滚动。滑动效果请在微信手机预览中确认。
- 用箭头分隔步骤，例如「选题 → 试写 → 校对」。主题数据图按出现顺序绘制前 8 个 0–100% 的百分数，发布前请核对数值和语境。
- 「重新排版」调整自动重点卡，保留手动指定的组件。切换「简洁排版」可关闭自动卡片。

在线工作台的示例已逐段指定动效。换成自己的文章后，右侧「自动动效」可选克制、标准或丰富，点「换一组」重新分配。系统在浏览器内按词库匹配，优先分散位置、减少重复，实际数量取决于原文。手动指定的段落会保留。

示例里的种子会发芽，外婆的录音会振动。换成自己的文章，Muse 会根据内容挑选合适的动作。点预览中的一段，输入原文里连续的 2 到 7 个汉字，就能换动作、停用或还原。

**每个正文段落最多一处装饰**，包括局部加粗。链接、代码与配图优先保留。六套主题共享 32 种文字动效，其中 6 种有立体投影。另有 12 种行内变身，原词短暂变成图形再复原。词义合适时，自动排版以 40%～50% 的动效为行内变身，优先保留专属插图和手动选择。用工作台试试「我打开备忘录。」在段落菜单里选择「变身 · 翻书」也能预览。复杂的定制插画和专稿图表仍需由智能体按稿件设计。

## 让动效跟着内容走

写「生成三张封面」，画面展开成三格。改为「每天 8:15 自动推送」，句尾出现小钟。离线工作台有 9 类场景，数量和时间来自原文。遇到需要专门解释的概念，运行 Skill 的智能体可以为这一篇画一段新动画。换稿后自动重新匹配，专属插图需让智能体重新设计。

[查看规则和限制](docs/scenes.md) · [查看换窗口示例](examples/scenes.md)

~~~bash
python3 engine/studio.py examples/scenes.md --plan examples/scenes.json -o scenes.html
~~~

## 在本地打开，或交给智能体

下载并解压仓库，在根目录用 Python 3.9+ 运行。生成工作台只需要标准库，双击输出的 HTML 就能离线使用。

```bash
python3 engine/studio.py -o muse.html
python3 engine/studio.py examples/demo-article.md -o demo.html
```

将本版 ZIP 和这段指令一起交给 WorkBuddy。

> 请从附件 muse-wechat-skill-1.1.0.zip 安装或更新 Muse WeChat。读取 SKILL.md，用包内 engine/studio.py 生成默认复制 GIF 的示例工作台。

## 第二次用，少调几遍

- 在「排版记忆」中保存署名、主色、主题、字号、行距和禁用词。换电脑可导入偏好 JSON。
- 在「版本」里手动保存正文与字效，随时恢复。版本留在当前浏览器，清除站点数据会丢失。重要原稿另存为 Markdown。
- 「分享同款」只传主题、颜色、字号和行距。在线链接沿用站点访问权限，离线可互传样式码。文章不加推广尾巴。带原稿的工作台、偏好文件和导出的文章都可能含私人信息。

## 发布前花一分钟检查

支持标题、段落、单行引用、加粗、行内代码、围栏代码块和常用 Markdown 链接、图片。每个非空正文行独立排版，复杂表格、嵌套语法和原始 HTML 请走[高级流程](SKILL.md)。网页不调用外部模型，也不主动上传原稿。点击加载远程图片会访问图片地址。本地图片可用 `--embed-images` 打包。

点「原文核对」查看提示，复制后可在检查面板粘贴回读。微信可能调整外链、图片、SVG 或动画。请按[微信验证步骤](docs/wechat-check.md)保存并重开草稿、在手机上预览。遇到异常可用「导出」里的静态 HTML，或仅关闭有问题的那一段再复制。

[全部主题](themes/registry.json) · [动效组件](docs/svg-motion-cookbook.md) · [开发与验证](docs/studio.md) · [反馈问题](https://github.com/pengguoyong2-sketch/muse-wechat/issues)

## 来源与致谢

感谢甲木与摸鱼小李的联名项目 [gzh-design-skill](https://github.com/isjiamu/gzh-design-skill)。早期开发学习了该项目的主题组织、结构校验与预览流程，也研究了摸鱼小李公众号文章的文字动效。Muse WeChat 由阿胖独立维护。详细说明见 [NOTICE](NOTICE.md)。

代码采用 [AGPL-3.0-or-later](LICENSE)，允许依许可条款商用。定制、部署及技术支持可联系维护者。

## 1.1.0 · 默认 GIF 复制

在 WorkBuddy 安装或更新后，必须用本包的 engine/studio.py 或 engine/preview_studio.py 重新生成页面。旧 HTML 不会自动更新。交付生成的工作台，保留内嵌脚本，不要另写复制按钮或用原始 SVG 片段替代工作台。

打开页面即在本地准备动图。预览仍用 SVG。修改正文或主题后自动重新生成，等「复制到公众号 · GIF」可用时点击一次，粘贴至空白草稿并用手机预览。没有动效时直接复制正文。内置浏览器限制脚本、下载或剪贴板时，用 Chrome 打开同一 HTML 文件。

GIF 固定背景，最长截取 15 秒。点击交互或无法转换的动画会提示用户确认是否保留 SVG。需要原生交互时可在「动图助手」复制原始 SVG。若微信过滤内嵌 GIF，请在助手中下载对应原件并通过公众号图片功能上传。不要自动上传、发送或发布。


## C07 自查清单

微信实测可能无法触发。普通清单优先采用静态文字行。只有明确要求交互时，使用奶油主题 C07 的整行 SVG 模板，每项独立重复一次。保留 click 和 restart="never"，圆圈继承组填色。沿用示例的操作提示，勿在其他正文中承诺微信支持点击。用 engine/preview_studio.py 生成页面。「复制互动版」保留单次打勾，刷新重置。手机预览无法打勾时，用「复制静态清单」重贴全文，保留其他 GIF 和滚动框。
