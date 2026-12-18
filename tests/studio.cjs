// SPDX-License-Identifier: AGPL-3.0-or-later
const fs = require("node:fs"),
  path = require("node:path"),
  vm = require("node:vm");
const assert = require("node:assert/strict");
const env = {
  ...JSON.parse(fs.readFileSync(0, "utf8")),
  assert,
  URL
};
const src = name => fs.readFileSync(path.join(__dirname, "../studio", name), "utf8");
const output = vm.runInNewContext(src("morph.js") + "\n" + src("scenes.js") + "\n" + src("render.js") + `
let config={...defaults},doc=fresh(source);
const fragments=[];
assert.equal(style({theme:"titanium-micro-cinema"}).theme,"blueprint-lab");
config.theme="blueprint-lab";
doc=fresh("# 组件测试\\n## 记录");
assert(article().html.includes(blueprintPlate));
assert(!article({staticExport:true}).html.includes("<svg"));
doc=fresh(source);
for(const t of themes){
 config.theme=t.theme_id;
 const live=article();
 const fallback=article({staticExport:true});
 assert.equal(live.words.join(),"发芽,串起来,打包,录音");
 assert.equal(fallback.words.length,0);
 assert(!fallback.html.includes("<svg"));
 assert.equal(live.plain.join(),fallback.plain.join());
 fragments.push(live.html,fallback.html);
}
assert.equal(Object.keys(style({...defaults,author:"secret",text:"private",block:"word"})).length,4);
for(const mode of ["quiet","smart","play"]){
 config=prefs({...defaults,mode,size:19});
 assert.equal("mode" in config,false);
 assert.equal(config.size,19);
 assert.equal(article().words.length,4);
}
assert.equal(style({accent:"red;display:none"}).accent,"");
doc=fresh("打包文件。\\n普通一句。\\n打包礼物。");
doc.edits[1]={kind:"off"};
assert.equal(article().words.length,0);
doc=fresh("叠在一起。\\n打包。",[{line:1,word:"叠在一起",kind:"compress"}]);
assert.equal(article().words.join(),"叠在一起,打包");
doc.choices[2]={kind:"off"};
assert.equal(article().words.join(),"叠在一起");
doc=fresh("不要打包。\\n[官网](https://example.org/a?x=1&y=2) [二](https://example.org/2) 打包\\n**原稿**和**静态**打包\\n![图](https://example.org/p.png)\\n[危险](javascript:alert(1))");
const r=article();
assert.equal(r.words.length,0);
assert.equal(r.links.length,2);
assert.equal(r.images.length,1);
assert.equal(r.issues.length,1);
assert(!r.html.includes("href=\\\"javascript:"));
assert(!r.html.includes("<img"));
assert.equal(r.html.split("<strong>").length,2);
assert(article({staticExport:true,load:true}).html.includes("<img"));
const cases=[
 ["每天早上 8:15 自动发出。","clock"],
 ["我把10份PDF合并成一份。","merge"],
 ["5个 Agent 同时干活。","agents"],
 ["出 4 张封面。","covers"],
 ["它能搜索全网。","search"],
 ["它有长期记忆。","memory"],
 ["生成一段视频。","video"],
 ["占满上下文。","context"],
 ["效率提升了3倍。","speed"]
];
for(const t of themes){
 config={...defaults,theme:t.theme_id};
 for(const [text,type] of cases){
  doc=fresh(text);
  const result=article();
  assert.equal(result.rows[0].scene.type,type);
  assert.equal(result.plain[0],text);
  assert(!article({staticExport:true}).html.includes("<svg"));
  assert(!/NaN|undefined/.test(result.html));
  fragments.push(result.html);
  doc.edits[1]={kind:"off"};
  assert.equal(article().words.length,0);
 }
}
assert.equal(sceneFor(cases[0][0]).minute,15);
assert.equal(sceneFor(cases[1][0]).n,10);
assert.equal(sceneFor("生成三张封面。").n,3);
assert.equal(sceneFor("15个 Agent 同时协作。"),undefined);
for(const text of ["不要生成四张封面。","请帮我生成四张封面。","**生成**四张封面。","> 生成四张封面。","普通内容。"]){
 doc=fresh(text);
 assert.equal(article().words.length,0);
}
const drawing={line:1,kind:"drawing",word:"打包",parts:[{points:[20,10,30,40],dx:21}]};
doc=fresh("打包文件。",[drawing]);
assert.equal(article().rows[0].scene.type,"drawing");
fragments.push(article().html);
for(const points of [[1,2,3,999],[1,2,3,"<script>"],[],[1,2,3,4,5]]){
 doc=fresh("打包文件。",[{...drawing,parts:[{points}]}]);
 const fallback=article();
 assert.equal(fallback.rows[0].effect.kind,"pack");
 assert.equal(fallback.issues.length,1);
}
doc=fresh("生成三张封面。\\n我有长期记忆。\\n生成一段视频。");
assert.deepEqual(article().words.length,2);
const morphKinds=Object.keys(effects).filter(k=>k.startsWith("m_"));
assert.equal(morphKinds.length,12);
for(const t of themes){
 config={...defaults,theme:t.theme_id};
 for(const kind of morphKinds){
  const word=effects[kind][1].split(" ")[0];
  doc=fresh(word+"。",[{line:1,word,kind}]);
  const live=article();
  assert.equal(live.rows[0].effect.kind,kind);
  assert(live.html.includes('dur="8s"'));
  assert(live.html.includes('opacity="0"'));
  assert.equal(live.html.split("<svg").length,2);
  assert.equal(live.plain[0],word+"。");
  assert(!article({staticExport:true}).html.includes("<svg"));
  fragments.push(live.html);
 }
}
doc=fresh("用备忘录。\\n发送推送。\\n"+"一".repeat(700)+"\\n只要5分钟。");
assert.equal(article().words.join(),"备忘录,5分钟");
doc.edits[1]={kind:"off"};
assert.equal(article().words.join(),"5分钟");
doc.edits[1]={word:"备忘录",kind:"code"};
assert.equal(article().rows[0].effect.kind,"code");
doc=fresh("不要归档。\\n**推送**。\\n> 对话框。\\n请帮我翻代码。");
assert.equal(article().words.length,0);
doc=fresh("整理资料。",[{...drawing,word:"整理资料",kind:"m_draw"}]);
assert.equal(article().rows[0].effect.kind,"m_draw");
fragments.push(article().html);
doc=fresh("整理资料。",[{...drawing,word:"整理资料",kind:"m_draw",parts:[]}]);
assert.equal(article().rows[0].effect.kind,"m_stack");
assert.equal(article().issues.length,1);
doc=fresh(["工作流","口播","时间戳","剪视频","剪视频","画条线","压缩","查找","连接器","配音","组合在一起","选择"].map(w=>w+"。"+"甲".repeat(100)).join("\\n"));
config={...defaults,density:"low"};
const sparse=article().words;
config.density="high";
const rich=article().words;
assert(rich.length>sparse.length);
assert.equal(new Set(rich).size,rich.length);
config.block="口播";
assert(!article().words.includes("口播"));
doc.edits[1]={word:"工作流",kind:"snap"};
doc.variant=2;
assert.equal(article().rows[0].effect.kind,"snap");
for(const t of themes){
 config={...defaults,theme:t.theme_id};
 doc=fresh(["我的读书手记","第一章 起步","选题 → 整理 → 发表","完成 35%，目标 80%","- 核对数据","总结：保持记录。","横滑内容甲","横滑内容乙"].join("\\n"));
 doc.blocks[7]=doc.blocks[8]="slide";
 doc.checked[5]=true;
 const live=article();
 assert.equal(live.rows.map(x=>x.block).join(),"cover,chapter,flow,chart,check,end,slide,slide");
 assert.equal(live.html.split("data-muse-strip").length,2);
 assert.equal(live.plain.join(""),doc.text.replaceAll("\\n",""));
 assert(!article({staticExport:true}).html.includes("<svg"));
 assert(!live.html.includes("undefined"));
 fragments.push(live.html);
 config.layout="simple";
 assert.equal(article().rows[0].block,"plain");
 assert.equal(article().rows[6].block,"slide");
}
config={...defaults,layout:"editorial",theme:"blueprint-lab"};
doc=fresh(["从想法到行动","我当时也在想，能做成吗？","可以先看一张地铁图。","关键在于先做一次实验。","记录一次口播。","npx example --help"].join("\\n"));
const feature=article();
assert.equal(feature.rows[0].block,"cover");
assert.equal(feature.rows[1].block,"plain");
assert.equal(feature.rows[2].scene.type,"drawing");
assert.equal(feature.rows[3].block,"quote");
assert.equal(feature.rows[4].effect.kind,"m_audio");
assert(feature.rows[5].code);
assert(!article({staticExport:true}).html.includes("<svg"));
assert.equal(feature.plain.join(""),doc.text.replaceAll("\\n",""));
fragments.push(feature.html);
for(const name of ["地铁线路图","组织架构图","甘特图"])assert(validDrawing(diagramFor(name)));
assert(!diagramFor("不要画地铁线路图。"));
doc=fresh("参考资料\\n请帮我记录问题。\\n这是一个新的方向。\\n\\n> 这是引用。");
assert.equal(article().rows[1].effect,null);
assert.equal(article().rows[3].block,"quote");
for(const layout of ["editorial","auto","simple"]){
 config={...defaults,layout};
 doc=fresh(["录音","拼接","命令","打包","发芽","解锁","推送","脚本","取舍","剪视频","压缩","配乐"].map(w=>w+"。"+"甲".repeat(180)).join("\\n"));
 const autoResult=article();
 const morphs=autoResult.rows.filter(r=>r.effect?.kind.startsWith("m_"));
 assert(morphs.length>=Math.round(autoResult.words.length*.4));
 assert.equal(new Set(morphs.map(r=>r.effect.kind)).size,morphs.length);
 doc=fresh("录音。",[{line:1,word:"录音",kind:"voice"}]);
 assert.equal(article().rows[0].effect.kind,"voice");
 doc=fresh("不要录音。\\n禁止推送。\\n只想安静地待着。");
 assert.equal(article().words.length,0);
}
JSON.stringify(fragments)
`, env);
process.stdout.write(output);

// Simulate a rejected rich clipboard write and a failed legacy command.
// A false return or missing copy event must never produce a success message.
async function copyTest(legacy, fire, expected) {
  let selected = false,
    listener, msg;
  const document = {
    createRange: () => ({
      selectNodeContents() {}
    }),
    addEventListener: (_, fn) => listener = fn,
    removeEventListener: () => listener = null,
    execCommand: () => {
      if (fire) listener({
        clipboardData: {
          setData() {}
        },
        preventDefault() {}
      });
      return legacy;
    }
  };
  await vm.runInNewContext(src("clipboard.js") + '\ncopyRich({innerHTML:"<p>test</p>"},"test",notify)', {
    document,
    notify: m => msg = m,
    Blob,
    ClipboardItem: class {},
    navigator: {
      clipboard: {
        write: () => Promise.reject(Error())
      }
    },
    getSelection: () => ({
      removeAllRanges() {
        selected = false;
      },
      addRange() {
        selected = true;
      }
    })
  });
  assert.equal(selected, !expected);
  assert.equal(listener, null);
  assert(msg.includes(expected ? "已复制" : "自动复制失败"));
}
Promise.all([copyTest(false, false, false), copyTest(true, false, false), copyTest(true, true, true)]).catch(e => {
  console.error(e);
  process.exitCode = 1;
});
