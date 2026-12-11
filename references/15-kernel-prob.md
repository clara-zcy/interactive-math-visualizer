<!-- 载入条件：任务涉及「古典概型 / 直方图 / 二项分布 / 正态 / 期望 / 条件概率 / 全概率」时读。其余不要读。 -->

# C22–C28 概率

### C22 古典概型：两枚骰子   [必修二·10.1]   P0   @15-kernel-prob
一眼看出：有利格数 ÷ 总格数就是概率，目标值和为 7 时格数最多
自由参数：无；st.range=null
滑块：点数和 ∈[2,12] 步 1 默认 7
读数槽：v1=有利格数/36  v2=概率  vr=百分比  vi=有利格数
残差类型：无
误解：以为 36 个结果里 7 和 8 一样多（7 有 6 个，8 只有 5 个）
坑：不用坐标系，`init0` 里必须 `hideGrid()`，否则网格压在格子上
代码：
```js
let target = 7;
function init0(){ st.range = null; hideGrid(); }
function render(){
  const cell = 34, X0 = 58, Y0 = 23;   // 6×34=204，居中留白
  let s = '', hit = 0;
  for (let i = 1; i <= 6; i++) for (let j = 1; j <= 6; j++){
    const ok = i + j === target; if (ok) hit++;
    const x = X0 + (j - 1) * cell, y = Y0 + (6 - i) * cell;
    s += `<rect x="${x}" y="${y}" width="${cell - 2}" height="${cell - 2}" rx="4"
            fill="${ok ? 'var(--c1)' : 'var(--c3)'}" opacity="${ok ? .3 : .09}"
            stroke="${ok ? 'var(--c1)' : 'var(--line)'}" stroke-width="${ok ? 1.4 : 1}"/>`;
    if (ok) s += `<text class="lbl" x="${x + cell / 2 - 1}" y="${y + cell / 2 + 4}"
                   text-anchor="middle">${i + j}</text>`;
  }
  $('extra').innerHTML = s;
  $('v1').textContent = `${hit} / 36`;
  $('v2').textContent = nf(hit / 36, 4);
  $('vr').textContent = nf(100 * hit / 36, 1) + '%';
  $('vi').textContent = `和为 ${target} 的样本点 ${hit} 个，总样本 6×6 = 36`;
}
mkSlider('点数和', 2, 12, 1, 7, v => { target = v; render(); });
```

### C23 频率分布直方图   [必修二·9.2]   P0   @15-kernel-prob
一眼看出：柱越高面积越大，但所有矩形面积之和恒为 1（纵轴是频率/组距）
自由参数：无；st.range=null
滑块：n ∈[40,4000] 步 40 默认 200
读数槽：v1=样本均值  v2=样本标准差  vr=n  vi=面积和 与 1 之差
残差类型：(b) 抽样波动，面积和应≈1
误解：以为柱高就是频率（要看面积）；以为组距变了形状也会变
坑：**绝不能**在 render 里调 `Math.random()`（违反 C0，拖动时直方图会闪）；必须用确定性伪随机。柱高要按「频率/组距」= c/(N·WW) 取，**不能按最大值归一化**——那样纵轴刻度与柱高无关，"面积和=1"只是句口号
代码：
```js
let N = 200;
const BIN = 21, LO = -3.2, HI = 3.2, WW = (HI - LO) / BIN;   // 组距 (HI−LO)/BIN
function init0(){ st.range = null; }
function render(){
  let sd = (N * 2654435761) % 2147483647 + 1;
  const rnd = () => (sd = (sd * 48271) % 2147483647) / 2147483647;
  const gauss = () => { let t = 0; for (let i = 0; i < 12; i++) t += rnd(); return t - 6; };
  const cnt = new Array(BIN).fill(0);
  let sum = 0, sum2 = 0;
  for (let i = 0; i < N; i++){
    const v = gauss(); sum += v; sum2 += v * v;
    cnt[Math.min(BIN - 1, Math.max(0, Math.floor((v - LO) / WW)))]++;
  }
  // 纵轴必须是「频率/组距」：柱高 = c/(N·WW)，面积 Σ(c/N·WW)·WW = 1，与横轴刻度同一套 py()
  let area = 0;
  $('extra').innerHTML = cnt.map((c, j) => {
    const dens = c / (N * WW); area += dens * WW;
    const x0 = px(LO + j * WW), x1 = px(LO + (j + 1) * WW);
    return `<path d="M${x0} ${py(0)}V${py(dens)}H${x1}V${py(0)}Z"
             fill="var(--c1)" opacity=".22" stroke="var(--c1)" stroke-width=".8"/>`;
  }).join('');
  const mean = sum / N, sdd = Math.sqrt(Math.max(0, sum2 / N - mean * mean));
  $('v1').textContent = nf(mean, 3);
  $('v2').textContent = nf(sdd, 3);
  $('vr').textContent = N;
  $('vi').textContent = `均值 ${nf(mean, 3)}（理论 0）　标准差 ${nf(sdd, 3)}（理论 1）　面积和 = ${nf(area, 6)}`;
}
mkSlider('n', 40, 4000, 40, 200, v => { N = v; render(); });
```
`setView(40, 150, 160, 215)`　（SY=150 与"每单位密度 150px"一致，纵轴刻度才是真密度）

### C24 二项分布   [选必三·7.4]   P0   @15-kernel-prob
一眼看出：n 增大，分布变宽变对称；柱高就是概率，全部加起来恒为 1，重心在 n/2
自由参数：无；st.range=null
滑块：n ∈[1,10] 步 1 默认 4
读数槽：v1=Σp  v2=n/2  vr=2ⁿ  vi=Σp − 1
残差类型：(a)
误解：以为概率随 k 线性变；以为最可能值总在 n/2（n 奇数时有两个）
坑：柱高按最大值归一化，读数的百分比标签别和大数混
代码：
```js
let n = 4;
const binom = (n, k) => { let r = 1; for (let i = 1; i <= k; i++) r = r * (n - k + i) / i; return r; };
function init0(){ st.range = null; }
function render(){
  const p = [];
  for (let k = 0; k <= n; k++) p.push(binom(n, k) / Math.pow(2, n));
  let s = '', tot = 0;
  for (let k = 0; k <= n; k++){
    const hh = 300 * p[k]; tot += p[k];          // 柱高 = 概率×300px，与纵轴刻度（SY=300）同尺
    s += `<rect x="${px(k) - 8}" y="${py(p[k])}" width="16" height="${hh}" rx="2"
            fill="var(--c1)" opacity=".25" stroke="var(--c1)" stroke-width=".9"/>`;
    s += `<text class="tick" x="${px(k)}" y="${py(p[k]) - 4}" text-anchor="middle" font-size="9">${(p[k] * 100).toFixed(1)}%</text>`;
  }
  $('extra').innerHTML = s;
  $('v1').textContent = nf(tot, 6);
  $('v2').textContent = nf(n / 2, 2);
  $('vr').textContent = Math.pow(2, n);
  $('vi').textContent = `Σp = ${nf(tot, 6)}　E(X) = n/2 = ${nf(n / 2, 2)}　路径数 2ⁿ = ${Math.pow(2, n)}`;
}
mkSlider('n', 1, 10, 1, 4, v => { n = v; render(); });
```
`setView(26, 300, 40, 220)`　（SY=300 = 柱高的像素比例，纵轴刻度才是概率）

### C25 正态分布与 3σ   [选必三·7.5]   P0   @15-kernel-prob
一眼看出：σ 变宽峰变矮，但曲线下面积恒为 1；±σ 的阴影区永远占 68.27%（读数行同时给 ±3σ 的 99.73%）
自由参数：无；st.range=null
滑块：μ ∈[−1.5,1.5] 步 .1 默认 0 ／ σ ∈[0.4,1.6] 步 .05 默认 1
读数槽：v1=μ  v2=σ  vr=P(|X−μ|<σ)  vi=与 0.6827 之差
残差类型：(b) 辛普森数值积分，误差 O(h⁴)
误解：以为 σ 变大峰变高；以为 3σ 就是"绝对不会出错"
坑：纵轴若另写像素比（如 215−200v），网格的 py() 仍是另一把尺，刻度就会和曲线对不上；本卡让 Ypix 直接等于 py，把 200 写进 setView 的 SY
代码：
```js
let mu = 0, sg = 1;
const pdf = x => Math.exp(-((x - mu) * (x - mu)) / (2 * sg * sg)) / (sg * Math.sqrt(2 * Math.PI));
const Ypix = v => py(v);                  // 直接复用 py：setView 的 SY 取 200，网格与曲线同一把尺
function init0(){ st.range = null; }
function render(){
  let d = '';
  for (let i = 0; i <= 240; i++){
    const x = -4.6 + 9.2 * i / 240;
    d += (i ? 'L' : 'M') + px(x).toFixed(2) + ' ' + Ypix(pdf(x)).toFixed(2);
  }
  let area = `M${px(mu - sg)} ${py(0)}`;
  for (let i = 0; i <= 60; i++){
    const x = mu - sg + 2 * sg * i / 60;
    area += 'L' + px(x).toFixed(2) + ' ' + Ypix(pdf(x)).toFixed(2);
  }
  area += 'L' + px(mu + sg) + ' ' + py(0) + 'Z';
  let s = 0, m = 200, a = mu - sg, b = mu + sg, h = (b - a) / m;
  for (let i = 0; i <= m; i++) s += pdf(a + i * h) * (i === 0 || i === m ? 1 : i % 2 ? 4 : 2);
  const prob = s * h / 3;
  $('extra').innerHTML =
    `<path d="${area}" fill="var(--c3)" opacity=".18"/>` +
    `<path class="locus" d="${d}"/>` +
    `<line class="dash" x1="${px(mu)}" y1="20" x2="${px(mu)}" y2="${py(0)}"/>`;
  $('v1').textContent = nf(mu, 2);
  $('v2').textContent = nf(sg, 2);
  $('vr').textContent = nf(prob, 4);
  $('vi').textContent = `P(|X−μ|<σ) = ${nf(prob, 4)}，与 0.6827 差 ${nf(prob - 0.6827, 5)}　P(<3σ) ≈ 0.9973`;
}
mkSlider('μ', -1.5, 1.5, 0.1, 0, v => { mu = v; render(); });
mkSlider('σ', 0.4, 1.6, 0.05, 1, v => { sg = v; render(); });
```
`setView(36, 200, 160, 215)`　（SY=200 与 Ypix 的纵比一致）

### C26 期望 = 加权重心   [选必三·7.3]   P0   @15-kernel-prob
一眼看出：拖动某一项的概率，支点跟着移；支点永远落在 Σxᵢpᵢ 处
自由参数：无；st.range=null
滑块：p₁ 权重 ∈[0.1,2.0] 步 .05 默认 0.4（其余三项按比例归一）
读数槽：v1=Σp  v2=E(X)  vr=支点横坐标  vi=Σ(xᵢ−E)pᵢ
残差类型：(a)
误解：以为期望是"最高那根柱子"或"最中间那根"
坑：归一化后某 p 可能趋 0，柱子高度为 0 但 x 轴刻度不能丢；Σp 用 1e-12 判零
代码：
```js
const xs = [1, 2, 3, 4];
let w1 = 0.4;
const ps = () => {
  const W = [w1, 0.8, 0.6, 0.4], S = W.reduce((a, b) => a + b, 0);
  return W.map(v => v / S);
};
function init0(){ st.range = null; hideGrid(); }
function render(){
  const p = ps(), E = xs.reduce((s, x, i) => s + x * p[i], 0);
  let s = '';
  xs.forEach((x, i) => {
    const hh = p[i] * 160, y = 220 - hh;
    s += `<rect x="${px(x) - 14}" y="${y}" width="28" height="${hh}" rx="3"
            fill="var(--c1)" opacity=".25" stroke="var(--c1)" stroke-width="1"/>`;
    s += `<text class="tick" x="${px(x)}" y="${y - 5}" text-anchor="middle">${nf(p[i], 3)}</text>`;
    s += `<text class="tick" x="${px(x)}" y="236" text-anchor="middle">${x}</text>`;
  });
  s += `<path class="s1" d="M${px(0.5)} 222H${px(4.5)}"/>`;
  s += `<line class="s2" x1="${px(E)}" y1="46" x2="${px(E)}" y2="228"/>`;
  s += `<text class="lbl" x="${px(E) + 6}" y="44">支点 E(X)</text>`;
  $('extra').innerHTML = s;
  $('v1').textContent = nf(p.reduce((a, b) => a + b, 0), 6);
  $('v2').textContent = nf(E, 4);
  $('vr').textContent = nf(E, 3);
  $('vi').textContent = `Σ(xᵢ−E)pᵢ = ${nf(xs.reduce((s, x, i) => s + (x - E) * p[i], 0), 6)}`;
}
mkSlider('p₁', 0.1, 2.0, 0.05, 0.4, v => { w1 = v; render(); });
```
`setView(56, 56, 40, 220)`

### C27 条件概率（样本空间收缩）   [选必三·7.1]   P0   @15-kernel-prob
一眼看出：P(A|B) 的分母从 36 缩成 6——命中 B 的那一行被点亮，其余淡出
自由参数：无；st.range=null
滑块：B:第一枚 ∈[1,6] 步 1 默认 2 ／ A:点数和 ∈[2,12] 步 1 默认 7
读数槽：v1=n(AB)/n(B)  v2=P(A)  vr=P(A|B)  vi=P(A|B)·P(B) − P(AB)
残差类型：(a)
误解：以为分母还是 36，把 P(A|B) 算成 P(AB)；以为条件概率一定大于无条件
坑：n(B) 恒为 6，`—` 分支只在 B 取到空集时才走（本卡滑块取 1–6 不触发）；保留它是为了改造成任意事件时不出 Infinity
代码：
```js
let i0 = 2, k0 = 7;
function init0(){ st.range = null; hideGrid(); }
function render(){
  const cell = 34, X0 = 58, Y0 = 23;
  let s = '', nA = 0, nB = 0, nAB = 0;
  for (let i = 1; i <= 6; i++) for (let j = 1; j <= 6; j++){
    const inB = i === i0, inA = i + j === k0;
    if (inA) nA++; if (inB) nB++; if (inA && inB) nAB++;
    const x = X0 + (j - 1) * cell, y = Y0 + (6 - i) * cell;
    s += `<rect x="${x}" y="${y}" width="${cell - 2}" height="${cell - 2}" rx="4"
            fill="${inA ? 'var(--c1)' : 'var(--c3)'}" opacity="${inB ? .30 : .06}"
            stroke="${inB ? 'var(--c1)' : 'var(--line)'}" stroke-width="${inB ? 1.5 : 1}"/>`;
    if (inA && inB) s += `<text class="lbl" x="${x + cell / 2 - 1}" y="${y + cell / 2 + 4}"
                            text-anchor="middle">${i + j}</text>`;
  }
  $('extra').innerHTML = s;
  $('v1').textContent = `${nAB} / ${nB}`;
  $('v2').textContent = nf(nA / 36, 4);
  $('vr').textContent = nB > 0 ? nf(nAB / nB, 4) : '—';
  $('vi').textContent = nB > 0
    ? `分母从 36 变成 ${nB}　P(A|B)·P(B) − P(AB) = ${nf((nAB / nB) * (nB / 36) - nAB / 36, 9)}`
    : 'B 为空事件，条件概率无定义';
}
mkSlider('B:第一枚', 1, 6, 1, 2, v => { i0 = v; render(); });
mkSlider('A:点数和', 2, 12, 1, 7, v => { k0 = v; render(); });
```

### C28 全概率与贝叶斯   [选必三·7.1]   P1   @15-kernel-prob
一眼看出：两块阴影面积之和 = P(B)；把面积按宽度重分配就得到后验 P(A|B)
自由参数：无；st.range=null
滑块：P(A) ／ P(B|A) ／ P(B|Ā)，均 ∈[.05,.95] 步 .05
读数槽：v1=P(B)  v2=P(A|B)  vr=两块面积之和  vi=vr − P(B)
残差类型：(a)
误解：以为后验概率与先验无关；以为 P(A|B)+P(Ā|B) ≠ 1
坑：P(B)→0 时后验发散，须显示 —；本卡滑块下限 .05 保证不触发
代码：
```js
let pa = 0.4, pba = 0.7, pbc = 0.2;
function init0(){ st.range = null; hideGrid(); }
function render(){
  const b = pa * pba + (1 - pa) * pbc;
  const po = b > 1e-9 ? pa * pba / b : NaN;
  const Wd = 290, Hh = 130, X0 = 15, Y0 = 55, w1 = Wd * pa;
  let s = `<rect x="${X0}" y="${Y0}" width="${w1}" height="${Hh * pba}" fill="var(--c1)" opacity=".30" stroke="var(--c1)"/>`;
  s += `<rect x="${X0 + w1}" y="${Y0}" width="${Wd - w1}" height="${Hh * pbc}" fill="var(--c2)" opacity=".30" stroke="var(--c2)"/>`;
  s += `<rect x="${X0}" y="${Y0}" width="${w1}" height="${Hh}" fill="none" stroke="var(--c1)" stroke-dasharray="4 4" opacity=".45"/>`;
  s += `<rect x="${X0 + w1}" y="${Y0}" width="${Wd - w1}" height="${Hh}" fill="none" stroke="var(--c2)" stroke-dasharray="4 4" opacity=".45"/>`;
  s += `<text class="lbl" x="${X0 + w1 / 2}" y="${Y0 - 8}" text-anchor="middle">A：宽 ${nf(pa, 2)}</text>`;
  s += `<text class="lbl" x="${X0 + w1 + (Wd - w1) / 2}" y="${Y0 - 8}" text-anchor="middle">Ā：宽 ${nf(1 - pa, 2)}</text>`;
  s += `<text class="tick" x="${X0}" y="${Y0 + Hh + 20}">阴影面积 = P(A)P(B|A) + P(Ā)P(B|Ā) = P(B)</text>`;
  $('extra').innerHTML = s;
  $('v1').textContent = nf(b, 4);
  $('v2').textContent = nf(po, 4);
  $('vr').textContent = nf(pa * pba + (1 - pa) * pbc, 4);
  $('vi').textContent = `面积和 − P(B) = ${nf(pa * pba + (1 - pa) * pbc - b, 6)}　后验 P(A|B) = ${nf(po, 4)}（先验 ${nf(pa, 2)} 被证据改写）`;
}
mkSlider('P(A)', 0.05, 0.95, 0.05, 0.4, v => { pa = v; render(); });
mkSlider('P(B|A)', 0.05, 0.95, 0.05, 0.7, v => { pba = v; render(); });
mkSlider('P(B|Ā)', 0.05, 0.95, 0.05, 0.2, v => { pbc = v; render(); });
```

## 变体

- **超几何 vs 二项**：C24 上加一排"不放回"的柱，读数给两条分布的差。
- **几何概型**：C22 改成一条线段 / 一个圆盘，读数给长度比或面积比。
- **树状图**：C28 换成两层的概率树，读数给末端每个叶子的联合概率。
