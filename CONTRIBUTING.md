# 贡献指南

这个仓库有两层东西：**生成规则**（`SKILL.md` + `references/`）和**已验收产物**（`demos/`）。
改规则必须同步改 demo，否则下一个人照着规则做出来的东西和样例对不上。

## 三种贡献，优先级从高到低

1. **报"图错了"**——最受欢迎。自检只看读数，图画错了它发现不了。请用 Issue 模板，附 ID、截图、你期望看到什么。
2. **加一张内核卡**——按下面的流程，一次只加一张。
3. **改骨架 / 契约**——影响面最大，先在 Issue 里说清楚"哪个真实案例证明现在这套不够用"。

## 加一张内核卡

### 1. 领一个 ID

`C01–C31` 已分配。新卡从 **C32** 往后顺延，**不要复用、不要插队**（ID 是 `demos/` 文件名、路由表、Issue 里的通用货币）。

### 2. 写卡（9 字段，顺序不变）

模板在 [`SKILL.md`](SKILL.md) §5。硬要求：

- `st.range` 必须声明，纯滑块写 `null`；
- 滑块默认值 **必须** 与内核变量初值一致，且落在步长格点上（`1.15 / step .02` 会被吸成 `1.14`，差这 0.01 就触发 reset 漂移）；
- `onPointer` 必须用 `function onPointer(e){…}` 声明，不能写 `const`（TDZ 里 `typeof` 会抛错）；
- 代码 ≤28 行，整卡 ≤40 行。

### 3. 装配 demo

复制 `references/10-2d-core.md` 的完整骨架，替换 `init0()` / `render()` / `st.range`，
**改 4 处文案**（`<title>`、`<h1>`、`.sub`、`.proof`），存成 `demos/C32.html`。
`.out` 三个标签必须与卡里"读数槽"逐字一致。

### 4. 跑四道检查（缺一不可）

```bash
# 1 语法：每个 HTML 只允许一个 <script>
perl -0777 -ne 'print $1 if /<script>(.*?)<\/script>/s' demos/C32.html > /tmp/a.js && node --check /tmp/a.js

# 2 零外链：必须是 0
grep -cE 'src="http|href="http|@import|url\(http' demos/C32.html

# 3 自检：必须是 PASS
chromium --headless --disable-gpu --no-sandbox --virtual-time-budget=2500 \
  --dump-dom "file://$PWD/demos/C32.html?selftest=1" | grep -A1 'id="selftest"'

# 4 结构：全仓库一遍
python3 scripts/check_skill.py .
```

### 5. 同步三处索引

- `references/00-routing.md`：加关键词 → C32；
- `demos/README.md`：加一行表格；
- `demos/index.html`：在 `DATA` 数组里加一条（分类、ID、标题、一句话）。

漏了第 3 处，Pages 上的索引页就少一张卡。

## PR 检查清单

- [ ] 只加了一张卡 / 只改了一处，没有夹带无关格式化
- [ ] `node --check`、外链 0、`?selftest=1` PASS、`check_skill.py` 全过
- [ ] 新 demo 已在 320px 宽与深色模式下看过
- [ ] 没有改 `C0–C10` 编号、没有改已分配的 ID、没有重命名 `references/` 文件
- [ ] 没有新增外部依赖（CDN、字体、构建工具一律不要）
- [ ] 若改了契约，`CHANGELOG.md` 里写了"改了什么 + 为什么"

## 提交信息

`feat: C32 某某演示` / `fix: C14 离心率读数在 e=1 时为 Infinity` / `docs: 补 README 英文版`。
一条提交只做一件事；修复类请带上复现方式。

## 不要做的事

- 不要给 `demos/` 里的文件加"演示用"的假数据——它们是回归基线，必须真实；
- 不要为了好看改配色（三色体系与 `fill-opacity` 范围是刻意的，见 `SKILL.md` §7）；
- 不要把 `SKILL.md` 写长——200 行是防膨胀装置，不是建议值。
