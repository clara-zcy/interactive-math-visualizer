# 高中数学可视化

<p align="center"><img src="docs/shots/C14.gif" width="500" alt="圆锥曲线：拖 e 从 0.2 到 1.8，PF÷d 恒等于 e"></p>

<p align="center">
  <b>拖动、旋转、调滑块——屏幕上有一行数字当场告诉你：你以为会变的那个量，其实没变。</b><br>
  <sub>MIT · 零依赖 · 36 个单文件演示 · 断网可跑 ｜ <a href="README.en.md">English</a></sub>
</p>

<p align="center"><sub>
<b>EN</b> · Single-file interactive SVG demos for Chinese high-school math — drag, rotate, move a slider, and a live readout shows the quantity that did <i>not</i> change.<br>
Three fully English samples: <a href="https://clara-zcy.github.io/interactive-math-visualizer/demos/C14.html">conic sections</a> · <a href="https://clara-zcy.github.io/interactive-math-visualizer/demos/E2.html">cube cross-section</a> · <a href="https://clara-zcy.github.io/interactive-math-visualizer/demos/C24.html">binomial distribution</a><br>
Docs and the other 33 demos are in Chinese — <a href="README.en.md">full English README</a>
</sub></p>

---

## 在线试玩

**<https://clara-zcy.github.io/interactive-math-visualizer/demos/>**

36 个演示，点开就玩，不需要安装、不联网也能跑。

> **C14、E2、C24 三个页面另提供英文版**，方便非中文读者判断交互质量；其余 33 个为中文。

## 这是什么

一套**给高中数学**用的交互演示：每个演示是一个 `.html` 文件，学生拖一下、调个滑块，
图上就有一行数字实时告诉他——"这个量看起来该变，其实没变"。

同时它也是一个 **AI Skill**：把这个仓库放进 `~/.codebuddy/skills/`（或 Claude Code 的 `~/.claude/skills/`），
AI 就能按 31 张内核卡 + 1 套 3D 引擎，为任意高中命题生成同样风格的演示。

## 三个例子，看它到底在做什么

| | 拖什么 | 该发现什么 |
|---|---|---|
| <img src="docs/shots/C24.png" width="250"> | `n`、`p` | 柱子形状一直在变，**面积和恒为 1**；柱高是概率密度，不是频数 |
| <img src="docs/shots/C21.png" width="250"> | 切点 | `f` 在爬坡的地方，`f′` 正好过零；**两个图共用一把尺** |
| <img src="docs/shots/E2.png" width="250"> | 截面参数 `d` | 截面从三角形变六边形再变三角形，**边数只跟平面与几条棱相交有关** |

## 覆盖范围

31 张内核卡 + 5 个立体演示，按教材模块切：

| 模块 | ID | 张数 | 代表演示 |
|---|---|---|---|
| 函数与集合 | C01–C06 | 6 | 图象变换（含 \|x\| / \|f\|）、零点与二分法、Venn 图 |
| 三角与解三角形 | C07–C10 | 4 | 单位圆定义、y=A·sin(ωx+φ)、拖顶点验余弦定理、辅助角 |
| 向量·复数·解析几何 | C11–C16 | 6 | 数量积投影、复数乘法=旋转+伸缩、**到焦点与准线之比恒为 e** |
| 数列与导数 | C17–C21 | 5 | 等比项与和、切线扫过曲线、黎曼和、f 与 f′ 双图 |
| 概率 | C22–C28 | 7 | 两枚骰子、二项、正态 3σ、期望=加权重心、条件概率 |
| 统计与计数 | C29–C31 | 3 | 最小二乘、χ² 独立性检验、杨辉三角 |
| 立体几何 | D1, E1–E4 | 5 | 可旋转多面体、三视图、平面截正方体、体对角线夹角、外接球 |

每张卡 9 字段：`一眼看出 / 自由参数 / 滑块 / 读数槽 / 残差类型 / 误解 / 坑 / 代码`。
其中「**误解**」写的是学生最可能怎么想错——这是这个项目真正的价值所在，`demos/` 每个页面底部都印着它。

36 个演示各自讲什么、编号对应哪个知识点，完整清单在 [`demos/README.md`](demos/README.md)，一页扫完就能判断明天这节课有没有现成的。

## 装成 Skill

```bash
git clone https://github.com/clara-zcy/interactive-math-visualizer.git \
  ~/.codebuddy/skills/interactive-math-visualizer
```

两条硬要求：

1. `SKILL.md` 在目录根部；
2. 目录名等于 frontmatter 的 `name: interactive-math-visualizer`——带 `-v2` 之类后缀时，部分平台会报"名称不匹配"而不加载。

`~/.codebuddy/skills` 换成你所用平台的 skills 目录（Claude Code 是 `~/.claude/skills`）。
验证：`ls ~/.codebuddy/skills/interactive-math-visualizer/references/ | wc -l` 应为 `12`。

> 不要只拷 `SKILL.md`——**代码全在 `references/` 里**，缺了它 AI 只能凭记忆瞎写。

**触发词**："做个可交互的演示" / "能拖的图" / "能转的立体" / "滑块调参数看变化" / "动点轨迹" / "单文件 html 演示"。

## 怎么用它生成一个新演示

1. 说需求（"做个椭圆两焦点定义的演示"）；
2. Skill 先路由到 ID（C15），读骨架 + 该卡代码；
3. 产出单文件 HTML：1 个可拖对象 + ≤3 个滑块 + 4 个实时读数 + 1 行残差；
4. 自检 `?selftest=1` 必须 PASS，再人工过一遍视觉清单。

## 质量：自检 + 视觉基线

每个 demo 都支持 `?selftest=1`：把滑块推到两端、扫一遍采样点，抓 NaN / Infinity / 退化读数 / reset 漂移，页首打印 `PASS` / `FAIL` / `WARN`。

```bash
# 语法
perl -0777 -ne 'print $1 if /<script>(.*?)<\/script>/s' demos/C14.html > /tmp/a.js && node --check /tmp/a.js
# 零外链（必须 0）
grep -cE 'src="http|href="http|@import|url\(http' demos/C14.html
# 自检
chromium --headless --disable-gpu --no-sandbox --virtual-time-budget=2500 \
  --dump-dom "file://$PWD/demos/C14.html?selftest=1" | grep -A1 'id="selftest"'
```

**自检只查读数，查不出"图画错 / 没画"。** 人工目检时，36 个 demo 有 9 个是"四个读数全对、图是错的"——
所以 `demos/` 同时是**视觉基线**，不是可有可无的样例。逐条记录见 [`VERIFY.md`](VERIFY.md)。

## 目录结构

```
SKILL.md                 入口：判据、加载协议、11 条硬契约、体量预算、7 步流程、卡格式、视觉规范
references/              12 份，按 ID 路由，单次只加载 900–1000 行
├── 00-routing.md        关键词 → ID、教材模块 → ID、优先级、拆分模板
├── 10-2d-core.md        2D 骨架（完整可运行，含 ?selftest=1）
├── 11–16-kernel-*.md    31 张内核卡，C01–C31
├── 20-3d-core.md        3D 引擎（面表、投影、着色、面数预算）
├── 21-3d-variants.md    E1 三视图 / E2 截面 / E3 空间向量 / E4 外接球
├── 30-quality.md        检查命令、人工清单 9 条、失败案例库
└── 40-formulas.md       公式表、退化处理、数字格式
demos/                   36 个已验收演示 + index.html（在线目录页）
docs/shots/              README 截图
scripts/check_skill.py   结构检查（CI 用）
```

设计取舍：`SKILL.md` 每次任务都会被整篇读进上下文，所以**里面不放代码**，代码按 ID 路由按需取。
单个任务实际只读 4–6 个文件、约 900–1000 行。

## 一个取舍：宁可慢，不砍行数

有人反馈生成一个演示要花几分钟。能压，但没压——单页 350–500 行是内容撑出来的：读数槽、残差行、误解段落，各占一块。压到 200 行，速度快一倍，但读数会没了、残差会没了，那就成了"看起来在动、其实什么都没证明"的动画。

能优化的是**加载量**：一次只读 ≤3 个 reference（约 900–1000 行），而不是把 12 份全塞进去。模型自身的推理速度，不在这个仓库能管的范围里。

## 已知局限

- 3D 球面用 12 条经线折线近似，**不做遮挡**，只适合看"球是否包住顶点"
- 圆锥/圆柱用 n=28 近似，体积读数与 2π 有 0.1% 级误差，读数已标"≈"
- 可视化只展示一致性，**不证明定理**；标 (a) 类的残差是同义反复，不能当"已验证"
- 深色模式下部分 `fill-opacity .18–.22` 的浅填充对比偏弱（描边可辨）
- 纯符号变形、计数技巧、量词结构不该做图，`SKILL.md` §6 会直接劝退

## 贡献

见 [`CONTRIBUTING.md`](CONTRIBUTING.md)。最欢迎的是**报"图画错了"**——自检抓不到，只能靠人眼。
> 本项目由个人在业余时间维护。Issue 会看，但不保证响应时间；
> 功能建议欢迎提，但不承诺排期。

## 关于 AI 参与

这个仓库是**人机协作**的产物，分工如下：

- **知识框架与教学判断**（作者）：选哪些命题、每张卡的"不变量"是什么、哪些情况该劝退、误区怎么写、验收标准。
- **代码与文字的实现**（AI 辅助）：36 个 demo 的初稿、`references/` 的骨架与内核代码。
- **校验**（作者 + 工具）：作者逐页运行、拖动、把滑块推到两端，核对读数与图形是否对得上；`?selftest=1` 做数值回归；截图逐张目检。

工具能证明"读数没炸"，证明不了"图没画错"——[`VERIFY.md`](VERIFY.md) 第三节记录的 9 个"四个数字全对、图是错的"案例，就是人工目检补上的那一环。发现错误请按 [`CONTRIBUTING.md`](CONTRIBUTING.md) 提 Issue，这比任何声明都管用。

## 许可

[MIT](LICENSE)。
