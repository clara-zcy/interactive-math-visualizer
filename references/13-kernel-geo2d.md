<!-- 载入条件：任务涉及「向量 / 复数 / 直线与圆 / 圆锥曲线」时读。其余不要读。 -->

# C11–C16 向量·复数·解几

### C11 平面向量：数量积与投影   [必修二·6.2]   P0   @13-kernel-geo2d
一眼看出：投影点在 v 上滑动，但 "u−proj" 永远垂直于 v
自由参数：无；st.range=null
滑块：λ ∈[0,1.4] 步 .05 默认 1（u 的长度倍数）
读数槽：v1=u·v  v2=投影长  vr=λ  vi=(u−proj)·v
残差类型：(a)
误解：以为 u·v 等于两条长度的积（还要乘夹角余弦）
坑：λ=0 时 u 退化为零向量，投影点与原点重合，垂线长度 0，视觉上像"没画"
代码：
```js
const u = { x: 3, y: 1 }, v = { x: 1, y: 3 };
let lam = 1;
function init0(){ st.range = null; }
function render(){
  const U = { x: u.x * lam, y: u.y * lam };
  const tv = (U.x * v.x + U.y * v.y) / (v.x * v.x + v.y * v.y);
  const P = { x: tv * v.x, y: tv * v.y };
  $('extra').innerHTML =
    `<line class="dash" x1="${px(0)}" y1="${py(0)}" x2="${px(v.x)}" y2="${py(v.y)}"/>` +
    `<line class="s1" x1="${px(0)}" y1="${py(0)}" x2="${px(U.x)}" y2="${py(U.y)}"/>` +
    `<line class="s1" x1="${px(0)}" y1="${py(0)}" x2="${px(P.x)}" y2="${py(P.y)}" opacity=".55"/>` +
    `<line class="s2" x1="${px(U.x)}" y1="${py(U.y)}" x2="${px(P.x)}" y2="${py(P.y)}"/>` +
    `<circle class="cdot" cx="${px(P.x)}" cy="${py(P.y)}" r="4"/>`;
  $('v1').textContent = nf(U.x * v.x + U.y * v.y);
  $('v2').textContent = nf(tv * Math.hypot(v.x, v.y));
  $('vr').textContent = nf(lam, 2);
  $('vi').textContent = `垂线残差 (u−proj)·v = ${nf((U.x - P.x) * v.x + (U.y - P.y) * v.y, 6)}`;
}
mkSlider('λ', 0, 1.4, 0.05, 1, v => { lam = v; render(); });
```
`setView(40, 40, 70, 195)`

### C12 复数乘法 = 旋转 + 伸缩   [必修二·7.2]   P0   @13-kernel-geo2d
一眼看出：z 乘上 w，长度变成 |z|·|w|，辐角加上 arg w——两件事同时发生
自由参数：w 的辐角（拖 w 绕原点转，|w| 固定 1.2）；st.range=[−π,π]
滑块：无
读数槽：v1=|z|  v2=|zw|  vr=arg w  vi=|zw|−|z||w| 与 arg(zw)−argz−argw
残差类型：(a)
误解：以为复数相乘只改长度；以为 arg(zw)=argz·argw
坑：辐角差跨 ±π 时要取模到 (−π,π]，否则残差显示 ±2π
代码：
```js
const z = { x: 1.6, y: 0.9 }, RW = 1.2;
function init0(){ st.t = 1.0; st.range = [-Math.PI, Math.PI]; ANGLE_C = { x: 0, y: 0 }; }
function render(){
  const w = { x: RW * Math.cos(st.t), y: RW * Math.sin(st.t) };
  const mm = { x: z.x * w.x - z.y * w.y, y: z.x * w.y + z.y * w.x };
  const az = Math.hypot(z.x, z.y), am = Math.hypot(mm.x, mm.y);
  const raw = Math.atan2(mm.y, mm.x) - Math.atan2(z.y, z.x) - st.t;
  const dAng = Math.atan2(Math.sin(raw), Math.cos(raw));
  $('extra').innerHTML =
    `<line class="s1" x1="${px(0)}" y1="${py(0)}" x2="${px(z.x)}" y2="${py(z.y)}"/>` +
    `<line class="s2" x1="${px(0)}" y1="${py(0)}" x2="${px(mm.x)}" y2="${py(mm.y)}"/>` +
    `<line class="dash" x1="${px(0)}" y1="${py(0)}" x2="${px(w.x)}" y2="${py(w.y)}"/>` +
    `<circle class="cdot" cx="${px(mm.x)}" cy="${py(mm.y)}" r="5"/>` +
    `<text class="lbl" x="${px(z.x) + 8}" y="${py(z.y) - 6}">z</text>` +
    `<text class="lbl" x="${px(w.x) + 8}" y="${py(w.y) - 6}">w</text>` +
    `<text class="lbl" x="${px(mm.x) + 8}" y="${py(mm.y) - 6}">zw</text>`;
  $('v1').textContent = nf(az);
  $('v2').textContent = nf(am, 4);
  $('vr').textContent = nf(st.t * 180 / Math.PI, 1) + '°';
  $('vi').textContent = `|zw|−|z||w| = ${nf(am - az * RW, 6)}　arg 残差 = ${nf(dAng, 6)}`;
}
```
`setView(60, 60, 110, 190)`

### C13 直线与圆的位置关系   [选必一·2.5]   P0   @13-kernel-geo2d
一眼看出：d 与 r 的大小关系一变，交点从 2 个变成 1 个再变成 0 个
自由参数：无；st.range=null
滑块：k ∈[0,3] 步 .05 默认 1（直线 y=kx−1.5）
读数槽：v1=d  v2=r=1.5  vr=位置关系  vi=d−r 与弦长
残差类型：无（d 与 r 都是可直接读的量）
误解：以为"看起来碰到"就是相切；以为 d<r 时弦长随 k 线性变
坑：k=0 时直线水平，垂足公式仍要正确；d→r 时弦长→0，视觉上像消失
代码：
```js
const O = { x: 2, y: 0.5 }, R = 1.5, B0 = -1.5;
let kk = 1;
function init0(){ st.range = null; }
function render(){
  const d = Math.abs(kk * O.x - O.y + B0) / Math.hypot(kk, 1);
  const chord = d < R ? 2 * Math.sqrt(R * R - d * d) : 0;
  const foot = { x: (O.x + kk * (O.y - B0)) / (kk * kk + 1),
                 y: (kk * O.x + kk * kk * O.y + B0) / (kk * kk + 1) };  // 常数项 +B0，不是 −k·B0
  $('extra').innerHTML =
    `<circle class="locus" cx="${px(O.x)}" cy="${py(O.y)}" r="${R * S}"/>` +
    `<path class="s1" d="M${px(-2)} ${py(-2 * kk + B0)}L${px(5)} ${py(5 * kk + B0)}"/>` +
    `<line class="dash" x1="${px(O.x)}" y1="${py(O.y)}" x2="${px(foot.x)}" y2="${py(foot.y)}"/>` +
    `<circle class="cdot" cx="${px(foot.x)}" cy="${py(foot.y)}" r="3"/>`;
  $('v1').textContent = nf(d);
  $('v2').textContent = nf(R, 2);
  $('vr').textContent = d < R - 1e-6 ? '相交' : d > R + 1e-6 ? '相离' : '相切';
  $('vi').textContent = `d − r = ${nf(d - R, 4)}　弦长 = 2√(r²−d²) = ${nf(chord, 4)}`;
}
mkSlider('k', 0, 3, 0.05, 1, v => { kk = v; render(); });
```
`setView(45, 45, 70, 160)`

### C14 圆锥曲线统一（到焦点与准线之比 = e）   [选必一·3.3]   P0   @13-kernel-geo2d
一眼看出：e 从 0.2 滑到 1.8，图形从椭圆变抛物线再变双曲线，但 PF÷d 恒等于 e
自由参数：θ（拖 P 绕焦点转）；st.range=[−π,π]
滑块：e ∈[0.2,1.8] 步 .02 默认 0.6
读数槽：v1=r=|PF|  v2=d(P,准线)  vr=r÷d  vi=r − e·d
残差类型：(a)
误解：以为 e 只决定"扁圆"程度，不影响形状类别
坑：曲线与动点必须共用同一套"出界即丢"判据；**不许对 r 做 min 截断**——一截断，PF÷d 就不再等于 e。e≈1 且 θ→π 时射线与抛物线无交点（点在无穷远），读数显示 —，属正常。e>1 要画两支：让 r 取负值即是另一支（勿取 |r| 画图），读数才用 |r|。e<0.35 时准线 x=L/e 落在画布外，距离靠读数，不靠目测。
代码：
```js
let e = 0.6, L = 1.2;
const RC = 5.4;
const rOf = th => {
  const dn = 1 + e * Math.cos(th);
  if (Math.abs(dn) < 0.06) return null;      // 渐近方向：点在无穷远
  const r = L / dn;                          // 允许负 r：e>1 时对应另一支
  return Math.abs(r) < RC ? r : null;
};
function init0(){ st.t = 0.9; st.range = [-Math.PI, Math.PI]; ANGLE_C = { x: 0, y: 0 }; }
function render(){
  let dpath = '', pen = false;
  for (let i = 0; i <= 480; i++){
    const tt = i / 480 * 2 * Math.PI, rr = rOf(tt);
    if (rr === null){ pen = false; continue; }
    dpath += (pen ? 'L' : 'M') + px(rr * Math.cos(tt)).toFixed(2) + ' ' + py(rr * Math.sin(tt)).toFixed(2);
    pen = true;
  }
  const rr = rOf(st.t), dirX = L / e;
  const P = rr === null ? null : { x: rr * Math.cos(st.t), y: rr * Math.sin(st.t) };
  const pf = P ? Math.abs(rr) : NaN;                 // |PF| 取正，负 r 是同一支上的点
  const dist = P ? Math.abs(dirX - P.x) : NaN;
  $('extra').innerHTML =
    `<path class="locus" d="${dpath}"/>` +
    `<line class="dash" x1="${px(dirX)}" y1="8" x2="${px(dirX)}" y2="242"/>` +
    `<circle class="cdot" cx="${px(0)}" cy="${py(0)}" r="4"/>` +
    (P ? `<line class="s1" x1="${px(0)}" y1="${py(0)}" x2="${px(P.x)}" y2="${py(P.y)}"/>` +
         `<line class="s2" x1="${px(P.x)}" y1="${py(P.y)}" x2="${px(dirX)}" y2="${py(P.y)}"/>` +
         `<circle class="cdot" cx="${px(P.x)}" cy="${py(P.y)}" r="5"/>` : '');
  $('v1').textContent = P ? nf(pf, 3) : '—';
  $('v2').textContent = P ? nf(dist, 3) : '—';
  $('vr').textContent = (P && dist > 1e-6) ? nf(pf / dist, 4) : '—';
  $('vi').textContent = P ? `|PF| − e·d = ${nf(pf - e * dist, 6)}　e=${nf(e, 2)}：` +
    (e < 0.995 ? '椭圆' : e > 1.005 ? '双曲线（两支）' : '抛物线') : 'P 已出界（渐近方向），拖回一点';
}
mkSlider('e', 0.2, 1.8, 0.02, 0.6, v => { e = v; render(); });
```
`setView(34, 34, 200, 125)`

### C15 椭圆 / 双曲线两焦点定义   [选必一·3.1]   P0   @13-kernel-geo2d
一眼看出：拖 P，r₁ 与 r₂ 各自都在变，但 r₁+r₂（双曲线为 |r₁−r₂|）纹丝不动
自由参数：P 的位置（椭圆取参数角 u，双曲线取纵坐标 y）；st.range=[−π,π]
滑块：e ∈[0.3,1.6] 步 .02 默认 0.6（<1 椭圆，>1 双曲线）
读数槽：v1=r₁  v2=r₂  vr=r₁+r₂（或 |r₁−r₂|）  vi=vr − 2a
残差类型：(a)
误解：以为 P 靠近某个焦点时"和会变小"——和恒为 2a
坑：e→1 时 b→0，曲线压成线段；e **恰为 1** 时 √(A²(e²−1))=0，at() 会除零得到 Infinity 坐标，必须单独走线段分支；双曲线另一支必须画虚线，否则学生以为只有一半
代码：
```js
let ecc = 0.6;
const A = 1.5;
const at = u => ecc < 1
  ? { x: A * Math.cos(u), y: A * Math.sqrt(1 - ecc * ecc) * Math.sin(u) }
  : { x: A * Math.sqrt(1 + (u * u) / (A * A * (ecc * ecc - 1))), y: u };
const pcurve = (fn, u0, u1) => {
  let d = '';
  for (let i = 0; i <= 200; i++){
    const q = fn(u0 + (u1 - u0) * i / 200);
    d += (i ? 'L' : 'M') + px(q.x).toFixed(2) + ' ' + py(q.y).toFixed(2);
  }
  return d;
};
function init0(){ st.t = 0.9; st.range = [-Math.PI, Math.PI]; }
function render(){
  const c = A * ecc, degen = Math.abs(ecc - 1) < 1e-9;   // 只有 e 恰为 1 才退化，1.02 仍是双曲线
  const U = Math.max(-2.2, Math.min(2.2, st.t));
  const u = ecc < 1 ? st.t : U;
  // e=1 时 b=0，椭圆压成线段：P 落在 (−A,A) 上，r₁+r₂=2A 仍成立；
  // 直接走 at() 会因 √(A²(e²−1))=0 除零，得到 Infinity 坐标
  const P = degen ? { x: A * Math.cos(u), y: 0 } : at(u);
  const r1 = Math.hypot(P.x + c, P.y), r2 = Math.hypot(P.x - c, P.y);
  const val = (degen || ecc < 1) ? r1 + r2 : Math.abs(r1 - r2);   // e=1 退化段按椭圆算法求和
  let s = '';
  if (degen) s += `<path class="locus" d="M${px(-A)} ${py(0)}H${px(A)}"/>`;
  else if (ecc < 1) s += `<path class="locus" d="${pcurve(at, -Math.PI, Math.PI)}"/>`;
  else {
    s += `<path class="locus" d="${pcurve(at, -2.2, 2.2)}"/>`;
    s += `<path class="dash" d="${pcurve(u => { const q = at(u); return { x: -q.x, y: q.y }; }, -2.2, 2.2)}"/>`;
  }
  s += `<circle class="cdot" cx="${px(-c)}" cy="${py(0)}" r="3.6"/>` +
       `<circle class="cdot" cx="${px(c)}" cy="${py(0)}" r="3.6"/>` +
       `<line class="s1" x1="${px(-c)}" y1="${py(0)}" x2="${px(P.x)}" y2="${py(P.y)}"/>` +
       `<line class="s2" x1="${px(c)}" y1="${py(0)}" x2="${px(P.x)}" y2="${py(P.y)}"/>` +
       `<circle class="cdot" cx="${px(P.x)}" cy="${py(P.y)}" r="5"/>`;
  $('extra').innerHTML = s;
  $('v1').textContent = nf(r1); $('v2').textContent = nf(r2);
  $('vr').textContent = nf(val, 4);
  $('vi').textContent = `与 2a = ${nf(2 * A, 3)} 之差 ${nf(val - 2 * A, 6)}` +
    (degen ? '　（e=1：b=0，椭圆退化成线段）' : '');
}
mkSlider('e', 0.3, 1.6, 0.02, 0.6, v => { ecc = v; render(); });
```
`setView(36, 36, 160, 125)`

### C16 抛物线定义与焦点弦   [选必一·3.3]   P1   @13-kernel-geo2d
一眼看出：PF 与"到准线的距离"两条线段同步伸缩，比值恒为 1
自由参数：P 的纵坐标 y；st.range=[−2.4,2.4]
滑块：p ∈[0.6,2.4] 步 .1 默认 1.2（y²=2px）
读数槽：v1=d(P,准线)  v2=|PF|  vr=v2÷v1  vi=v2−v1
残差类型：(a)
误解：以为焦点弦长与倾斜角无关（实际 = 2p/sin²θ）
坑：p 小时抛物线很"瘦"，P 容易跑出画布，需夹 y
代码：
```js
let p = 1.2;
function init0(){ st.t = 1.2; st.range = [-2.4, 2.4]; }
function render(){
  // p 小时 x=y²/2p 涨得快，y 要按画布右缘反夹，否则 P 跑出画布（读数还在）
  const xMax = (306 - 150) / 38, yMax = Math.sqrt(2 * p * xMax);   // 306 留出 5px 圆点半径
  const y = Math.max(-yMax, Math.min(yMax, st.t));
  const x = y * y / (2 * p), d = x + p / 2, pf = Math.hypot(x - p / 2, y);
  let s = '';
  for (let i = 0; i <= 240; i++){
    const v = -2.6 + 5.2 * i / 240, u = v * v / (2 * p);
    s += (i ? 'L' : 'M') + px(u).toFixed(2) + ' ' + py(v).toFixed(2);
  }
  $('extra').innerHTML =
    `<path class="locus" d="${s}"/>` +
    `<path class="dash" d="M${px(-p / 2)} 8V242"/>` +
    `<circle class="cdot" cx="${px(p / 2)}" cy="${py(0)}" r="3.6"/>` +
    `<line class="s1" x1="${px(p / 2)}" y1="${py(0)}" x2="${px(x)}" y2="${py(y)}"/>` +
    `<line class="s2" x1="${px(x)}" y1="${py(y)}" x2="${px(-p / 2)}" y2="${py(y)}"/>` +
    `<circle class="cdot" cx="${px(x)}" cy="${py(y)}" r="5"/>`;
  $('v1').textContent = nf(d); $('v2').textContent = nf(pf);
  $('vr').textContent = nf(pf / d, 6);
  $('vi').textContent = `PF − d(P,准线) = ${nf(pf - d, 6)}`;
}
mkSlider('p', 0.6, 2.4, 0.1, 1.2, v => { p = v; render(); });
```
`setView(38, 38, 150, 125)`

## 变体

- **复数的轨迹**：C12 改画 `|z−z₀|=r` 的圆与 `|z−a|=|z−b|` 的中垂线。
- **向量加法**：C11 改画 a、b、a+b 与平行四边形，读数给 `|a+b|` 与 `|a|+|b|` 的差。
- **焦点弦**：C16 加一条过焦点、倾角 θ 的弦，读数给 `2p/sin²θ` 与实测弦长之差。
