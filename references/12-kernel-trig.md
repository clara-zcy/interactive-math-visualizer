<!-- 载入条件：任务涉及「单位圆 / 三角函数 / Asin(ωx+φ) / 解三角形 / 辅助角」时读。其余不要读。 -->

# C07–C10 三角与解三角形

### C07 三角函数定义（单位圆）   [必修一·5.2]   P0   @12-kernel-trig
一眼看出：半径恒为 1，sin 与 cos 是两条直角边；tan 是 x=1 处的切线长
自由参数：θ（拖 P 绕原点转）；st.range=[−π,π]
滑块：无
读数槽：v1=sinθ  v2=cosθ  vr=tanθ  vi=cos²+sin²−1
残差类型：(a)
误解：以为 θ 变大 sin 就变大（在 (π/2,π) 上不成立，是减的）
坑：θ 跨 ±π 时 atan2 跳变，拖动要连续化；|cosθ|<0.08 时 tan 发散，读数显示 —
代码：
```js
function init0(){ st.t = 0.8; st.range = [-Math.PI, Math.PI]; }
function render(){
  const th = st.t, x = Math.cos(th), y = Math.sin(th);
  const ok = Math.abs(x) > 0.08, tn = ok ? y / x : NaN;
  let s = `<circle class="locus" cx="${px(0)}" cy="${py(0)}" r="${S}"/>`;
  s += `<line class="s1" x1="${px(0)}" y1="${py(0)}" x2="${px(x)}" y2="${py(y)}"/>`;
  s += `<line class="s2" x1="${px(x)}" y1="${py(0)}" x2="${px(x)}" y2="${py(y)}"/>`;
  s += `<line class="s2" x1="${px(0)}" y1="${py(0)}" x2="${px(x)}" y2="${py(0)}" opacity=".45"/>`;
  if (ok) s += `<line class="dash" x1="${px(1)}" y1="${py(0)}" x2="${px(1)}" y2="${py(tn)}"/>`;
  s += `<circle class="cdot" cx="${px(x)}" cy="${py(y)}" r="5"/>`;
  s += `<text class="lbl" x="${px(x) + 8}" y="${py(y) - 8}">P</text>`;
  $('extra').innerHTML = s;
  $('v1').textContent = nf(y, 4);
  $('v2').textContent = nf(x, 4);
  $('vr').textContent = ok ? nf(tn, 4) : '—';
  $('vi').textContent = `cos²+sin²−1 = ${nf(x * x + y * y - 1, 6)}`;
}
```
`setView(60, 60, 160, 125)`

### C08 y=A·sin(ωx+φ) 的图象   [必修一·5.6]   P0   @12-kernel-trig
一眼看出：A 拉振幅、ω 压周期、φ 只是左右平移，三者互不干扰
自由参数：无；st.range=null
滑块：A ∈[0.2,2] 步 .1 默认 1 ／ ω ∈[0.5,3] 步 .1 默认 1 ／ φ ∈[−3.1,3.1] 步 .1 默认 0
读数槽：v1=A  v2=周期 T  vr=φ  vi=T − 2π/ω 与 x=0 处 y₀ 的对照
残差类型：(a)
误解：以为改 ω 会同时改振幅；以为 φ>0 是左移（实际 y=sin(ωx+φ)，φ>0 左移 φ/ω）
坑：φ 到 ±π 附近时起点读数跳变，用 nf 归一化到 (−π,π]
代码：
```js
let A = 1, om = 1, ph = 0;
function init0(){ st.range = null; }
function render(){
  const f = x => A * Math.sin(om * x + ph), T = 2 * Math.PI / om;
  $('extra').innerHTML =
    `<path class="dash" d="M6 ${py(A)}H314 M6 ${py(-A)}H314"/>` +
    `<path class="locus" d="${curvePath(f, -0.6, 13.6, 420)}"/>` +
    `<line class="s1" x1="${px(0)}" y1="${py(0) - 7}" x2="${px(0)}" y2="${py(0) + 7}"/>` +
    `<line class="s2" x1="${px(0)}" y1="${py(-A) - 8}" x2="${px(T)}" y2="${py(-A) - 8}"/>` +
    `<line class="s2" x1="${px(T)}" y1="${py(-A) - 13}" x2="${px(T)}" y2="${py(-A) - 3}"/>` +
    `<text class="tick" x="${px(T / 2)}" y="${py(-A) - 12}" text-anchor="middle">T</text>`;
  $('v1').textContent = nf(A, 2);
  $('v2').textContent = nf(T, 3);
  $('vr').textContent = nf(ph, 2);
  $('vi').textContent = `T = 2π/ω = ${nf(T, 4)}　x=0 处 y₀ = A·sinφ = ${nf(f(0), 4)}`;
}
mkSlider('A', 0.2, 2, 0.1, 1, v => { A = v; render(); });
mkSlider('ω', 0.5, 3, 0.1, 1, v => { om = v; render(); });
mkSlider('φ', -3.1, 3.1, 0.1, 0, v => { ph = v; render(); });
```
`setView(23, 52, 26, 125)`　（横轴要放得下一个完整周期 T≤2π/0.5≈12.6）

### C09 解三角形（拖顶点验余弦/正弦定理）   [必修二·6.4]   P0   @12-kernel-trig
一眼看出：三条边、三个角都在变，但 c²−(a²+b²−2ab·cosC) 恒为 0
自由参数：C 点的位置；st.range=null（用 onPointer 覆盖）
滑块：无
读数槽：v1=a=|BC|  v2=b=|AC|  vr=∠C  vi=余弦定理残差
残差类型：(a) 边与角由同一坐标算出，残差只作实现自检
误解：以为"边长大角就大"（对边才对应大角）；以为 SSA 一定唯一
坑：三点近共线时面积→0，cosC→±1，读数要显示"退化"而不是跳到 180°
代码：
```js
const A = { x: -2, y: 0 }, B = { x: 2, y: 0 };
let Cc = { x: 0.6, y: 2.8 };
function init0(){ st.range = null; Cc = { x: 0.6, y: 2.8 }; }
function onPointer(e){
  const p = toMath(e);
  Cc = { x: Math.max(-2.4, Math.min(2.4, p.x)), y: Math.max(0.4, Math.min(4.4, p.y)) };
}
// 卡片自带的键盘支持：默认可拖但方向键无效，这里补上（Shift 细调）
fig.addEventListener('keydown', e => {
  const s = e.shiftKey ? 0.05 : 0.2;
  const d = { ArrowLeft: [-s, 0], ArrowRight: [s, 0], ArrowUp: [0, s], ArrowDown: [0, -s] }[e.key];
  if (!d) return;
  Cc = { x: Math.max(-2.4, Math.min(2.4, Cc.x + d[0])), y: Math.max(0.4, Math.min(4.4, Cc.y + d[1])) };
  render(); e.preventDefault();
});
function render(){
  const a = Math.hypot(Cc.x - B.x, Cc.y - B.y), b = Math.hypot(Cc.x - A.x, Cc.y - A.y), c = 4;
  const cosC = ((A.x - Cc.x) * (B.x - Cc.x) + (A.y - Cc.y) * (B.y - Cc.y)) / (a * b);
  const deg = Math.acos(Math.max(-1, Math.min(1, cosC))) * 180 / Math.PI;
  const area2 = Math.abs((B.x - A.x) * (Cc.y - A.y) - (B.y - A.y) * (Cc.x - A.x)) / 2;  // 面积
  $('extra').innerHTML =
    `<path class="locus" d="M${px(A.x)} ${py(A.y)}L${px(B.x)} ${py(B.y)}L${px(Cc.x)} ${py(Cc.y)}Z"/>` +
    `<circle class="cdot" cx="${px(Cc.x)}" cy="${py(Cc.y)}" r="5"/>` +
    `<text class="lbl" x="${px(A.x) + 7}" y="${py(A.y) - 7}">A</text>` +
    `<text class="lbl" x="${px(B.x) - 7}" y="${py(B.y) - 7}" text-anchor="end">B</text>` +
    `<text class="lbl" x="${px(Cc.x) + 8}" y="${py(Cc.y) - 8}">C</text>`;
  $('v1').textContent = nf(a); $('v2').textContent = nf(b);
  $('vr').textContent = area2 < 0.02 ? '退化' : nf(deg, 1) + '°';
  $('vi').textContent = `c² − (a²+b²−2ab·cosC) = ${nf(16 - (a * a + b * b - 2 * a * b * cosC), 6)}`;
}
```
`setView(38, 38, 160, 195)`

### C10 辅助角公式   [必修一·5.5]   P0   @12-kernel-trig
一眼看出：a·sinx + b·cosx 的振幅是 √(a²+b²)，比你以为的 a+b 小一截
自由参数：x = 曲线上动点的横坐标；st.range=[−π,π]
滑块：a ∈[0.2,3] 步 .1 默认 1.2 ／ b ∈[0.2,3] 步 .1 默认 0.8
读数槽：v1=a  v2=b  vr=√(a²+b²)  vi=对照量 √(a²+b²) − (a+b)
残差类型：无（改用对照量直接展示"你以为的"与"真实"的差）
误解：以为振幅是 a+b；以为 a=b 时振幅是 2a
坑：φ=atan2(b,a) 跨 ±π 时读数跳变；a=b 时 φ 恒为 π/4
代码：
```js
let a = 1.2, b = 0.8;
const fa = x => a * Math.sin(x) + b * Math.cos(x);
function init0(){ st.t = 0.6; st.range = [-Math.PI, Math.PI]; }
function onPointer(e){ st.t = Math.max(-Math.PI, Math.min(Math.PI, toMath(e).x)); }
function render(){
  const x = st.t, rr = Math.hypot(a, b);
  $('extra').innerHTML =
    `<path class="locus" d="${curvePath(fa, -6.4, 6.4, 320)}"/>` +
    `<path class="dash" d="M6 ${py(rr)}H314M6 ${py(-rr)}H314"/>` +
    `<line class="s1" x1="${px(x)}" y1="${py(0)}" x2="${px(x)}" y2="${py(fa(x))}"/>` +
    `<circle class="cdot" cx="${px(x)}" cy="${py(0)}" r="3"/>` +
    `<circle class="cdot" cx="${px(x)}" cy="${py(fa(x))}" r="5"/>`;
  $('v1').textContent = nf(a, 2);
  $('v2').textContent = nf(b, 2);
  $('vr').textContent = nf(rr, 4);
  $('vi').textContent = `√(a²+b²) − (a+b) = ${nf(rr - (a + b), 4)}　（你以为的振幅 a+b 偏大了这么多）`;
}
mkSlider('a', 0.2, 3, 0.1, 1.2, v => { a = v; render(); });
mkSlider('b', 0.2, 3, 0.1, 0.8, v => { b = v; render(); });
```
`setView(30, 30, 160, 125)`

## 变体

- **和角公式的几何**：C07 叠两个角 α、β，画 α+β 的终边，读数给 sin(α+β) 与 sinαcosβ+cosαsinβ 的差（恒 0）。
- **SSA 两解**：滑块给 a、b、A，画 0/1/2 个三角形，读数给解的个数与两个 B 值。
- **五点法对照**：C08 在 [0,T] 上标五个关键点，读数给第 k 个关键点的横坐标 kT/4 − φ/ω。
