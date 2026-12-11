<!-- 载入条件：生成完毕、交付前必读。 -->

# 自检

## 三条命令（缺一不可）

```bash
# 1 语法（单文件版只允许一个 <script> 块，否则只查一半代码）
perl -0777 -ne 'print $1 if /<script>(.*?)<\/script>/s' demo.html > /tmp/a.js && node --check /tmp/a.js

# 2 零外链（必须是 0；0 是唯一合格值，>0 说明引了 CDN / 外链字体 / http 图片）
grep -cE 'src="http|href="http|@import|url\(http' demo.html

# 3 截图（?selftest=1 看 PASS / FAIL）
chromium --headless --disable-gpu --no-sandbox --window-size=440,760 \
  --virtual-time-budget=2500 --screenshot=/tmp/s.png "file://$PWD/demo.html?selftest=1"
```

`?selftest=1` 同时会往页面底部插一行 `<pre>`，无头环境可直接读：

```bash
chromium --headless --disable-gpu --no-sandbox --virtual-time-budget=2500 \
  --dump-dom "file://$PWD/demo.html?selftest=1" | grep -A4 'id="selftest"'
```

## `?selftest=1` 结果怎么读

| 输出 | 含义 | 处理 |
|---|---|---|
| `PASS` | 所有参数极值 × `st.t` 采样点，读数无 NaN / undefined / Infinity | 通过 |
| `FAIL` + 行 | 读数炸了（NaN / undefined / Infinity），或还是初始占位符 `–`（en dash，说明 `render()` 没覆盖到） | **必须修**：回内核的 `nf()`、补 `textContent`、或夹定义域 |
| `FAIL` + `reset 漂移: v1,v2` | 复位后读数回不到首帧——**内核变量初值 ≠ 滑块 init**（或初值不在步长格点上，被吸附后变了） | 把 `let x = …` 与 `mkSlider(…, x, …)` 写成同一个数，且该数落在步长格点上 |
| `WARN n 处` | 出现了 `—`（em dash，合法退化读数） | 允许，但要检查：若某张卡的**整段滑块**都是 WARN，说明范围选错，回 `SKILL.md §3` 的可辨性规则重设 |

自检跑完会自动走一遍 `resetAll()`：滑块回默认值、`st.t` 回初值、页面回到初始画面，
**并比对四个读数是否与首帧一致**——不一致即报 `reset 漂移`，这是抓"初值漂移"的唯一手段。

## 人工清单 9 条

- [ ] 拖到四角 / 两端，点不脱离约束
- [ ] 特殊位置无 NaN（θ=0、π/2、π；分母为 0；三角形退化）
- [ ] 滑块**恰好停在定义域边界**（如 e=1、a=0、q=1、p 取最小）时也正常，而不只是两端
- [ ] 手算一个点核对读数
- [ ] 残差行符合其声明的 (a)/(b) 类型——(a) 恒 0，(b) 有界不要求 0
- [ ] 断网可用，无网络请求
- [ ] 手机横竖屏、缩放后拖动跟手
- [ ] 暗色模式线条与文字可读
- [ ] Tab 可聚焦，方向键可微调
- [ ] 重置回到初始状态（含暂停动画、滑块回默认值）

## 失败案例库

| 症状 | 先查哪一行 |
|---|---|
| 白屏 / 只有一半 | CSS 变量缺兜底 → `stroke` 回退 `none` |
| 有图但拖不动 | `pointerdown` 里漏 `preventDefault`；或事件没绑到 `fig` |
| 拖动跳变 | 用了 `offsetX/Y`，应改 `getScreenCTM().inverse()` |
| 手机拖动会滚页 | 漏 `touch-action:none` |
| 角度过 ±π 突然翻转 | `atan2` 未做区间连续化 |
| 立体面忽明忽暗 | 法向未归一化，或 `Lg` 被放到了世界坐标 |
| 旋转时棱穿透 | 按顶点序画而非按面心深度排序 |
| 数字显示 `–` 而不是 `—` | `nf()` 的退化分支写错；或初始 HTML 占位符没被覆盖 |
| selftest 全 WARN | 滑块范围跨过了定义域，改范围 |
| 直方图一拖就闪 | `render()` 里调了 `Math.random()`，改确定性伪随机 |
| 柱子高度为 0 或反向 | rect 的 `y` 未取 `min(py(v), py(0))`，或宽高写成 `h*S` |
| 读数与图不一致 | 两套真相：读数另写了一份公式，没走 `render()` 的中间量 |
| 拖动手柄停在左上角 | 用了 `#ph` 却没给它 `transform`；`#ph` 只是透明热区，可见点画在 `#extra` |
| 曲线整条不见、只剩一条直线 | 把 `path` 的 `d` 串裸拼进 `innerHTML`，没包 `<path d="…">`（SVG 当成文本丢掉） |
| 拖左右没反应、只有上下在动 | 该卡该写 `onPointer` 用 `toMath(e).x`，却留着默认极角；极角只有 −π…π |
| 拖到最右仍选不到后面的格子 | 同上；`st.t` 的物理量是列号时必须自定义映射 |
| 滑块写 0、读数按 0.05 算 | 内核把值夹走却没回写；`fn` 要 `return` 修正值 |

## 性能预算

| 对象 | 上限 |
|---|---|
| 2D 曲线采样点 | ≤600 |
| 3D 面数 | ≤64（圆柱/圆锥 n=28 时 ~30 面） |
| 每次 `render()` 的 DOM 写入 | ≤2 次 `innerHTML`（主体 + 标签层，3D 固定 2 次） |
| 动画 | `requestAnimationFrame` + `dt` 钳到 0.05 |
| `prefers-reduced-motion` | 默认不自启动画 |

## 交付前最后一遍

1. 36 个 demo（31 张 2D + D1 + E1–E4）逐个跑上面三条命令。
2. 记一张表：文件名 / `node --check` / 外链数 / selftest 结果。
3. **FAIL 必须为 0**；WARN 只允许出现在退化区间。
4. 每个 demo 的 `.out` 标签与卡的"读数槽"逐字对得上。
