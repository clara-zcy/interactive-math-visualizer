<!-- 载入条件：任务涉及「最小二乘 / 独立性检验 / 杨辉三角 / 二项式系数」时读。其余不要读。 -->

# C29–C31 统计与计数

### C29 散点图与最小二乘   [选必三·8.2]   P0   @16-kernel-stat-count
一眼看出：随手猜的斜率总有残差；只有最小二乘那条线让残差平方和取到最小
自由参数：无；st.range=null
滑块：猜测斜率 ∈[0,1.6] 步 .05 默认 0.9
读数槽：v1=k*（最小二乘）  v2=b*  vr=你的残差平方和  vi=最小值与比值
残差类型：无（用"你的 SSE / 最小 SSE"对比，比值 = 1 才算最优）
误解：以为"看起来穿过点中间"就是最优；以为残差和（不带平方）最小也是最优
坑：竖线残差要在两条线之间画，否则看不出偏差方向
代码：
```js
const pts = [[1, 1.2], [1.6, 1.9], [2.2, 2.4], [2.8, 3.1],
             [3.6, 3.5], [4.2, 4.4], [5.0, 4.6], [5.6, 5.3]];
let kg = 0.9;
const mx = pts.reduce((s, p) => s + p[0], 0) / pts.length;
const my = pts.reduce((s, p) => s + p[1], 0) / pts.length;
const sxx = pts.reduce((s, p) => s + Math.pow(p[0] - mx, 2), 0);
const sxy = pts.reduce((s, p) => s + (p[0] - mx) * (p[1] - my), 0);
const kst = sxy / sxx, bst = my - kst * mx;
const sse = f => pts.reduce((s, p) => s + Math.pow(p[1] - f(p[0]), 2), 0);
const smin = sse(x => kst * x + bst);
function init0(){ st.range = null; }
function render(){
  const g = x => my + kg * (x - mx);
  let s = `<path class="s1" d="M${px(0.4)} ${py(kst * 0.4 + bst)}L${px(6)} ${py(kst * 6 + bst)}"/>`;
  s += `<path class="s2" d="M${px(0.4)} ${py(g(0.4))}L${px(6)} ${py(g(6))}"/>`;
  for (const p of pts){
    s += `<line x1="${px(p[0])}" y1="${py(p[1])}" x2="${px(p[0])}" y2="${py(g(p[0]))}"
            stroke="var(--c2)" stroke-width="1.2" opacity=".55"/>`;
    s += `<circle class="cdot" cx="${px(p[0])}" cy="${py(p[1])}" r="4"/>`;
  }
  $('extra').innerHTML = s;
  $('v1').textContent = nf(kst, 3);
  $('v2').textContent = nf(bst, 3);
  $('vr').textContent = nf(sse(g), 3);
  $('vi').textContent = `你的 SSE ${nf(sse(g), 3)}　最小 ${nf(smin, 3)}　比值 ${nf(sse(g) / smin, 3)}`;
}
mkSlider('猜测斜率', 0, 1.6, 0.05, 0.9, v => { kg = v; render(); });
```
`setView(40, 30, 60, 200)`　（SY 30：最高点 y=5.3 → 41px，仍在画布内）

### C30 独立性检验 χ²   [选必三·8.3]   P1   @16-kernel-stat-count
一眼看出：观测频数与"独立时应有的"期望频数差多少，χ² 就涨多少
自由参数：无；st.range=null
滑块：a₁₁ ∈[5,60] 步 1 默认 30（其余三格固定 40/25/35）
读数槽：v1=χ²  v2=临界值 3.841  vr=结论  vi=n 与 Σ(O−E)²/E
残差类型：(a)
误解：以为 χ² 大就是"相关性强"，实际只说"偏离独立"；以为可以据此说"有 95% 概率相关"
坑：n 太小时近似失效，读数里必须标"n ≥ 40 才可靠"
代码：
```js
let a11 = 30;
function init0(){ st.range = null; hideGrid(); }
function render(){
  const A = a11, B = 40, C = 25, D = 35, n = A + B + C + D;
  const chi = n * Math.pow(A * D - B * C, 2) / ((A + B) * (C + D) * (A + C) * (B + D));
  const cells = [[A, B], [C, D]];
  const exp = [[(A + B) * (A + C) / n, (A + B) * (B + D) / n],
               [(C + D) * (A + C) / n, (C + D) * (B + D) / n]];
  let s = '';
  cells.forEach((row, i) => row.forEach((v, j) => {
    const x = 60 + j * 110, y = 60 + i * 80;
    s += `<rect x="${x}" y="${y}" width="86" height="62" fill="var(--c1)" opacity=".18" stroke="var(--c1)"/>`;
    s += `<rect x="${x}" y="${y}" width="86" height="62" fill="none" stroke="var(--c2)" stroke-dasharray="4 3"/>`;
    s += `<text class="lbl" x="${x + 43}" y="${y + 26}" text-anchor="middle">${v}</text>`;
    s += `<text class="tick" x="${x + 43}" y="${y + 46}" text-anchor="middle">期望 ${nf(exp[i][j], 1)}</text>`;
  }));
  $('extra').innerHTML = s;
  $('v1').textContent = nf(chi, 3);
  $('v2').textContent = '3.841';
  $('vr').textContent = chi > 3.841 ? '拒绝独立' : '不能拒绝独立';
  $('vi').textContent = `n = ${n}（≥40 才可靠）　Σ(O−E)²/E = ` +
    nf(exp.flat().reduce((s, e, i) => s + Math.pow(cells.flat()[i] - e, 2) / e, 0), 3);
}
mkSlider('a₁₁', 5, 60, 1, 30, v => { a11 = v; render(); });
```

### C31 杨辉三角与二项式系数   [选必三·6.3]   P0   @16-kernel-stat-count
一眼看出：每行之和是 2ⁿ；每个数等于肩上两数之和；每行单峰且左右对称
自由参数：k（拖光标选一格，高亮它的两肩）；st.range=[0,9]
滑块：n ∈[1,9] 步 1 默认 6
读数槽：v1=C(n,k)  v2=第 n 行之和  vr=2ⁿ  vi=行和 − 2ⁿ
残差类型：(a)
误解：以为系数按行号倍增（实际是 2ⁿ）；以为中间最大只在 n 为偶数时成立
坑：n=9 时 C(9,4)=126 三位数，格子要缩字号；行宽随 n 变，整体要居中
代码：
```js
let nrow = 6;
const Cb = (n, k) => { let r = 1; for (let i = 1; i <= k; i++) r = r * (n - k + i) / i; return Math.round(r); };
function init0(){ st.t = 3; st.range = [0, 9]; st.kb = 1; hideGrid(); }
function onPointer(e){
  // 默认极角只有 −π…π，最多选到 k=3；这里按最后一行的格子横向定位
  const vx = px(toMath(e).x);
  const cell = 300 / (nrow + 1), x0 = 160 - (nrow + 1) / 2 * cell + cell / 2;
  st.t = Math.max(0, Math.min(nrow, Math.round((vx - x0) / cell)));
}
function render(){
  const k = Math.max(0, Math.min(nrow, Math.round(st.t)));
  const cell = 300 / (nrow + 1), y0 = 220, dy = Math.min(24, 150 / nrow);
  let s = '', sum = 0;
  for (let nn = 0; nn <= nrow; nn++){
    const x0 = 160 - (nn + 1) / 2 * cell + cell / 2;
    for (let j = 0; j <= nn; j++){
      const v = Cb(nn, j); if (nn === nrow) sum += v;
      const hl = nn === nrow && (j === k || j === k - 1 || j === k + 1);
      s += `<text class="lbl" x="${(x0 + j * cell).toFixed(1)}" y="${(y0 - (nrow - nn) * dy).toFixed(1)}"
              text-anchor="middle" font-size="${nrow > 7 ? 9 : 11}"
              style="fill:${hl ? 'var(--c2)' : 'var(--fg)'}">${v}</text>`;
    }
  }
  $('extra').innerHTML = s;
  $('v1').textContent = Cb(nrow, k);
  $('v2').textContent = sum;
  $('vr').textContent = Math.pow(2, nrow);
  $('vi').textContent = `行和 − 2ⁿ = ${nf(sum - Math.pow(2, nrow), 6)}`;
}
mkSlider('n', 1, 9, 1, 6, v => { nrow = v; render(); });
```

## 变体

- **相关系数 r**：C29 上显示 r（余弦解释），读数给 r 与斜率 k 的区别。
- **列联表 → 树状图**：C30 换成概率树，读数给条件概率。
