<!-- 载入条件：所有 2D 任务必读。写内核前先抄这份骨架，不要自己搭。3D 任务不要读。 -->

# 2D 骨架

复制下面的 HTML，只替换「内核区」三块：`init0()` / `render()` / 可选 `onPointer()`。
骨架的工具函数、DOM id、selftest 一律不许改。
卡末那行 `setView(26, 26, 160, 150)` 用来替换骨架末尾的 `setView(S, SY, OX, OY)`。

## 完整骨架（可运行）

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>标题</title>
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
  h1{font-size:18px;margin:0 0 6px;line-height:1.4}
  .sub{margin:0 0 14px;color:var(--muted);font-size:13px;line-height:1.6}
  .card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:10px 10px 6px}
  svg{width:100%;height:auto;display:block;touch-action:none;user-select:none;-webkit-user-select:none}
  svg:focus{outline:none}
  svg:focus-visible{outline:2px solid var(--c1);outline-offset:2px}
  .grid line{stroke:var(--line);stroke-width:1}
  .axes line{stroke:var(--muted);stroke-width:1.1;opacity:.55}
  .tick{fill:var(--muted);font-size:9.5px}
  .lbl{fill:var(--fg);font-size:12px}
  .lbl,.tick{paint-order:stroke;stroke:var(--card);stroke-width:3px;stroke-linejoin:round}
  .locus{fill:none;stroke:var(--c3);stroke-width:1.8;opacity:.92}
  .s1{fill:none;stroke:var(--c1);stroke-width:2.4;stroke-linecap:round}
  .s2{fill:none;stroke:var(--c2);stroke-width:2.4;stroke-linecap:round}
  .dash{fill:none;stroke:var(--muted);stroke-width:1.2;stroke-dasharray:4 4;opacity:.85}
  .dot{fill:var(--fg)} .cdot{fill:var(--c3)}
  .handle{cursor:grab} svg.dragging .handle{cursor:grabbing}
  .out{display:flex;flex-wrap:wrap;gap:4px 18px;justify-content:center;margin-top:9px;
       font-size:13px;font-variant-numeric:tabular-nums}
  .res{margin-top:6px;text-align:center;font-size:11.5px;color:var(--muted);
       font-variant-numeric:tabular-nums}
  .ctrl{display:flex;flex-wrap:wrap;gap:6px 10px;justify-content:center;margin-top:10px}
  button{font:inherit;font-size:12.5px;padding:6px 14px;border-radius:999px;border:1px solid var(--line);
         background:var(--card);color:var(--fg);cursor:pointer}
  button[aria-pressed="true"]{border-color:var(--c1);color:var(--c1);font-weight:600}
  .sl{display:flex;align-items:center;gap:6px;font-size:12.5px;color:var(--muted)}
  .sl b{color:var(--fg);font-weight:600;min-width:36px;text-align:right;
        font-variant-numeric:tabular-nums}
  .sl input{width:104px;accent-color:var(--c1)}
  .proof{margin-top:20px;font-size:13.5px;line-height:1.75}
  .proof h2{font-size:13px;margin:0 0 6px;color:var(--muted);font-weight:600}
  .eq{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:12.5px;background:var(--tint);
      border-radius:8px;padding:8px 10px;margin:7px 0;overflow-x:auto}
  @media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
</style>
</head>
<body>
<div class="wrap">
  <h1>标题</h1>
  <p class="sub">操作提示：拖什么、看什么不变。</p>

  <div class="card">
    <svg id="fig" viewBox="0 0 320 250" tabindex="0" role="application"
         aria-label="交互图：拖动或用方向键调整，读数在图下方">
      <g class="grid" id="grid"></g>
      <g class="axes" id="axes"></g>
      <g id="ticks"></g>
      <g id="extra"></g>
      <g id="ph" class="handle"><circle r="16" fill="transparent"/></g>
    </svg>
    <div class="out">
      <span><b style="color:var(--c1)">━</b> v1 = <b id="v1">–</b></span>
      <span><b style="color:var(--c2)">━</b> v2 = <b id="v2">–</b></span>
      <span><b style="color:var(--c3)">●</b> vr = <b id="vr">–</b></span>
    </div>
    <div class="res" id="vi">–</div>
    <div class="ctrl" id="ctrl">
      <button id="play" aria-pressed="false">自动演示</button>
      <button id="reset">重置</button>
    </div>
  </div>

  <div class="proof">
    <h2>为什么</h2>
    <div class="eq">…</div>
  </div>
</div>

<script>
(function(){
  /* ─── 骨架：这段到「内核区」之前一律不许改 ─── */
  const W = 320, H = 250;
  let S = 34, SY = 34, OX = 70, OY = 125;
  const px = x => OX + S * x, py = y => OY - SY * y;
  const $ = id => document.getElementById(id);
  const fig = $('fig');

  const st = { t: 0.8, range: [-3, 3] };
  let ANGLE_C = { x: 0, y: 0 };        // 极角拖动的中心，内核可改
  let drag = false, playing = false, raf = 0, last = 0;
  const SL = [];                       // 滑块登记表，selftest / reset 用

  const nf = (v, d) => {
    const n = d === undefined ? 3 : d;
    if (!Number.isFinite(v)) return '—';
    return (Math.abs(v) < 0.5 * Math.pow(10, -n) ? 0 : v).toFixed(n);
  };
  const seg = (id, x1, y1, x2, y2) => {
    const e = $(id); if (!e) return;
    e.setAttribute('x1', px(x1)); e.setAttribute('y1', py(y1));
    e.setAttribute('x2', px(x2)); e.setAttribute('y2', py(y2));
  };
  const toMath = e => {
    const m = fig.getScreenCTM(); if (!m) return { x: 0, y: 0 };
    const q = new DOMPoint(e.clientX, e.clientY).matrixTransform(m.inverse());
    return { x: (q.x - OX) / S, y: (OY - q.y) / SY };
  };
  const nice = raw => {
    const p = Math.pow(10, Math.floor(Math.log10(raw))), n = raw / p;
    return (n <= 1 ? 1 : n <= 2 ? 2 : n <= 5 ? 5 : 10) * p;
  };

  function paintFrame(){
    const xL = (6 - OX) / S, xR = (W - 6 - OX) / S;
    const yB = (OY - (H - 6)) / SY, yT = (OY - 6) / SY;
    const dx = nice(Math.max((xR - xL) / 8, 1e-6));
    const dy = nice(Math.max((yT - yB) / 6, 1e-6));
    const g = [], tk = [], axisY = py(0), axisX = px(0);
    for (let x = Math.ceil(xL / dx) * dx; x <= xR + 1e-9; x += dx){
      g.push(`<line x1="${px(x)}" y1="6" x2="${px(x)}" y2="${H - 6}"/>`);
      if (Math.abs(x) > 1e-9 && axisY > 14 && axisY < H - 4)
        tk.push(`<text class="tick" x="${px(x)}" y="${axisY + 12}" text-anchor="middle">${+x.toFixed(2)}</text>`);
    }
    for (let y = Math.ceil(yB / dy) * dy; y <= yT + 1e-9; y += dy){
      if (Math.abs(y) < 1e-9) continue;
      g.push(`<line x1="6" y1="${py(y)}" x2="${W - 6}" y2="${py(y)}"/>`);
      if (axisX > 20 && axisX < W - 4)
        tk.push(`<text class="tick" x="${axisX - 7}" y="${py(y) + 3.4}" text-anchor="end">${+y.toFixed(2)}</text>`);
    }
    $('grid').innerHTML = g.join('');
    $('ticks').innerHTML = tk.join('');
    const ax = [];
    if (axisY > 4 && axisY < H - 4) ax.push(`<line x1="6" y1="${axisY}" x2="${W - 6}" y2="${axisY}"/>`);
    if (axisX > 4 && axisX < W - 4) ax.push(`<line x1="${axisX}" y1="6" x2="${axisX}" y2="${H - 6}"/>`);
    $('axes').innerHTML = ax.join('');
  }
  function setView(s, sy, ox, oy){
    S = s; SY = (sy === undefined || sy === null) ? s : sy;
    OX = ox; OY = oy; paintFrame();
  }

  function mkSlider(label, min, max, step, val, fn){
    // 浏览器会把拇指吸附到最近格点；这里让「拇指 / 标签 / 内核变量」三处用同一个 v0
    const sp = +step > 0 ? +step : 0;
    const v0 = +(sp > 0
      ? Math.max(+min, Math.min(+max, +min + Math.round((val - min) / sp) * sp))
      : +val).toFixed(6);
    const lab = document.createElement('label');
    lab.className = 'sl';
    lab.innerHTML = `${label}<input type="range" name="${label}" min="${min}" max="${max}"
                     step="${step}" value="${v0}"><b>${v0}</b>`;
    $('ctrl').appendChild(lab);
    const inp = lab.querySelector('input'), out = lab.querySelector('b');
    SL.push({ inp, out, init: v0, fn });
    inp.addEventListener('input', () => {
      const raw = +inp.value;
      const fix = fn(raw);                 // 内核可返回修正值（如把 a=0 夹到 0.05）
      out.textContent = inp.value;
      if (typeof fix === 'number' && fix !== raw){   // 修正值回写，避免"标签 0 / 模型 0.05"
        inp.value = String(+fix.toFixed(6));
        out.textContent = inp.value;
      }
    });
  }
  const hideGrid = () => ['grid', 'axes', 'ticks'].forEach(id => {
    const e = $(id); if (e) e.style.display = 'none';
  });

  function curvePath(f, x0, x1, n){
    n = n || 240;
    let d = '', pen = false;
    for (let i = 0; i <= n; i++){
      const x = x0 + (x1 - x0) * i / n, y = f(x);
      if (!Number.isFinite(y) || Math.abs(y) > 1e5){ pen = false; continue; }
      d += (pen ? 'L' : 'M') + px(x).toFixed(2) + ' ' + py(y).toFixed(2);
      pen = true;
    }
    return d;
  }

  function angleAt(e){
    if (!fig.getScreenCTM()) return st.t;
    const p = toMath(e);
    return Math.atan2(p.y - ANGLE_C.y, p.x - ANGLE_C.x);   // 数学坐标里算，S≠SY 也不歪
  }

  fig.addEventListener('pointerdown', e => {
    if (e.pointerType === 'mouse' && e.button !== 0) return;   // 右键/中键不拖
    pause(); drag = true;
    try { fig.setPointerCapture(e.pointerId); } catch (err) {}   // 旧 Safari 会抛错，否则 drag 卡死
    fig.classList.add('dragging'); fig.focus({ preventScroll: true });
    if (typeof onPointer === 'function') onPointer(e); else st.t = angleAt(e);
    render(); e.preventDefault();
  });
  fig.addEventListener('pointermove', e => {
    if (!drag) return;
    if (typeof onPointer === 'function') onPointer(e); else st.t = angleAt(e);
    render();
  });
  ['pointerup', 'pointercancel'].forEach(t => fig.addEventListener(t, () => {
    drag = false; fig.classList.remove('dragging');
  }));
  fig.addEventListener('keydown', e => {
    const base = st.kb || 0.04;                 // 整数索引的卡在 init0 里写 st.kb = 1
    const step = e.shiftKey ? base / 4 : base;
    // →/↑ 增加，←/↓ 减少：t 是横坐标或项号时，方向键才符合直觉
    if (e.key === 'ArrowRight' || e.key === 'ArrowUp'){ st.t += step; render(); e.preventDefault(); }
    if (e.key === 'ArrowLeft' || e.key === 'ArrowDown'){ st.t -= step; render(); e.preventDefault(); }
  });

  function frame(ts){
    if (!playing) return;
    const dt = last ? Math.min((ts - last) / 1000, 0.05) : 0;
    last = ts;
    const lo = st.range ? st.range[0] : -Math.PI, hi = st.range ? st.range[1] : Math.PI;
    const span = hi - lo;
    if (span > 1e-9)                    // 负余数会跳到区间外，先归一化再取模
      st.t = lo + (((st.t - lo + dt * 0.8) % span) + span) % span;
    if (typeof onTick === 'function') onTick(dt);
    render(); raf = requestAnimationFrame(frame);
  }
  function play(){
    if (playing || !st.range) return;
    // 手动点"自动演示"是用户显式动作，reduced-motion 只约束"自启"，不拦手动
    playing = true; last = 0;
    $('play').textContent = '暂停'; $('play').setAttribute('aria-pressed', 'true');
    raf = requestAnimationFrame(frame);
  }
  function pause(){
    if (!playing) return;
    playing = false; cancelAnimationFrame(raf);
    $('play').textContent = '自动演示'; $('play').setAttribute('aria-pressed', 'false');
  }
  function resetAll(){
    pause();
    SL.forEach(s => { s.inp.value = String(s.init); s.out.textContent = String(s.init); });
    init0();
    SL.forEach(s => s.fn(s.init));
    if ($('play')) $('play').style.display = st.range ? '' : 'none';
    render();
  }
  $('play').addEventListener('click', () => playing ? pause() : play());
  $('reset').addEventListener('click', resetAll);

  /* ─── 自检：?selftest=1 ─── */
  function selftest(){
    const t0 = st.t;
    const FAIL = [], WARN = [];
    const probe = tag => ['v1','v2','vr','vi'].forEach(id => {
      const e = $(id); if (!e) return;
      const v = e.textContent || '';
      if (/NaN|undefined|Infinity|–/.test(v)) FAIL.push(`${tag} #${id}=${v}`);   // – 是占位符没被覆盖
      else if (/—/.test(v))                   WARN.push(`${tag} #${id}=${v}`);   // — 是合法退化读数
    });
    const sweepT = tag => {
      if (!st.range) { render(); probe(tag); return; }
      const lo = st.range[0], hi = st.range[1];
      for (let j = 0; j <= 12; j++){
        st.t = lo + (hi - lo) * j / 12; render(); probe(`${tag} t=${j}`);
      }
      st.t = t0;
    };
    SL.forEach(s => {
      const lo = +s.inp.min, hi = +s.inp.max, sp = +s.inp.step || 0;
      for (let i = 0; i <= 4; i++){
        let v = lo + (hi - lo) * i / 4;
        if (sp > 0)                      // 按步长吸附，别把 step=1 的滑块扫成 2.25
          v = Math.min(hi, lo + Math.round((v - lo) / sp) * sp);
        s.inp.value = String(v); s.out.textContent = String(v); s.fn(v);
        sweepT(`${s.inp.name}=${v}`);
      }
    });
    resetAll();                                  // 走一遍真正的复位路径
    const drift = ['v1','v2','vr','vi'].filter((id, i) => {
      const e = $(id); return (e ? e.textContent : '') !== BOOT[i];
    });
    if (drift.length) FAIL.push('reset 漂移: ' + drift.join(','));
    const pre = document.createElement('pre');
    pre.id = 'selftest';
    pre.textContent = (FAIL.length ? 'FAIL\n' + FAIL.slice(0, 8).join('\n') + '\n' : 'PASS\n') +
                      (WARN.length ? `WARN ${WARN.length} 处退化读数\n` + WARN.slice(0, 4).join('\n') : '');
    pre.style.cssText = 'position:fixed;bottom:0;left:0;z-index:9;background:var(--card,#fff);' +
                        'color:var(--fg,#000);border:1px solid var(--line,#ddd);' +
                        'font-size:11px;padding:4px;pointer-events:none';
    document.body.appendChild(pre);
  }

  /* ═══════════ 内核区：只替换下面三块 ═══════════ */
  function init0(){ st.t = 0.8; st.range = [-3, 3]; }
  function render(){
    const t = st.t, y = Math.sin(t), k = Math.cos(t);
    $('extra').innerHTML =
      `<path class="locus" d="${curvePath(Math.sin, -6.4, 6.4, 300)}"/>` +
      `<line class="s1" x1="${px(t - 1)}" y1="${py(y - k)}" x2="${px(t + 1)}" y2="${py(y + k)}"/>` +
      `<circle class="cdot" cx="${px(t)}" cy="${py(y)}" r="5"/>`;
    $('v1').textContent = nf(y);
    $('v2').textContent = nf(k);
    $('vr').textContent = nf(t, 2);
    $('vi').textContent = `残差 sin²+cos²−1 = ${nf(y * y + k * k - 1, 6)}（恒等式，仅作实现自检）`;
  }
  /* ═══════════ 内核区结束 ═══════════ */

  setView(S, SY, OX, OY);
  init0();
  if (!st.range && $('play')) $('play').style.display = 'none';
  render();
  const BOOT = ['v1','v2','vr','vi'].map(id => { const e = $(id); return e ? e.textContent : ''; });
  if (new URLSearchParams(location.search).get('selftest')) selftest();
})();
</script>
</body>
</html>
```

## 契约（内核可以依赖的一切）

```
/* DOM （骨架保证存在，内核不许增删）
 *   #fig #grid #axes #ticks #extra #ph #v1 #v2 #vr #vi #ctrl #play #reset
 *   #ph 只是 16px 透明热区（不可见）；要显示的点请在 #extra 里画
 * 工具
 *   px(x) py(y)                         数学坐标 → 屏幕
 *   S SY OX OY                         当前缩放与原点
 *   nf(v,d)                             统一数字格式（退化返回 '—'）
 *   seg(id,x1,y1,x2,y2)                 设置 <line id> 的端点
 *   toMath(e)                           指针 → 数学坐标（唯一反变换入口）
 *   setView(S,SY,OX,OY)                 改尺度（自动重画网格）
 *   mkSlider(label,min,max,step,val,fn)  造滑块，值变时调 fn(v)（自动登记，reset/selftest 会复位）
 *                                       val 会吸附到步长格点，传 1.15 / step 0.02 → 实际 1.14
 *                                       fn 返回数字时视为"修正值"，回写滑块与标签
 *                                       （如 a∈[−2,2] 收到 0，返回 ±0.05 防止退化成一次函数）
 *   curvePath(f,x0,x1,n)                函数曲线 path（自动跳过断点）
 *   hideGrid()                          隐藏网格与刻度（不用坐标系的卡在 init0 里调）
 *   $ (getElementById) pause() play()
 *   ANGLE_C                             极角拖动中心，默认 {x:0,y:0}
 * 状态
 *   st = { t:<number>, range:[lo,hi]|null, kb?:<number> }
 *   st.kb 可选：方向键步长（默认 0.04，Shift 取 1/4）；t 是整数索引时设 1
 *   可自由追加字段（st.C = {x,y}），render() 只读 st
 * 内核必须实现
 *   render()              纯函数：只读 st，只写 DOM
 *   init0()               把 st 与内核变量恢复初值（不调 render）；纯滑块卡写 st.range = null
 * 内核可选
 *   function onPointer(e) 覆盖默认极角拖动；必须用函数声明，不能 const
 *   function onTick(dt)   可选，自动演示每帧调用一次（在 render 之前）；可夹紧 st.t 或推进滑块参数，
 *                         推进滑块参数时须同步该滑块的 input.value 与 <b>
 */
```

## 内嵌精简版（聊天里直接显示用）

差异：无 `<style>`、颜色写死 hex、四个读数槽压成一段文案、不提供 `?selftest=1`。

```html
<svg id="g" viewBox="0 0 320 250" style="width:100%;display:block;touch-action:none"
     role="img" aria-label="拖动点观察">
  <g id="grid" stroke="#e2e8f2" stroke-width="1" opacity=".55"></g>
  <g id="extra"></g>
  <g id="ph" style="cursor:grab"><circle r="16" fill="transparent"/></g>
</svg>
<div id="out" style="text-align:center;font-size:13px;font-variant-numeric:tabular-nums"></div>
<div id="res" style="text-align:center;font-size:11.5px;color:#68748a;
     font-variant-numeric:tabular-nums"></div>
<script>
(function(){
  const g = document.getElementById('g');
  const S = 34, SY = 34, OX = 70, OY = 125;
  const px = x => OX + S * x, py = y => OY - SY * y;
  const st = { t: 0.6 };
  let grid = '';
  for (let i = -2; i <= 6; i++) grid += `<line x1="${px(i)}" y1="8" x2="${px(i)}" y2="242"/>`;
  for (let j = -3; j <= 3; j++) grid += `<line x1="8" y1="${py(j)}" x2="314" y2="${py(j)}"/>`;
  document.getElementById('grid').innerHTML = grid;

  function render(){                      /* ← 内核区，替换这里 */
    const x = st.t, y = Math.sin(x), k = Math.cos(x);
    let d = '';                            // 正弦曲线：必须逐点采样，单点 M 画不出线
    for (let i = 0; i <= 200; i++){
      const u = -6.4 + 12.8 * i / 200;
      d += (i ? 'L' : 'M') + px(u).toFixed(2) + ' ' + py(Math.sin(u)).toFixed(2);
    }
    document.getElementById('extra').innerHTML =
      `<path d="M6 ${py(0)}H314" stroke="#9aa5b8" stroke-width="1.1"/>` +
      `<path d="${d}" fill="none" stroke="#0e9f6e" stroke-width="1.8"/>` +
      `<line x1="${px(x - 1)}" y1="${py(y - k)}" x2="${px(x + 1)}" y2="${py(y + k)}"
             stroke="#2563eb" stroke-width="2.4" stroke-linecap="round"/>` +
      `<circle cx="${px(x)}" cy="${py(y)}" r="5" fill="#0e9f6e"/>`;
    document.getElementById('out').textContent = `sin = ${y.toFixed(3)}　cos = ${k.toFixed(3)}`;
    document.getElementById('res').textContent = `残差 sin²+cos²−1 = ${(y*y+k*k-1).toFixed(6)}`;
  }

  function angleAt(e){
    const m = g.getScreenCTM(); if (!m) return st.t;
    const q = new DOMPoint(e.clientX, e.clientY).matrixTransform(m.inverse());
    return Math.atan2(OY - q.y, q.x - OX);
  }
  g.addEventListener('pointerdown', e => {
    try { g.setPointerCapture(e.pointerId); } catch (err) {}   // 旧 Safari 会抛
    st.t = angleAt(e); render(); e.preventDefault();
  });
  g.addEventListener('pointermove', e => {
    if (g.hasPointerCapture(e.pointerId)){ st.t = angleAt(e); render(); }
  });
  g.setAttribute('tabindex', '0');
  g.addEventListener('keydown', e => {
    if (e.key === 'ArrowLeft' || e.key === 'ArrowUp'){ st.t += 0.04; render(); e.preventDefault(); }
    if (e.key === 'ArrowRight' || e.key === 'ArrowDown'){ st.t -= 0.04; render(); e.preventDefault(); }
  });
  new ResizeObserver(() => {
    g.style.height = Math.min(g.clientWidth * 250 / 320, window.innerHeight * 0.5) + 'px';
  }).observe(g.parentElement);
  render();
})();
</script>
```

## 可选 helper（需要才抄，不默认加载）

```js
// 曲线上动点：拖动时吸附最近采样点（C19 / C15 这类"点必须在曲线上"的卡）
function makeSnap(f, x0, x1, n){
  n = n || 400;
  const pts = [];
  for (let i = 0; i <= n; i++){
    const x = x0 + (x1 - x0) * i / n; pts.push({ x, y: f(x) });
  }
  return ev => {
    const q = new DOMPoint(ev.clientX, ev.clientY).matrixTransform(fig.getScreenCTM().inverse());
    let best = pts[0], bd = Infinity;
    for (const p of pts){
      const dd = (px(p.x) - q.x) ** 2 + (py(p.y) - q.y) ** 2;
      if (dd < bd){ bd = dd; best = p; }
    }
    return best.x;
  };
}
```
