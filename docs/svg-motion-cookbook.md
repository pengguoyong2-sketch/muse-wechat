# 1.0 动效与版式手册

## 选择动作

每段最多一个动作，保留原文和标点。下表列出七种可在工作台和完整 HTML 主题中共用的行内标记。文字始终可见，动画占用词语左侧的独立空间。重要数据、引文、代码和狭窄表格保留纯文字。

| 动作键 | 示例 | 画面 |
| --- | --- | --- |
| splice | 拼接 | 两个榫形件沿短轨靠拢 |
| orbit | 倒数 | 刻度依次亮起 |
| branch | 分支 | 三个末端节点依次通电 |
| fold | 归档 | 折页落入收纳格 |
| prism | 分流 | 三角形把输入导向三条路径 |
| locate | 定位 | 圆点落在四角校准框中 |
| relay | 转交 | 小球沿折线路径往返 |

## 接入工作台

在 JSON 计划中写入原稿实际行号和连续原词。完整例子见 [原稿](../examples/blueprint.md) 和 [方案](../examples/blueprint-plan.json)。普通文章建议少量点缀。示例为了展示七种动作提高了密度。

~~~bash
python3 engine/studio.py examples/blueprint.md --plan examples/blueprint-plan.json --profile examples/blueprint-profile.json -o lab.html
python3 engine/kinetic_gallery.py gallery.html
~~~

## 接入 HTML

~~~python
from engine.motion_kit import get_palette, signal, field_table, figure_card
from engine.blueprint import plate
from engine.wechat_compiler import compile_fragment, audit_fragment

p = get_palette("blueprint-lab")
raw = plate() + "<p>把两个镜头" + signal("拼接", "splice", p) + "起来。</p>"
out = compile_fragment(raw, preserve_text=True)
assert audit_fragment(out).ok
~~~

- plate() 生成纯几何刊头，标题放在独立的 HTML 容器中。只有蓝图主题工作台的首个一级标题自动附图。静态导出仅保留标题。
- field_table("实测", "输入", ["结果"], [("草稿", [("通过", True)])], p) 生成整表横滑对照。列宽固定，单元格按内容换行。
- figure_card("图一", url, p, "装配顺序") 将图号和说明置于图片外。只传入有使用权且经核实的图片链接。
- detail_notes("补充", "测试条件", ["本地文件", "离线运行"], p) 生成可滚动说明。关键内容优先直排，不依赖点击后才显示。
- 正文文本和图片可以放在无样式的 span[leaf] 中。SVG 及可滚动容器须独立放置。复制前等待 GIF 准备完成，粘贴后在手机预览确认。GIF 会固定背景，无法保存可点击状态。
