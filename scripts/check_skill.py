#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""仓库结构检查：CI 与本地共用。用法：python3 scripts/check_skill.py [repo_root]

检查项（任一失败 → 退出码 1）：
  1. SKILL.md frontmatter（首行 ---、name == 目录名、description 长度）
  2. SKILL.md ≤200 行；每份 reference ≤460 行
  3. §1 声明的 reference 全部存在
  4. demo 文件 ↔ demos/README.md 索引 ↔ demos/index.html 的 DATA 三方一致
  5. 所有 HTML 零外链
  6. 无 __MACOSX / .DS_Store / node_modules
  7. (a) 类同义反复残差（6 位小数的差值）必须在读数里写明「仅作实现自检」（C3）
"""
import os, re, sys, json

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
fails, oks = [], []
def ok(m): oks.append(m)
def bad(m): fails.append(m)

skill = os.path.join(ROOT, "SKILL.md")
if not os.path.isfile(skill):
    print("FAIL: 找不到 SKILL.md"); sys.exit(1)
raw = open(skill, encoding="utf-8").read()
lines = raw.splitlines()

# 1 frontmatter
if lines[0].strip() != "---":
    bad("SKILL.md 首行不是 ---")
else:
    ok("首行 ---")
try:
    end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
except StopIteration:
    end = -1; bad("frontmatter 未闭合")
fm = {}
for ln in lines[1:end]:
    m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", ln)
    if m: fm[m.group(1)] = m.group(2)
if fm.get("name") != os.path.basename(ROOT):
    bad(f"name={fm.get('name')!r} 与目录名 {os.path.basename(ROOT)!r} 不一致")
else:
    ok(f"name == 目录名")
d = fm.get("description", "")
if not (20 <= len(d) <= 1024):
    bad(f"description 长度 {len(d)} 不在 20–1024")
else:
    ok(f"description {len(d)} 字符")

# 2 行数
if len(lines) > 200: bad(f"SKILL.md {len(lines)} 行 > 200")
else: ok(f"SKILL.md {len(lines)} 行 ≤ 200")

refdir = os.path.join(ROOT, "references")
refs = sorted(f for f in os.listdir(refdir) if f.endswith(".md"))
for f in refs:
    n = sum(1 for _ in open(os.path.join(refdir, f), encoding="utf-8"))
    if n > 460: bad(f"references/{f} {n} 行 > 460")
if not fails: ok(f"{len(refs)} 份 reference 均 ≤460 行")

# 3 声明文件存在
decl = sorted(set(re.findall(r"`(references/[0-9A-Za-z._-]+\.md)`", raw)))
missing = [x for x in decl if not os.path.isfile(os.path.join(ROOT, x))]
if missing: bad(f"声明但不存在：{missing}")
else: ok(f"声明的 {len(decl)} 个 reference 均存在")

# 4 demo 三方一致
demodir = os.path.join(ROOT, "demos")
htmls = sorted(f for f in os.listdir(demodir)
               if f.endswith(".html") and f != "index.html") if os.path.isdir(demodir) else []
if htmls:
    idx = open(os.path.join(demodir, "README.md"), encoding="utf-8").read()
    miss_idx = [h for h in htmls if f"({h})" not in idx]
    if miss_idx: bad(f"demos/README.md 未收录：{miss_idx}")
    else: ok(f"demos/README.md 收录 {len(htmls)}/{len(htmls)}")
    page = os.path.join(demodir, "index.html")
    if os.path.isfile(page):
        pt = open(page, encoding="utf-8").read()
        miss_page = [h[:-5] for h in htmls if f'"{h}"' not in pt and f"'{h}'" not in pt]
        if miss_page: bad(f"demos/index.html 缺：{miss_page}")
        else: ok("demos/index.html 覆盖全部 demo")
    else:
        bad("缺 demos/index.html")

# 5 外链
net = []
for dp, _, fns in os.walk(ROOT):
    if "/.git" in dp: continue
    for f in fns:
        if not f.endswith(".html"): continue
        t = open(os.path.join(dp, f), encoding="utf-8", errors="ignore").read()
        if re.search(r'(?:src|href)\s*=\s*["\']https?://|@import|url\(\s*https?://', t):
            net.append(os.path.relpath(os.path.join(dp, f), ROOT))
if net: bad(f"含外链的 HTML：{net[:5]}")
else: ok("所有 HTML 零外链")

# 6 垃圾文件
junk = [os.path.relpath(os.path.join(dp, x), ROOT)
        for dp, dns, fns in os.walk(ROOT)
        for x in list(dns) + list(fns)
        if x in ("__MACOSX", ".DS_Store", "node_modules", "Thumbs.db")]
if junk: bad(f"垃圾文件：{junk[:5]}")
else: ok("无垃圾文件")

# 7 C3：(a) 类同义反复残差必须在读数里写明「仅作实现自检」
if htmls:
    miss_c3 = []
    for h in sorted(htmls):
        t = open(os.path.join(demodir, h), encoding="utf-8").read()
        i = t.find("$('vi').textContent")
        if i < 0: continue
        seg = t[i:i + 420]
        # (a) 类特征：6 位小数的差值；含「误差界/理论」的 (b) 类不计
        if not re.search(r"nf\([^)]*-\s*[^)]*,\s*6\)", seg): continue
        if "误差界" in seg or "理论" in seg: continue
        if "仅作实现自检" not in seg: miss_c3.append(h)
    if miss_c3: bad(f"(a) 类残差缺「仅作实现自检」：{miss_c3}")
    else: ok("(a) 类残差均标注「仅作实现自检」")

print(json.dumps({"oks": oks, "fails": fails}, ensure_ascii=False, indent=1))
sys.exit(1 if fails else 0)
