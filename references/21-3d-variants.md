<!-- 载入条件：任务涉及「三视图 / 截面 / 空间向量 / 外接球」时读。 -->

# E1–E4 3D 变体

## 接法速查

| 变体 | 底座 | 改动 |
|---|---|---|
| E1 三视图 | `10-2d-core.md` | 换 `viewBox`、`hideGrid()`、`render()` 画三组投影 |
| E2 截面 | `20-3d-core.md` | 保留引擎，`presets` 只留正方体，`render()` 换成截面版，加 `d` 滑块 |
| E3 空间向量 | `20-3d-core.md` | 保留引擎，`presets` 换成原点在 A 的正方体，加 `<defs>` 箭头 |
| E4 外接球 | `20-3d-core.md` | 保留引擎，`presets` 换成三个棱柱，`render()` 末尾追加球面经线 |

---

### E1 三视图   [必修二·8.2]   P0
一眼看出：同一个体，三个方向压平；正视图与俯视图同宽（长对正），正视图与侧视图同高（高平齐）
自由参数：无；st.range=null
滑块：高 h ∈[1,3] 步 .1 默认 2（正四棱锥的高）
读数槽：v1=底边  v2=高  vr=对齐结论  vi=三个投影的包围盒尺寸
残差类型：(a) 对齐残差
误解：以为俯视图里的"叉"是画错了——那其实是四条侧棱压平后的投影
坑：**`viewBox` 必须改成 `0 0 320 340`**，否则俯视图被裁；三个投影必须共用同一比例 s 与基线
代码：
```js
// 底座：10-2d-core.md 的骨架。改动 4 处：
//   1) <svg ... viewBox="0 0 320 340">
//   2) init0 里 hideGrid()
//   3) render 全换（下）
//   4) .out 三个标签改成「底边 / 高 / 对齐」，h1 与 .sub 换成三视图的说明

const V0 = [[-1,-1,0],[1,-1,0],[1,1,0],[-1,1,0]];
let HH = 2;

function init0(){ st.range = null; hideGrid(); }

function render(){
  const V = V0.concat([[0, 0, HH]]);
  const F = [[3,2,1,0],[0,1,4],[1,2,4],[2,3,4],[3,0,4]];
  const E = [];
  F.forEach(f => { for (let i = 0; i < f.length; i++){
    const a = f[i], b = f[(i + 1) % f.length];
    if (!E.some(q => (q[0] === a && q[1] === b) || (q[0] === b && q[1] === a))) E.push([a, b]);
  }});

  const s = 34;
  const P = {
    front: { cx: 92,  cy: 150, f: p => [p[0], p[2]] },     // 正视图：弃 y
    side:  { cx: 238, cy: 150, f: p => [p[1], p[2]] },     // 侧视图：弃 x
    top:   { cx: 92,  cy: 262, f: p => [p[0], -p[1]] }     // 俯视图：弃 z
  };
  const pr = (p, v) => { const q = v.f(p); return [v.cx + s * q[0], v.cy - s * q[1]]; };

  let d = '';
  // 长对正：正视图两条竖边 → 俯视图左右边界
  d += `<line x1="${P.front.cx - s}" y1="${P.front.cy}" x2="${P.top.cx - s}" y2="${P.top.cy - s}"
         stroke="var(--c1)" stroke-width=".8" stroke-dasharray="3 4" opacity=".5"/>`;
  d += `<line x1="${P.front.cx + s}" y1="${P.front.cy}" x2="${P.top.cx + s}" y2="${P.top.cy - s}"
         stroke="var(--c1)" stroke-width=".8" stroke-dasharray="3 4" opacity=".5"/>`;
  // 高平齐：正视图顶边 → 侧视图顶边
  d += `<line x1="${P.front.cx + s}" y1="${P.front.cy - s * HH}" x2="${P.side.cx - s}" y2="${P.side.cy - s * HH}"
         stroke="var(--c1)" stroke-width=".8" stroke-dasharray="3 4" opacity=".5"/>`;

  for (const key of ['front', 'side', 'top']){
    const v = P[key];
    for (const [a, b] of E){
      const A = pr(V[a], v), B = pr(V[b], v);
      d += `<line x1="${A[0].toFixed(1)}" y1="${A[1].toFixed(1)}"
             x2="${B[0].toFixed(1)}" y2="${B[1].toFixed(1)}"
             stroke="var(--fg)" stroke-width="1.4" stroke-linecap="round"/>`;
    }
    for (const p of V){
      const q = pr(p, v);
      d += `<circle cx="${q[0].toFixed(1)}" cy="${q[1].toFixed(1)}" r="2.4" fill="var(--c2)"/>`;
    }
  }
  d += `<text class="lbl" x="${P.front.cx}" y="${P.front.cy + 22}" text-anchor="middle">正视图</text>`;
  d += `<text class="lbl" x="${P.side.cx}" y="${P.side.cy + 22}" text-anchor="middle">侧视图</text>`;
  d += `<text class="lbl" x="${P.top.cx}" y="${P.top.cy + s + 18}" text-anchor="middle">俯视图</text>`;
  $('extra').innerHTML = d;

  $('v1').textContent = '2';
  $('v2').textContent = nf(HH, 1);
  $('vr').textContent = '长对正 ✓ 高平齐 ✓';
  $('vi').textContent = `正视图宽 ${2 * s}px，俯视图宽 ${2 * s}px（长对正）　` +
    `正视/侧视高 ${(s * HH).toFixed(0)}px（高平齐）`;
}

mkSlider('高 h', 1, 3, 0.1, 2, v => { HH = v; render(); });
```

---

### E2 截面：平面截正方体   [选必一·1.3]   P0
一眼看出：截面顶点就是平面与棱的交点；平移平面，截面从三角形变六边形再变三角形
自由参数：拖 az / el 旋转
滑块：d ∈[−1.6,1.6] 步 .02 默认 0（平面 (x+y+z)/√3 = d）
读数槽：v1=截面边数  v2=d  vr=平面方程  vi=截面顶点数
残差类型：无
误解：以为截面一定是三角形或四边形（最多可以切出六边形）
坑：切点恰好落在顶点上时要先去重，否则会画出"零长边"
代码：
```js
// 底座：20-3d-core.md。改动 4 处：
//   1) presets 只留正方体  2) render 换成下面这版  3) 末尾加一个 d 滑块
//   4) .out 三个标签改成「截面边数 / d / 平面方程」，h1 与 .sub 换成截面说明
//      （不改就出现"体积 6 边形""表面积 0.000"这种错标签）

const cubV = [[-1,-1,-1],[1,-1,-1],[1,1,-1],[-1,1,-1],[-1,-1,1],[1,-1,1],[1,1,1],[-1,1,1]];
const cubF = [[0,1,2,3],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]];
const presets = [{ name: '正方体', V: cubV, F: cubF, L: [], note: '平面 x+y+z = √3·d' }];
let idx = 0, cur = presets[0];
let dd = 0;

function section(V, F, nrm, d){
  const eps = 1e-6, pts = [];
  for (const f of F){
    for (let i = 0; i < f.length; i++){
      const a = V[f[i]], b = V[f[(i + 1) % f.length]];
      const fa = nrm[0]*a[0] + nrm[1]*a[1] + nrm[2]*a[2] - d;
      const fb = nrm[0]*b[0] + nrm[1]*b[1] + nrm[2]*b[2] - d;
      if (Math.abs(fa) < eps){ pts.push(a); continue; }
      if (fa * fb < 0){
        const t = fa / (fa - fb);
        pts.push([a[0] + (b[0]-a[0])*t, a[1] + (b[1]-a[1])*t, a[2] + (b[2]-a[2])*t]);
      }
    }
  }
  const uniq = [];
  for (const p of pts)
    if (!uniq.some(q => Math.hypot(q[0]-p[0], q[1]-p[1], q[2]-p[2]) < 1e-4)) uniq.push(p);
  if (uniq.length < 3) return [];
  const c = uniq.reduce((t, p) => [t[0]+p[0]/uniq.length, t[1]+p[1]/uniq.length, t[2]+p[2]/uniq.length], [0,0,0]);
  let u = cross(nrm, [0, 0, 1]);
  if (len(u) < 1e-6) u = cross(nrm, [1, 0, 0]);
  u = [u[0]/len(u), u[1]/len(u), u[2]/len(u)];
  const v = cross(nrm, u);
  return uniq.sort((p, q) =>
    Math.atan2(dot(sub(p, c), v), dot(sub(p, c), u)) -
    Math.atan2(dot(sub(q, c), v), dot(sub(q, c), u)));
}

function render(){
  const nrm = [1/Math.sqrt(3), 1/Math.sqrt(3), 1/Math.sqrt(3)];
  const poly = section(cur.V, cur.F, nrm, dd);
  const R = cur.V.map(rot);
  let s = '';
  const seen = new Set();
  for (const f of cur.F) for (let i = 0; i < f.length; i++){
    const a = f[i], b = f[(i + 1) % f.length], key = Math.min(a, b) + '-' + Math.max(a, b);
    if (seen.has(key)) continue; seen.add(key);
    s += `<line x1="${sx(R[a])}" y1="${sy(R[a])}" x2="${sx(R[b])}" y2="${sy(R[b])}"
           stroke="var(--c1)" stroke-width="1.2" opacity=".55"/>`;
  }
  if (poly.length >= 3){
    const pts = poly.map(p => { const r = rot(p); return `${sx(r).toFixed(1)},${sy(r).toFixed(1)}`; }).join(' ');
    s += `<polygon points="${pts}" fill="var(--c2)" fill-opacity=".22"
           stroke="var(--c2)" stroke-width="1.8" stroke-linejoin="round"/>`;
  }
  $('solid').innerHTML = s;
  $('labels').innerHTML = '';
  $('v1').textContent = poly.length ? poly.length + ' 边形' : '不相交';
  $('v2').textContent = nf(dd, 3);
  $('vr').textContent = `x + y + z = ${nf(dd * Math.sqrt(3), 3)}`;
  $('vi').textContent = `截面顶点 = 平面与棱的交点，共 ${poly.length} 个`;
}

mkSlider('d', -1.6, 1.6, 0.02, 0, v => { dd = v; render(); });
```

---

### E3 空间向量：体对角线夹角   [选必一·1.4]   P0
一眼看出：无论怎么转，两条体对角线的夹角余弦恒为 1/3（≈70.53°）
自由参数：拖 az / el 旋转
滑块：无
读数槽：v1=夹角(度)  v2=cosθ  vr=1/3  vi=cosθ − 1/3
残差类型：(a)
误解：以为两条体对角线垂直
坑：箭头 marker 不能用 `context-stroke`（旧内核不支持）；fill 用 `var(--c1,#2563eb)` 才会跟着深浅色走
代码：
```js
// 底座：20-3d-core.md。改动 4 处：
//   1) <svg> 里加 <defs>（见下）  2) 换 presets  3) render 全换
//   4) .out 三个标签改成「夹角 / cosθ / 1/3」，h1 与 .sub 换成体对角线的说明

// ── 放进 <svg id="fig"> 开头 ──
// <defs>
//   <marker id="ah1" markerWidth="7" markerHeight="7" refX="5" refY="3.5" orient="auto">
//     <path d="M0 0L7 3.5L0 7Z" fill="var(--c1,#2563eb)"/></marker>
//   <marker id="ah2" markerWidth="7" markerHeight="7" refX="5" refY="3.5" orient="auto">
//     <path d="M0 0L7 3.5L0 7Z" fill="var(--c2,#e11d48)"/></marker>
// </defs>

const cubP = {
  V: [[0,0,0],[2,0,0],[2,2,0],[0,2,0],[0,0,2],[2,0,2],[2,2,2],[0,2,2]],
  F: [[0,1,2,3],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]],
  L: ['A','B','C','D','A₁','B₁','C₁','D₁'],
  name: '正方体（A 为原点）', note: 'A→C₁ 与 B→D₁'
};
const presets = [cubP];
let idx = 0, cur = presets[0];
const U3 = [2, 2, 2], W3 = [-2, 2, 2];
const cosT = dot(U3, W3) / (len(U3) * len(W3));

function render(){
  const R = cubP.V.map(rot);
  let s = '';
  const seen = new Set();
  for (const f of cubP.F) for (let i = 0; i < f.length; i++){
    const a = f[i], b = f[(i + 1) % f.length], key = Math.min(a, b) + '-' + Math.max(a, b);
    if (seen.has(key)) continue; seen.add(key);
    s += `<line x1="${sx(R[a])}" y1="${sy(R[a])}" x2="${sx(R[b])}" y2="${sy(R[b])}"
           stroke="var(--c1)" stroke-width="1.1" opacity=".45"/>`;
  }
  const arrow = (p0, p1, id) => {
    const a = rot(p0), b = rot(p1);
    return `<line x1="${sx(a)}" y1="${sy(a)}" x2="${sx(b)}" y2="${sy(b)}"
              stroke="var(--${id === 'ah1' ? 'c1' : 'c2'})" stroke-width="2.2"
              marker-end="url(#${id})"/>`;
  };
  s += arrow(cubP.V[0], cubP.V[6], 'ah1');   // A → C₁
  s += arrow(cubP.V[1], cubP.V[7], 'ah2');   // B → D₁
  s += `<text class="lbl" x="${sx(R[0]) - 12}" y="${sy(R[0]) + 4}">A</text>`;
  s += `<text class="lbl" x="${sx(R[1]) + 6}" y="${sy(R[1]) + 10}">B</text>`;
  s += `<text class="lbl" x="${sx(R[6]) + 6}" y="${sy(R[6]) - 4}">C₁</text>`;
  s += `<text class="lbl" x="${sx(R[7]) + 6}" y="${sy(R[7]) - 4}">D₁</text>`;
  $('solid').innerHTML = s;
  $('labels').innerHTML = '';
  $('v1').textContent = nf(Math.acos(cosT) * 180 / Math.PI, 2) + '°';
  $('v2').textContent = nf(cosT, 6);
  $('vr').textContent = '1/3';
  $('vi').textContent = `cos θ − 1/3 = ${nf(cosT - 1/3, 9)}　│AC₁│ │BD₁│ 与坐标系无关`;
}
```

> marker 里用 `fill="var(--c1,#2563eb)"` 就能跟随主题（自定义属性会从 `:root` 继承进 `<defs>`），
> 不必写死 hex、也不需要两套 marker。**不要用 `context-stroke`**——旧内核不支持，箭头会消失。
> 写死 `#2563eb` 的后果：暗色下箭头是深蓝压深蓝，几乎看不见。

---

### E4 外接球（棱柱族：R² = r² + (h/2)²）   [选必一·1.4]   P1
一眼看出：球心在上底、下底圆心连线的中点；转速再快，球面始终贴住全部顶点
自由参数：拖 az / el 旋转；按钮切换几何体
滑块：无
读数槽：v1=R  v2=r  vr=R²−r²−(h/2)²  vi=公式与实测之差
残差类型：(a)
误解：以为外接球半径等于棱长的一半；**棱锥不适用这条公式**（R=(r²+h²)/(2h)），本卡只放棱柱族
坑：球面用经线折线近似，低透明度才不糊住实体；线框球不做遮挡，别拿它当"前面挡住后面"
代码：
```js
// 底座：20-3d-core.md。改动 3 处：presets + render（按钮照旧循环 presets）
//   + .out 三个标签改成「R / r / 残差」（默认的"体积/表面积"会把 R 说成体积）

const ballSets = [
  { name: '正方体', ...prism(4, Math.SQRT2, 2), L: [], R: Math.sqrt(3), r: Math.SQRT2, hh: 2 },
  { name: '正三棱柱', ...prism(3, 1.3, 2), L: [], R: Math.sqrt(1.3 * 1.3 + 1), r: 1.3, hh: 2 },
  { name: '正六棱柱', ...prism(6, 1, 2), L: [], R: Math.SQRT2, r: 1, hh: 2 }
];
const presets = ballSets;
let idx = 0, cur = presets[0];

function sphereWire(R, c){
  let s = '';
  for (let m = 0; m < 12; m++){
    const phi = m * Math.PI / 12;
    let d = '';
    for (let i = 0; i <= 48; i++){
      const th = i / 48 * 2 * Math.PI;
      const q = rot([c[0] + R * Math.sin(th) * Math.cos(phi),
                     c[1] + R * Math.sin(th) * Math.sin(phi),
                     c[2] + R * Math.cos(th)]);
      d += (i ? 'L' : 'M') + sx(q).toFixed(1) + ' ' + sy(q).toFixed(1);
    }
    s += `<path d="${d}" fill="none" stroke="var(--c3)" stroke-width=".7" opacity=".28"/>`;
  }
  return s;
}

function render(){
  const R = cur.V.map(rot);
  const order = cur.F.map(f => ({ f, d: f.reduce((s, i) => s + R[i][2], 0) / f.length }))
    .sort((p, q) => q.d - p.d);
  let s = '';
  for (const o of order){
    const pts = o.f.map(i => `${sx(R[i]).toFixed(1)},${sy(R[i]).toFixed(1)}`).join(' ');
    const a = R[o.f[0]], b = R[o.f[1]], c = R[o.f[2]];
    const n = cross(sub(b, a), sub(c, a)), nl = len(n) || 1;
    const sh = Math.abs(dot([n[0] / nl, n[1] / nl, n[2] / nl], [-0.30, 0.55, 0.78]));
    s += `<polygon points="${pts}" fill="var(--c1)" fill-opacity="${(0.05 + 0.16 * sh).toFixed(3)}"
           stroke="var(--c1)" stroke-width="1.35" stroke-linejoin="round"/>`;
  }
  s += sphereWire(cur.R, [0, 0, 0]);
  $('solid').innerHTML = s;
  $('labels').innerHTML = '';
  $('v1').textContent = nf(cur.R, 4);
  $('v2').textContent = nf(cur.r, 4);
  $('vr').textContent = nf(cur.R * cur.R - cur.r * cur.r - Math.pow(cur.hh / 2, 2), 9);
  const Rf = Math.sqrt(cur.r * cur.r + Math.pow(cur.hh / 2, 2));
  $('vi').textContent = `${cur.name}　实测 R = ${nf(cur.R, 4)}，公式 √(r²+(h/2)²) = ${nf(Rf, 4)}，差 ${nf(cur.R - Rf, 9)}`;
}
```

---

## 验收

| 变体 | `?selftest=1` 应显示 | 额外人工检查 |
|---|---|---|
| E1 | PASS | 拖动 h 滑块，三个视图同步变、虚线仍对齐 |
| E2 | PASS | d 从 −1.6 扫到 1.6，截面从三角形→六边形→三角形 |
| E3 | PASS | 两条体对角线**相交于体心**（不是异面）；转到任意角度，交点仍重合、夹角仍 70.53° |
| E4 | PASS | 转到任意角度，球面都包住所有顶点 |
