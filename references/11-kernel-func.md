<!-- 载入条件：任务涉及「二次函数 / 指对 / 零点二分 / 图象变换 / 基本不等式 / 集合」时读。其余不要读。 -->

# C01–C06 函数与集合

### C01 一元二次函数与不等式   [必修一·2.3]   P0   @11-kernel-func
一眼看出：抛物线与 x 轴的交点一动，绿色解集区间跟着翻转；Δ 的符号决定有没有交点
自由参数：无；st.range=null
滑块：a ∈[−2,2] 步 .05 默认 1 ／ h ∈[−4,4] 步 .1 默认 0 ／ k ∈[−4,3] 步 .1 默认 −1
读数槽：v1=顶点(h,k)  v2=Δ=−4ak  vr=两根  vi=解集（f>0 的部分）
残差类型：无（解集直接由符号判定，不设残差）
误解：以为 a>0 就必有两个根；以为 Δ<0 时不等式无解（a>0 时是全体实数）
坑：a 归零要夹到 ±0.05，否则退化成一次函数、求根公式除零；夹完要把修正值返回给滑块
代码：
```js
let a = 1, h = 0, kk = -1;
function init0(){ st.range = null; }
function render(){
  const f = x => a * (x - h) ** 2 + kk;
  const disc = -4 * a * kk, rr = disc > 0 ? Math.sqrt(disc) / (2 * Math.abs(a)) : 0;
  const x1 = h - rr, x2 = h + rr;
  let s = `<path class="locus" d="${curvePath(f, -6.4, 6.4, 300)}"/>`;
  s += `<line class="dash" x1="${px(h)}" y1="8" x2="${px(h)}" y2="242"/>`;
  s += `<circle class="cdot" cx="${px(h)}" cy="${py(kk)}" r="4.2"/>`;
  if (disc > 0){
    s += `<circle class="dot" cx="${px(x1)}" cy="${py(0)}" r="3.6"/>`;
    s += `<circle class="dot" cx="${px(x2)}" cy="${py(0)}" r="3.6"/>`;
    for (const [l, r] of (a > 0 ? [[-6.4, x1], [x2, 6.4]] : [[x1, x2]]))
      s += `<line x1="${px(l)}" y1="${py(0)}" x2="${px(r)}" y2="${py(0)}"
             stroke="var(--c3)" stroke-width="5" opacity=".4" stroke-linecap="round"/>`;
  }
  $('extra').innerHTML = s;
  $('v1').textContent = `(${nf(h, 1)}, ${nf(kk, 1)})`;
  $('v2').textContent = nf(disc, 2);
  $('vr').textContent = disc > 0 ? `${nf(x1, 2)} / ${nf(x2, 2)}` : disc === 0 ? nf(h, 2) : '无实根';
  // Δ=0 时 f 恒非正（a<0）→ 解集是空集，别写成 x≠h
  const sol = disc > 0 ? (a > 0 ? `x < ${nf(x1, 2)} 或 x > ${nf(x2, 2)}` : `${nf(x1, 2)} < x < ${nf(x2, 2)}`)
    : disc === 0 ? (a > 0 ? `x ≠ ${nf(h, 2)}` : '空集')
    : (a > 0 ? '全体实数' : '空集');
  $('vi').textContent = `解集 f>0：${sol}`;
}
mkSlider('a', -2, 2, 0.05, 1, v => {
  a = Math.abs(v) < 0.05 ? (v < 0 ? -0.05 : 0.05) : v; render(); return a;
});
mkSlider('h', -4, 4, 0.1, 0, v => { h = v; render(); });
mkSlider('k', -4, 3, 0.1, -1, v => { kk = v; render(); });
```
`setView(26, 26, 160, 150)`

### C02 指数函数与对数函数   [必修一·4.2]   P0   @11-kernel-func
一眼看出：两条曲线关于 y=x 互反；a 跨过 1，两者同时由减变增
自由参数：无；st.range=null
滑块：a ∈[0.3,3] 步 .05 默认 2
读数槽：v1=a¹  v2=log_a a  vr=单调性  vi=互反残差 log_a(a^1.5)−1.5
残差类型：(a)
误解：以为 a<1 时对数还是增函数；以为两条曲线会相交（只在 y=x 上有交点）
坑：a=1 时 log 无定义（底不能为 1），滑块落到 1 要跳到 0.95 / 1.05；a 接近 1 时曲线会陡到出界，采样区已限在 [−2.6,3.4]
代码：
```js
let a = 2;
function init0(){ st.range = null; }
function render(){
  const f = x => Math.pow(a, x), g = x => Math.log(x) / Math.log(a);
  $('extra').innerHTML =
    `<path class="dash" d="M${px(-2.4)} ${py(-2.4)}L${px(3.2)} ${py(3.2)}"/>` +
    `<path class="locus" d="${curvePath(f, -2.6, 2.3, 200)}"/>` +
    `<path class="s1" d="${curvePath(g, 0.02, 3.4, 200)}"/>`;
  $('v1').textContent = nf(f(1), 3);
  $('v2').textContent = nf(g(a), 4);
  $('vr').textContent = a > 1 ? 'a>1：都在增' : '0<a<1：都在减';
  $('vi').textContent = `互反残差 log_a(a^1.5) − 1.5 = ${nf(g(f(1.5)) - 1.5, 6)}`;
}
mkSlider('a', 0.3, 3, 0.05, 2, v => {
  // 底不能为 1：越过时跳到相邻格点 0.95 / 1.05（都在步长格点上，标签才不会和模型打架）
  a = Math.abs(v - 1) < 1e-9 ? (v < 1 ? 0.95 : 1.05) : v; render(); return a;
});
```
`setView(46, 46, 190, 210)`

### C03 函数零点与二分法   [必修一·4.5]   P0   @11-kernel-func
一眼看出：区间每折一次宽度减半，中点无限逼近 √2
自由参数：无；st.range=null
滑块：n ∈[0,12] 步 1 默认 6
读数槽：v1=当前区间  v2=中点  vr=区间长  vi=f(m) 与误差界 2⁻ⁿ
残差类型：(b) 数值逼近——残差不必为 0，要连同误差界一起读
误解：以为折 6 次就"等于"√2（实际只是区间长度 1/64）
坑：n 大时区间窄到 <2px，rect 要设 min-width 才看得见
代码：
```js
const fz = x => x * x - 2;
let n = 6;
function init0(){ st.range = null; }
function render(){
  let lo = 1, hi = 2, m = 1.5;
  for (let i = 0; i < n; i++){ m = (lo + hi) / 2; if (fz(m) > 0) hi = m; else lo = m; }
  m = (lo + hi) / 2;
  const y0 = py(0);
  $('extra').innerHTML =
    `<path class="locus" d="${curvePath(fz, 0.86, 2.06, 200)}"/>` +
    `<rect x="${px(lo)}" y="${y0 - 5}" width="${Math.max(1.5, px(hi) - px(lo))}" height="10"
       rx="2" fill="var(--c1)" opacity=".35"/>` +
    `<line class="dash" x1="${px(m)}" y1="10" x2="${px(m)}" y2="240"/>` +
    `<circle class="cdot" cx="${px(m)}" cy="${py(fz(m))}" r="4"/>`;
  $('v1').textContent = `[${nf(lo, 5)}, ${nf(hi, 5)}]`;
  $('v2').textContent = nf(m, 6);
  $('vr').textContent = nf(hi - lo, 6);
  $('vi').textContent = `f(m) = ${nf(fz(m), 6)}　误差界 2⁻ⁿ = ${nf(hi - lo, 6)}　（√2 ≈ 1.414214）`;
}
mkSlider('n', 0, 12, 1, 6, v => { n = v; render(); });
```
`setView(200, 55, -140, 190)`　（OX 为负：把 [1,2] 横向放大到 200px/单位）

### C04 函数图象变换（含 |x| 与 |f|）   [必修一·3.2]   P0   @11-kernel-func
一眼看出：g(x)=c·f(|x|−m) 关于 y 轴对称——右半支被镜像复制到左边，原左半支被顶掉
自由参数：k = 竖直标尺位置（只动标尺与读数，曲线不动）；st.range=[−3,3]
滑块：m ∈[−2,2] 步 .1 默认 0（左右平移）／c ∈[0.5,2] 步 .1 默认 1（纵向伸缩）
读数槽：v1=g(k)  v2=g(−k)  vr=g(k)−g(−k)  vi=实现残差 g(k) − c·f(|k|−m)
残差类型：(a) 只验实现；对称性本身不可由残差"证明"
误解：以为 y=f(|x|) 是"剪掉 x<0 的部分"，实际是"右半支镜像复制"
坑：k 过 0 时两支重合，读数瞬间相等；m≠0 时对称轴仍在 x=0 而非 x=m，必须画折点
代码：
```js
let m = 0, c = 1;
const f = x => x * x * x / 3 - x;
const g = x => c * f(Math.abs(x) - m);
function init0(){ st.t = 1.2; st.range = [-3, 3]; }
function onPointer(e){ st.t = Math.max(-3, Math.min(3, toMath(e).x)); }
function render(){
  const k = st.t;
  $('extra').innerHTML =
    `<path class="dash" d="${curvePath(x => c * f(x - m), -3.4, 3.4, 200)}"/>` +
    `<path class="locus" d="${curvePath(g, -3.4, 3.4, 300)}"/>` +
    `<line class="dash" x1="${px(0)}" y1="8" x2="${px(0)}" y2="242"/>` +
    `<line class="s1" x1="${px(k)}" y1="8" x2="${px(k)}" y2="242" opacity=".7"/>` +
    `<circle class="cdot" cx="${px(k)}" cy="${py(g(k))}" r="5"/>` +
    `<circle class="cdot" cx="${px(-k)}" cy="${py(g(-k))}" r="5"/>`;
  $('v1').textContent = nf(g(k));
  $('v2').textContent = nf(g(-k));
  $('vr').textContent = nf(g(k) - g(-k), 6);
  $('vi').textContent = `实现残差 = ${nf(g(k) - c * f(Math.abs(k) - m), 6)}　（虚线是没取 |x| 的原曲线）`;
}
mkSlider('m', -2, 2, 0.1, 0, v => { m = v; render(); });
mkSlider('c', 0.5, 2, 0.1, 1, v => { c = v; render(); });
```
`setView(38, 30, 160, 125)`

### C05 基本不等式   [必修一·2.2]   P0   @11-kernel-func
一眼看出：半圆上的高 √(ab) 永远不超过半径 1，等号只在 a=b 时成立
自由参数：无；st.range=null
滑块：a ∈[0.1,1.9] 步 .02 默认 0.6（a+b=2）
读数槽：v1=√(ab)  v2=(a+b)/2=1  vr=比值  vi=√(ab) − (a+b)/2（≤0）
残差类型：无（用对照量直接展示不等号的"松紧"）
误解：以为 a、b 差得越大和越大；以为等号在 a≠b 也能取到
坑：a→0 时高→0，点贴到直径上，需设最小可见高度；半圆弧是 `<path d="…">`，不能把 d 串裸拼进 innerHTML（SVG 会当成文本，整条弧消失）
代码：
```js
let a = 0.6;
function init0(){ st.range = null; }
function render(){
  const b = 2 - a, hh = Math.sqrt(a * b);
  let arc = `M${px(0)} ${py(0)}`;
  for (let i = 0; i <= 120; i++){
    const th = Math.PI - Math.PI * i / 120;
    arc += 'L' + px(1 + Math.cos(th)).toFixed(2) + ' ' + py(Math.sin(th)).toFixed(2);
  }
  // 弧线必须包在 <path d="…"> 里；直接拼裸 d 字符串进 innerHTML 只会变成一段文本
  $('extra').innerHTML = `<path class="locus" d="${arc}"/>` +
    `<line class="s1" x1="${px(0)}" y1="${py(0)}" x2="${px(2)}" y2="${py(0)}"/>` +
    `<line class="s2" x1="${px(a)}" y1="${py(0)}" x2="${px(a)}" y2="${py(hh)}"/>` +
    `<line class="dash" x1="${px(0)}" y1="${py(1)}" x2="${px(2)}" y2="${py(1)}"/>` +
    `<circle class="cdot" cx="${px(a)}" cy="${py(hh)}" r="4"/>` +
    `<circle class="cdot" cx="${px(1)}" cy="${py(1)}" r="4"/>`;
  $('v1').textContent = nf(hh, 4);
  $('v2').textContent = nf((a + b) / 2, 4);
  $('vr').textContent = nf(hh / ((a + b) / 2), 4);
  $('vi').textContent = `√(ab) − (a+b)/2 = ${nf(hh - 1, 6)}（≤0，a=b=1 时取等）`;
}
mkSlider('a', 0.1, 1.9, 0.02, 0.6, v => { a = v; render(); });
```
`setView(80, 80, 40, 190)`

### C06 集合：Venn 图   [必修一·1.3]   P0   @11-kernel-func
一眼看出：交集每多一个，并集就少一个——容斥公式 |A∪B|=|A|+|B|−|A∩B| 当场成立
自由参数：无；st.range=null
滑块：|A∩B| ∈[0,9] 步 1 默认 4（|A|=12, |B|=9）
读数槽：v1=|A∪B|  v2=|A∩B|  vr=两个差集  vi=容斥残差
残差类型：(a)
误解：以为 |A∪B| 总是 |A|+|B|
坑：交集为 0 时两圆相切、中区只剩一个点，数字仍要写 0 而不是留空；中区最宽 62px，两位数必须缩字号
代码：
```js
const nA = 12, nB = 9;
let inter = 4;
function init0(){ st.range = null; hideGrid(); }
function render(){
  const cy = 125, r = 76, d = inter;
  // 两圆必须真的靠近/分开：交集 d 个 → 重叠宽度 w；d=0 相切，d=9 重叠最宽
  const w = 62 * d / 9, D = 2 * r - w, ax = 160 - D / 2, bx = 160 + D / 2;
  $('extra').innerHTML =
    `<circle cx="${ax}" cy="${cy}" r="${r}" fill="var(--c1)" opacity=".13" stroke="var(--c1)" stroke-width="1.6"/>` +
    `<circle cx="${bx}" cy="${cy}" r="${r}" fill="var(--c2)" opacity=".13" stroke="var(--c2)" stroke-width="1.6"/>` +
    `<text class="lbl" x="66" y="${cy - r - 8}">A</text>` +
    `<text class="lbl" x="242" y="${cy - r - 8}">B</text>` +
    `<text class="lbl" x="84" y="${cy + 5}" text-anchor="middle">${nA - d}</text>` +
    `<text class="lbl" x="160" y="${cy + 5}" text-anchor="middle">${d}</text>` +
    `<text class="lbl" x="236" y="${cy + 5}" text-anchor="middle">${nB - d}</text>`;
  $('v1').textContent = nA + nB - d;
  $('v2').textContent = d;
  $('vr').textContent = `${nA - d} / ${nB - d}`;
  $('vi').textContent = `|A∪B| = ${nA} + ${nB} − ${d} = ${nA + nB - d}`;
}
mkSlider('|A∩B|', 0, 9, 1, 4, v => { inter = v; render(); });
```

## 变体（≤10 行，不单独成卡）

- **幂函数 / 对勾函数 y=x+a/x**：由 C02 换 `f`，滑块 a，读数给 `min=2√a`。
- **增长速度对比**：由 C02 叠三条曲线 `2^x / x² / log₂x`，读数给同一点处的函数值之比。
- **|f(x)| 翻折**：由 C04 把 `g` 改成 `Math.abs(f(x))`，读数给 g(k) 与 f(k) 的差（负半轴翻正）。
