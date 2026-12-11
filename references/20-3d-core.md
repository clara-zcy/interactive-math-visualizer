<!-- 载入条件：所有 3D 任务必读。2D 任务不要读。 -->

# 3D 引擎

顶点表 + 面表 → 旋转 → 画家算法排序 → 同色系面着色 → 体积/表面积/欧拉公式当场验算。
换几何体只改 `presets`。

## 完整引擎（可运行）

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>立体几何：可旋转观察</title>
<style>
  :root{--bg:#f6f8fb;--card:#fff;--fg:#1a2130;--muted:#68748a;--line:#e2e8f2;
        --c1:#2563eb;--c2:#e11d48;--c3:#0e9f6e;--tint:#f1f5fb}
  @media (prefers-color-scheme:dark){
    :root{--bg:#0d1220;--card:#151c2b;--fg:#e7edf8;--muted:#8b98ae;--line:#26303f;
          --c1:#7aa7ff;--c2:#ff8095;--c3:#3ddc97;--tint:#1a2333}
  }
  *{box-sizing:border-box}
  body{margin:0;padding:22px 14px 40px;background:var(--bg);color:var(--fg);
       font-family:system-ui,-apple-system,"PingFang SC","Microsoft YaHei",sans-serif;
       -webkit-text-size-adjust:100%}
  .wrap{max-width:640px;margin:0 auto}
  h1{font-size:18px;margin:0 0 6px}
  .sub{margin:0 0 12px;color:var(--muted);font-size:13px;line-height:1.6}
  .card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:8px 8px 4px}
  svg{width:100%;height:auto;display:block;touch-action:none;user-select:none;-webkit-user-select:none}
  svg:focus{outline:none}
  svg:focus-visible{outline:2px solid var(--c1);outline-offset:2px}
  .lbl{fill:var(--fg);font-size:11.5px;paint-order:stroke;stroke:var(--card);stroke-width:3px}
  .out{display:flex;flex-wrap:wrap;gap:4px 20px;justify-content:center;margin-top:8px;
       font-size:13px;font-variant-numeric:tabular-nums}
  .res{margin-top:5px;text-align:center;font-size:11.5px;color:var(--muted);
       font-variant-numeric:tabular-nums}
  .ctrl{display:flex;gap:8px;justify-content:center;margin-top:9px;flex-wrap:wrap;align-items:center}
  button{font:inherit;font-size:12.5px;padding:6px 14px;border-radius:999px;border:1px solid var(--line);
         background:var(--card);color:var(--fg);cursor:pointer}
  @media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
</style>
</head>
<body>
<div class="wrap">
  <h1>立体几何：拖一下，把看不见的棱想清楚</h1>
  <p class="sub">横向拖动改方位角，纵向拖动改仰角；点"换一个几何体"切换。</p>

  <div class="card">
    <svg id="fig" viewBox="0 0 320 290" tabindex="0" role="img"
         aria-label="可旋转的三维立体，拖动可改变观察角度">
      <g id="solid"></g>
      <g id="labels"></g>
    </svg>
    <div class="out">
      <span>体积 <b id="v1">–</b></span>
      <span>表面积 <b id="v2">–</b></span>
      <span>V/E/F <b id="vr">–</b></span>
    </div>
    <div class="res" id="vi"></div>
    <div class="ctrl" id="ctrl">
      <button id="next">换一个几何体</button>
      <button id="reset">重置视角</button>
    </div>
  </div>
</div>

<script>
(function(){
  const $ = id => document.getElementById(id);
  const fig = $('fig');
  const CX = 160, CY = 150;
  let k = 52, az = 0.6, el = 0.42;
  let drag = false, lx = 0, ly = 0;

  const nf = (v, d) => !Number.isFinite(v) ? '—'
    : (Math.abs(v) < 0.5 * Math.pow(10, -(d === undefined ? 3 : d)) ? 0 : v).toFixed(d === undefined ? 3 : d);
  const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
  const cross = (a, b) => [a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0]];
  const dot = (a, b) => a[0]*b[0] + a[1]*b[1] + a[2]*b[2];
  const len = a => Math.hypot(a[0], a[1], a[2]);

  /* ─── 几何体 ─── */
  function prism(n, r, h){
    const V = [];
    for (let s = 0; s < 2; s++)
      for (let i = 0; i < n; i++){
        const th = -Math.PI / 2 + 2 * Math.PI * i / n;
        V.push([r * Math.cos(th), r * Math.sin(th), s ? h / 2 : -h / 2]);
      }
    const F = [Array.from({length: n}, (_, i) => i).reverse(),
               Array.from({length: n}, (_, i) => n + i)];
    for (let i = 0; i < n; i++) F.push([i, (i + 1) % n, n + (i + 1) % n, n + i]);
    return { V, F };
  }
  function pyramid(n, r, h){
    const V = [];
    for (let i = 0; i < n; i++){
      const th = -Math.PI / 2 + 2 * Math.PI * i / n;
      V.push([r * Math.cos(th), r * Math.sin(th), -h / 2]);
    }
    V.push([0, 0, h / 2]);
    const F = [Array.from({length: n}, (_, i) => i).reverse()];
    for (let i = 0; i < n; i++) F.push([i, (i + 1) % n, n]);
    return { V, F };
  }
  const tetra = () => {
    const s = 1.15;
    return { V: [[s,s,s],[s,-s,-s],[-s,s,-s],[-s,-s,s]],
             F: [[0,1,2],[0,3,1],[0,2,3],[1,3,2]] };
  };
  const tag = n => {
    const a = [], b = [];
    for (let i = 0; i < n; i++){ a.push(String.fromCharCode(65 + i)); b.push(String.fromCharCode(65 + i) + '₁'); }
    return a.concat(b);
  };

  const presets = [
    { name: '正方体', ...prism(4, Math.SQRT2, 2), L: tag(4), note: '棱长 2，体积 8' },
    { name: '正四棱锥', ...pyramid(4, 1.35, 2), L: ['A','B','C','D','P'], note: '底边外接圆半径 1.35，高 2' },
    { name: '正三棱柱', ...prism(3, 1.3, 2), L: tag(3), note: '正三角形底面，棱长 2.25' },
    { name: '正四面体', ...tetra(), L: ['A','B','C','D'], note: '四个面都是正三角形' },
    { name: '圆柱', ...prism(28, 1, 2), L: [], note: 'r=1，h=2，体积 ≈ 2π' },
    { name: '圆锥', ...pyramid(28, 1, 2), L: [], note: 'r=1，h=2，体积 ≈ 2π/3' }
  ];
  let idx = 0, cur = presets[0];

  /* ─── 投影与映射 ─── */
  function rot(p){
    const ca = Math.cos(az), sa = Math.sin(az), ce = Math.cos(el), se = Math.sin(el);
    const x1 = p[0] * ca - p[1] * sa;
    const y1 = p[0] * sa + p[1] * ca;
    return [x1, y1 * se + p[2] * ce, y1 * ce - p[2] * se];   // 屏幕x, 屏幕y, 深度
  }
  const sx = r => CX + k * r[0];
  const sy = r => CY - k * r[1];

  /* ─── 滑块工厂（3D 变体要用，勿删） ─── */
  function mkSlider(label, min, max, step, val, fn){
    const lab = document.createElement('label');
    lab.style.cssText = 'display:flex;align-items:center;gap:6px;font-size:12.5px;color:var(--muted)';
    lab.innerHTML = `${label}<input type="range" name="${label}" min="${min}" max="${max}"
      step="${step}" value="${val}"><b style="color:var(--fg);min-width:38px;text-align:right;
      font-variant-numeric:tabular-nums">${val}</b>`;
    $('ctrl').appendChild(lab);
    const inp = lab.querySelector('input'), out = lab.querySelector('b');
    inp.addEventListener('input', () => { out.textContent = inp.value; fn(+inp.value); });
  }

  function metrics(V, F){
    let vol = 0, area = 0;
    for (const f of F){
      for (let i = 1; i < f.length - 1; i++){
        const a = V[f[0]], b = V[f[i]], c = V[f[i + 1]];
        vol += dot(a, cross(b, c)) / 6;
        area += len(cross(sub(b, a), sub(c, a))) / 2;
      }
    }
    return { vol: Math.abs(vol), area };
  }

  function render(){
    const R = cur.V.map(rot);
    const order = cur.F.map(f => ({ f, d: f.reduce((s, i) => s + R[i][2], 0) / f.length }))
      .sort((p, q) => q.d - p.d);                 // 远的先画

    let s = '';
    for (const o of order){
      const f = o.f;
      const pts = f.map(i => `${sx(R[i]).toFixed(1)},${sy(R[i]).toFixed(1)}`).join(' ');
      const a = R[f[0]], b = R[f[1]], c = R[f[2]];
      const n = cross(sub(b, a), sub(c, a)), nl = len(n) || 1;
      const Lg = [-0.30, 0.55, 0.78];             // 光照固定在相机空间，旋转时不跟着转
      const sh = Math.abs(dot([n[0] / nl, n[1] / nl, n[2] / nl], Lg));
      s += `<polygon points="${pts}" fill="var(--c1)" fill-opacity="${(0.05 + 0.16 * sh).toFixed(3)}"
             stroke="var(--c1)" stroke-width="1.35" stroke-linejoin="round"/>`;
    }
    $('solid').innerHTML = s;

    // 顶点标注：从重心向外偏移，撞上已有标签就沿切线再偏
    const c0 = rot(cur.V.reduce((t, p) => [t[0] + p[0] / cur.V.length,
      t[1] + p[1] / cur.V.length, t[2] + p[2] / cur.V.length], [0, 0, 0]));
    const placed = [];
    let lb = '';
    if (cur.L.length){
      cur.V.forEach((p, i) => {
        const X = sx(R[i]), Y = sy(R[i]);
        let dx = X - sx(c0), dy = Y - sy(c0);
        const dl = Math.hypot(dx, dy) || 1; dx /= dl; dy /= dl;
        let tx = X + 12 * dx, ty = Y + 12 * dy + 4, tries = 0;
        // 前后两面投影到同一点时标签会叠（如 A 与 A₁），阈值 16px、沿径向最多推 5 次
        while (placed.some(q => Math.hypot(q[0] - tx, q[1] - ty) < 22) && tries < 6){
          tx += 11 * dx; ty += 11 * dy; tries++;
        }
        placed.push([tx, ty]);
        lb += `<text class="lbl" x="${tx.toFixed(1)}" y="${ty.toFixed(1)}">${cur.L[i]}</text>`;
      });
    }
    $('labels').innerHTML = lb;

    const E = cur.F.reduce((t, f) => t + f.length, 0) / 2;
    const m = metrics(cur.V, cur.F);
    $('v1').textContent = nf(m.vol, 3);
    $('v2').textContent = nf(m.area, 3);
    $('vr').textContent = `${cur.V.length} / ${E} / ${cur.F.length}`;
    $('vi').textContent = `${cur.name}　欧拉 V−E+F−2 = ${nf(cur.V.length - E + cur.F.length - 2, 6)}　${cur.note}`;
  }

  fig.addEventListener('pointerdown', e => {
    drag = true; lx = e.clientX; ly = e.clientY;
    try { fig.setPointerCapture(e.pointerId); } catch (err) {}   // 旧 Safari 会抛错
    fig.focus({ preventScroll: true });
    e.preventDefault();
  });
  fig.addEventListener('pointermove', e => {
    if (!drag) return;
    az += (e.clientX - lx) * 0.011;
    el = Math.max(-1.4, Math.min(1.4, el + (e.clientY - ly) * 0.011));
    lx = e.clientX; ly = e.clientY; render();
  });
  ['pointerup', 'pointercancel'].forEach(t => fig.addEventListener(t, () => { drag = false; }));
  fig.addEventListener('keydown', e => {
    if (e.key === 'ArrowLeft'){ az -= 0.1; render(); e.preventDefault(); }
    if (e.key === 'ArrowRight'){ az += 0.1; render(); e.preventDefault(); }
    if (e.key === 'ArrowUp'){ el = Math.min(1.4, el + 0.08); render(); e.preventDefault(); }
    if (e.key === 'ArrowDown'){ el = Math.max(-1.4, el - 0.08); render(); e.preventDefault(); }
  });

  $('next').addEventListener('click', () => {
    idx = (idx + 1) % presets.length; cur = presets[idx];
    az = 0.6; el = 0.42; render();
  });
  $('reset').addEventListener('click', () => { az = 0.6; el = 0.42; render(); });

  // ?selftest=1：绕一圈 + 三个仰角，扫 NaN / 非有限坐标
  if (new URLSearchParams(location.search).get('selftest')){
    const az0 = az, el0 = el, bad = [];
    for (const ee of [-1.4, 0, 1.4]) for (let i = 0; i < 24; i++){
      az = az0 + i * Math.PI / 12; el = ee; render();
      ['v1','v2','vr','vi'].forEach(id => {
        const v = $(id).textContent || '';
        if (/NaN|undefined|Infinity|–/.test(v)) bad.push(`${id}=${v} @az${i} el${ee}`);
      });
      cur.V.map(rot).forEach(r => {
        if (!Number.isFinite(sx(r)) || !Number.isFinite(sy(r))) bad.push('坐标非有限');
      });
    }
    az = az0; el = el0; render();
    const pre = document.createElement('pre');
    pre.id = 'selftest';
    pre.textContent = bad.length ? 'FAIL\n' + bad.slice(0, 8).join('\n') : 'PASS';
    pre.style.cssText = 'position:fixed;bottom:0;left:0;background:var(--card,#fff);color:var(--fg,#000);' +
      'border:1px solid var(--line,#ddd);font-size:11px;padding:4px;z-index:9';
    document.body.appendChild(pre);
  }

  render();
})();
</script>
</body>
</html>
```

## 换几何体

`V` 是顶点数组（世界坐标，z 轴朝上），`F` 是面表（顶点索引环，顺序无所谓——着色取绝对值）。
新图形只要写一个返回 `{V, F}` 的函数塞进 `presets`。

## 三条硬规则

1. **法向必须先归一化**，再与 `Lg` 点乘；否则旋转时面会忽明忽暗。
2. **`Lg` 固定在相机空间**（`[-0.30, 0.55, 0.78]`），不要挪到世界坐标。
3. **按面心深度排序**（画家算法），不要按顶点序累加绘制。

## 面数预算（C 系列复用同一引擎时）

| 几何体 | V | F | 说明 |
|---|---|---|---|
| 正方体 | 8 | 6 | 棱长 2，V=8 |
| 正四面体 | 4 | 4 | 棱长 2√2 |
| 圆柱 / 圆锥 | 56 | 30 / 29 | n=28 近似，读数已注明"≈" |
| 球面线框 | — | 12×48 段 | 只画经线，不做遮挡 |

## 变体怎么接

- **E2 / E3 / E4** 直接在本文件上改：保留 `prism / pyramid / rot / sx / sy / metrics / mkSlider`，
  把 `presets` 与 `render()` 换掉，`#ctrl` 里可以追加滑块。
- **E1** 不走本引擎（不需要旋转），走 `10-2d-core.md` 的 2D 骨架，只借 `#extra` 画三组平面投影。
