<!-- 载入条件：任务涉及「等差 / 等比 / 导数 / 定积分 / 单调性」时读。其余不要读。 -->

# C17–C21 数列与导数

### C17 等比数列的项与和   [选必二·4.3]   P0   @14-kernel-calc-seq
一眼看出：q 稍大于 1，前 n 项和就爆得比项快得多
自由参数：无；st.range=null
滑块：q ∈[0.6,1.3] 步 .05 默认 1.15（a₁=0.8，N=8）
读数槽：v1=a₅  v2=S₈（累加得到） vr=公式 S₈  vi=两者之差
残差类型：(b) 累加与公式是两条路径，差值应 = 0（数值级 1e-15）
误解：以为 q<1 时和会发散；以为 S₈ 近似等于 a₈
坑：q→1 时公式分母为 0，必须走 a₁·N 分支；q 上限压到 1.3，柱子才留在画布内。红线是 S₈，它冲出上边界正是"和比项爆得快"的样子——别当 bug，想压进画面就把 `setView` 的 SY 从 22 降到 13
代码：
```js
const a1 = 0.8, N = 8;
let q = 1.15;
function init0(){ st.range = null; }
function render(){
  let bars = '', S = 0;
  for (let n = 1; n <= N; n++){
    const an = a1 * Math.pow(q, n - 1); S += an;
    bars += `<rect x="${px(n) - 9}" y="${py(an)}" width="18" height="${py(0) - py(an)}"
              rx="2" fill="var(--c1)" opacity=".28" stroke="var(--c1)" stroke-width="1"/>`;
    bars += `<circle class="cdot" cx="${px(n)}" cy="${py(an)}" r="3.2"/>`;
    bars += `<text class="tick" x="${px(n)}" y="${py(0) + 12}" text-anchor="middle">${n}</text>`;
  }
  const sn = Math.abs(q - 1) < 1e-9 ? a1 * N : a1 * (1 - Math.pow(q, N)) / (1 - q);
  bars += `<path class="s2" d="M${px(1)} ${py(a1)}L${px(N)} ${py(S)}"/>`;
  bars += `<text class="tick" x="${px(N) + 5}" y="${Math.max(14, py(S))}">S₈</text>`;   // 线冲出画布时标签贴顶
  $('extra').innerHTML = bars;
  $('v1').textContent = nf(a1 * Math.pow(q, 4), 3);
  $('v2').textContent = nf(S, 3);
  $('vr').textContent = nf(sn, 3);
  $('vi').textContent = `累加 − 公式 = ${nf(S - sn, 9)}`;
}
mkSlider('q', 0.6, 1.3, 0.05, 1.15, v => { q = v; render(); });
```
`setView(30, 22, 30, 225)`

### C18 等差数列（中项与倒序相加）   [选必二·4.2]   P0   @14-kernel-calc-seq
一眼看出：每一项都落在一条直线上；中项恒等于左右两项的平均；S₈ = 8 × 首末平均
自由参数：光标所在项 n（吸附整数 1–8）；st.range=[1,8]
滑块：d ∈[−0.4,0.4] 步 .02 默认 0.2（a₁=0.8）
读数槽：v1=a₅  v2=(a₄+a₆)/2  vr=S₈  vi=S₈ − 4(a₁+a₈)
残差类型：(a)
误解：以为公差变了中项会离开中点；以为 S₈ 只能逐项硬加
坑：d<0 时柱子在轴下方，rect 的 y 要取 min(py(v), py(0))，否则高度为负、整根柱消失
代码：
```js
const a1 = 0.8;
let d = 0.2;
const an = n => a1 + (n - 1) * d;
function init0(){ st.t = 5; st.range = [1, 8]; st.kb = 1; }   // t 是项号，方向键按 1 走
function onPointer(e){ st.t = Math.max(1, Math.min(8, toMath(e).x)); }   // 跟横向光标，别用默认极角
function render(){
  const n0 = Math.round(st.t);
  let s = '', S = 0;
  for (let n = 1; n <= 8; n++){
    const v = an(n); S += v;
    const y = Math.min(py(v), py(0)), hh = Math.abs(py(v) - py(0));
    s += `<rect x="${px(n) - 9}" y="${y}" width="18" height="${hh}" rx="2"
            fill="var(--c1)" opacity="${n === n0 ? .42 : .22}" stroke="var(--c1)" stroke-width="1"/>`;
    s += `<text class="tick" x="${px(n)}" y="${py(v) - 5}" text-anchor="middle">${nf(v, 2)}</text>`;
  }
  s += `<line class="locus" x1="${px(1)}" y1="${py(an(1))}" x2="${px(8)}" y2="${py(an(8))}"/>`;
  s += `<path class="s2" d="M${px(4)} ${py(an(4))}L${px(6)} ${py(an(6))}"/>`;
  s += `<circle class="cdot" cx="${px(5)}" cy="${py(an(5))}" r="5"/>`;
  $('extra').innerHTML = s;
  $('v1').textContent = nf(an(5), 3);
  $('v2').textContent = nf((an(4) + an(6)) / 2, 3);
  $('vr').textContent = nf(S, 3);
  $('vi').textContent = `S₈ − 4(a₁+a₈) = ${nf(S - 4 * (an(1) + an(8)), 9)}`;
}
mkSlider('d', -0.4, 0.4, 0.02, 0.2, v => { d = v; render(); });
```
`setView(33, 26, 40, 170)`　（第 8 根柱在 x=304，再宽就被右边缘切掉）

### C19 导数：切线扫过曲线   [选必二·5.1]   P0   @14-kernel-calc-seq
一眼看出：切点一动，斜率随之变；f′(a)=0 处恰好是极值
自由参数：切点横坐标 a；st.range=[−2.2,2.2]
滑块：无
读数槽：v1=f(a)  v2=f′(a)  vr=单调性  vi=差商 − f′(a)
残差类型：(b) 数值逼近，误差 O(h)，h=1e-4
误解：以为 f 值大就是 f′ 大；以为极值点处 f=0
坑：h 取 1e-4 时残差约 1e-4 量级，不要要求它为 0；a 到端点时切线超出画布属正常（画布会裁）
代码：
```js
const f = x => x * x * x / 3 - x, df = x => x * x - 1;
function init0(){ st.t = 1.6; st.range = [-2.2, 2.2]; }
function onPointer(e){ st.t = Math.max(-2.2, Math.min(2.2, toMath(e).x)); }
function render(){
  const a = st.t, y0 = f(a), k = df(a), R = 2.3;
  $('extra').innerHTML =
    `<path class="locus" d="${curvePath(f, -R, R, 260)}"/>` +
    `<line class="s1" x1="${px(a - R)}" y1="${py(y0 - k * R)}" x2="${px(a + R)}" y2="${py(y0 + k * R)}"/>` +
    `<circle class="cdot" cx="${px(a)}" cy="${py(y0)}" r="5"/>`;
  $('v1').textContent = nf(y0);
  $('v2').textContent = nf(k);
  $('vr').textContent = Math.abs(k) < 5e-3 ? '极值点' : (k > 0 ? '递增' : '递减');
  $('vi').textContent = `差商 = ${nf((f(a + 1e-4) - f(a)) / 1e-4, 5)}，与 f′(a) 差 ${nf((f(a + 1e-4) - f(a)) / 1e-4 - k, 5)}`;
}
```
`setView(40, 40, 160, 130)`

### C20 定积分：黎曼和逼近   [选必二·5.6]   P0   @14-kernel-calc-seq
一眼看出：n 越大，一排矩形越贴曲边梯形；Sₙ 单调逼近 8/3
自由参数：无；st.range=null
滑块：n ∈[1,60] 步 1 默认 8
读数槽：v1=Sₙ  v2=8/3  vr=百分比  vi=Sₙ − 8/3
残差类型：(b) 数值逼近，误差 O(1/n)
误解：以为矩形永远在曲线下方（右端点和可能在上方）
坑：柱宽必须用 `px(x+h) − px(x)`、柱高用 `py(0) − py(y)`；用 `h*S` 在 SY≠S 时会错
代码：
```js
const fq = x => x * x, L = 0, R = 2, EX = 8 / 3;
let n = 8;
function init0(){ st.range = null; }
function render(){
  const hh = (R - L) / n; let S = 0, bars = '';
  for (let i = 0; i < n; i++){
    const x = L + i * hh, y = fq(x + hh); S += y * hh;
    bars += `<rect x="${px(x)}" y="${py(y)}" width="${px(x + hh) - px(x)}" height="${py(0) - py(y)}"
              fill="var(--c1)" opacity=".16" stroke="var(--c1)" stroke-width=".7"/>`;
  }
  $('extra').innerHTML = bars + `<path class="locus" d="${curvePath(fq, L, R, 200)}"/>`;
  $('v1').textContent = nf(S, 4);
  $('v2').textContent = nf(EX, 4);
  $('vr').textContent = nf(S / EX * 100, 2) + '%';
  $('vi').textContent = `Sₙ − 8/3 = ${nf(S - EX, 4)}（n = ${n}，误差 O(1/n)）`;
}
mkSlider('n', 1, 60, 1, 8, v => { n = v; render(); });
```
`setView(100, 50, 70, 225)`　（S=100 让 [0,2] 占满画布宽度，SY 保持 50 才不压扁曲线）

### C21 f 与 f′ 双图联动   [选必二·5.3]   P0   @14-kernel-calc-seq
一眼看出：上方 f 的切线斜率 = 下方 f′ 的纵坐标；f′=0 处 f 取极值
自由参数：a（一条竖虚线贯穿上下两图，同一个 x）；st.range=[−2,2]
滑块：无
读数槽：v1=f(a)  v2=f′(a)  vr=单调性  vi=差商 − f′(a)
残差类型：(b) 数值逼近，误差 O(h)，h=1e-4
误解：以为 f 值大就是 f′ 大（"高度"≠"增速"）
坑：上下两图必须共用同一个 px()，竖虚线对到像素；下半图用局部 py2 且**必须画 y=0 的基准线**；f 与 f′ 必须换色（f 绿、f′ 红），同色会被看成一条曲线，否则"斜率=纵坐标"无从读起。上半图 SY 取 26，让 f 的值域只占 45–115，别压到下半图
代码：
```js
const ff = x => x * x * x / 3 - x, df = x => x * x - 1;
const py2 = v => 214 - 30 * v;
function init0(){ st.t = 1.4; st.range = [-2, 2]; hideGrid(); }   // 网格带的是上图刻度，会污染下半图
function onPointer(e){ st.t = Math.max(-2, Math.min(2, toMath(e).x)); }
function render(){
  const a = st.t, y = ff(a), k = df(a);
  let s = '';
  for (let i = -2; i <= 2; i++)      // 只画竖网格：两图共用 px，横向才对得齐
    s += `<line x1="${px(i)}" y1="10" x2="${px(i)}" y2="240" stroke="var(--line)"/>` +
         `<text class="tick" x="${px(i)}" y="246" text-anchor="middle">${i}</text>`;
  s += `<path class="locus" d="${curvePath(ff, -2.2, 2.2, 240)}"/>`;
  s += `<line class="dash" x1="${px(a)}" y1="8" x2="${px(a)}" y2="244"/>`;
  s += `<line class="s1" x1="${px(a - 1.4)}" y1="${py(y - k * 1.4)}" x2="${px(a + 1.4)}" y2="${py(y + k * 1.4)}"/>`;
  let d2 = '';
  for (let i = 0; i <= 240; i++){
    const x = -2.2 + 4.4 * i / 240;
    d2 += (i ? 'L' : 'M') + px(x).toFixed(2) + ' ' + py2(df(x)).toFixed(2);
  }
  s += `<line class="dash" x1="6" y1="${py2(0)}" x2="314" y2="${py2(0)}"/>`;   // f′ 的零轴，否则"斜率=纵坐标"没有基准
  s += `<path class="s2" d="${d2}" opacity=".85"/>`;      // f′ 用红：与 v2=f′(a) 同色，别和上面的 f 混成一条
  s += `<circle class="cdot" cx="${px(a)}" cy="${py(y)}" r="5"/>`;
  s += `<circle cx="${px(a)}" cy="${py2(k)}" r="4" fill="var(--c2)"/>`;
  s += `<text class="lbl" x="10" y="20">f</text><text class="lbl" x="10" y="150">f′</text>`;
  $('extra').innerHTML = s;
  $('v1').textContent = nf(y); $('v2').textContent = nf(k);
  $('vr').textContent = Math.abs(k) < 5e-3 ? '极值' : (k > 0 ? '递增' : '递减');
  $('vi').textContent = `差商 − f′(a) = ${nf((ff(a + 1e-4) - ff(a)) / 1e-4 - k, 5)}（O(h)）`;
}
```
`setView(38, 26, 160, 80)`　（SY 26 把 f 压在 y=45–115，给下半图留出 124–244，两张图不再交叠）

## 变体

- **极值扫描**：C19 上加一条水平线 `y=m`，滑块 m，读数给交点个数。
- **错位相减**：C17 上加一排错位 1 格的柱，读数给两排之和。
- **二阶导**：C21 再加一条 py3 画 f″，读数给 f″ 的符号与凹凸性。
