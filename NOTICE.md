# Muse WeChat 1.1.0 · 来源、许可与变更

维护者为阿胖（pengguoyong2-sketch）。本次更新于 2026-12-18 完成，使用了 AI 编程工具。

## 灵感与项目关系

开发早期曾安装、阅读并在本地扩展甲木（Jiamu）与摸鱼小李（Moyu Xiaoli）联名的 [gzh-design-skill](https://github.com/isjiamu/gzh-design-skill)。该项目的主题组织、微信文章结构校验及复制预览流程给了我们启发。感谢两位作者。其项目署名为 Copyright (C) 2026 甲木 (Jiamu) × 摸鱼小李 (Moyu Xiaoli)，[许可文件](https://github.com/isjiamu/gzh-design-skill/blob/750a50dffdc4abb5e853b98136dad13a57e64ce3/LICENSE)采用 AGPL-3.0-or-later。

早期设计还研究了摸鱼小李公开文章的排版和动效实现，包括《用 WorkBuddy + Hy4 flash 做 3D 互动课件》。文章与开源项目分别对待，本项目不对他人文章、插图或动画素材授予使用权。Muse WeChat 独立维护，与上述作者无官方合作或背书关系。

## 1.1.0 · 专稿排版与文字变身

更新工作台的动效选取、图文组件、Word 导入和可选 AI 排版。同步更新生成脚本、示例、使用说明和测试。

## 首个公开版本 1.0.0

本版由内部开发版本整理而来。第二主题已更换为蓝图实验室。暖白主题更换行内标记、批注、配图与动效示例。共享动效模块重新绘制七个几何标记，替换旧分镜、浮动注脚和监视器式画框。工作台另行更换三种变身图形、选区和计时效果。修改覆盖 engine、studio、themes、示例、说明和测试。兼容旧主题编号仅用于读取已有偏好。

## 分发

- 项目按 [GNU AGPL v3 或后续版本](LICENSE) 提供，不附担保。商业使用仍须遵守适用许可条件。分发可运行工作台时，请同时提供对应的完整源码、构建脚本和许可信息。若修改本程序并通过网络提供交互，请依第 13 条提供相应源码获取途径。
- studio/clipboard.js 包含 [gifenc 1.0.3](https://github.com/mattdesl/gifenc)，Copyright (c) 2017 Matt DesLauriers，依据 [MIT 许可](studio/gifenc-LICENSE.md) 使用。随附原声明，独立工作台的内嵌脚本也保留该声明。
- 主题名、技术兼容说明及示例中出现的第三方名称归其权利人所有。用户稿件、照片与外部链接内容由各自权利人授权，发布演示请使用获准素材。
