#!/usr/bin/env python3
"""Independent placement checker for H743_FC.

Reads the SAVED .kicad_pcb file directly (no KiCad needed, stdlib only)
and prints PASS/FAIL for every placement rule.

Usage:  python fc_check.py path/to/H743_FC.kicad_pcb [--csv out.csv]
Exit code 0 = all checks pass, 1 = at least one failure.
"""
import sys, os, math, re, time, csv

# ---------------------------------------------------------------- parser
def parse_sexp(text):
    tok = re.compile(r'\(|\)|"(?:[^"\\]|\\.)*"|[^\s()]+')
    stack, cur = [], []
    for m in tok.finditer(text):
        t = m.group(0)
        if t == '(':
            stack.append(cur); cur = []
        elif t == ')':
            done = cur; cur = stack.pop(); cur.append(done)
        else:
            cur.append(t[1:-1] if t.startswith('"') else t)
    return cur[0]

def kids(node, name):
    return [x for x in node if isinstance(x, list) and x and x[0] == name]

def kid(node, name):
    k = kids(node, name)
    return k[0] if k else None

def num(x):
    return float(x)

# ---------------------------------------------------------------- load
def load(path):
    root = parse_sexp(open(path, encoding='utf-8').read())
    # board outline from Edge.Cuts
    xs, ys = [], []
    for g in root:
        if isinstance(g, list) and g and str(g[0]).startswith('gr_'):
            lay = kid(g, 'layer')
            if lay and lay[1] == 'Edge.Cuts':
                for k in ('start', 'end', 'center', 'mid'):
                    p = kid(g, k)
                    if p: xs.append(num(p[1])); ys.append(num(p[2]))
                pts = kid(g, 'pts')
                if pts:
                    for xy in kids(pts, 'xy'):
                        xs.append(num(xy[1])); ys.append(num(xy[2]))
    ox, oy = min(xs), min(ys)
    W, H = max(xs) - ox, max(ys) - oy
    fps = {}
    for fp in kids(root, 'footprint'):
        at = kid(fp, 'at')
        x, y = num(at[1]), num(at[2])
        rot = num(at[3]) if len(at) > 3 else 0.0
        side = 'B' if kid(fp, 'layer')[1].startswith('B.') else 'F'
        ref = None
        for p in kids(fp, 'property'):
            if p[1] == 'Reference': ref = p[2]
        if ref is None:
            fr = kid(fp, 'fp_text')
            ref = fr[2] if fr else '?'
        attrs = kid(fp, 'attr')
        dnp = bool(attrs and 'dnp' in attrs)
        r = math.radians(-rot)
        pads = []
        for pd in kids(fp, 'pad'):
            pa = kid(pd, 'at'); px, py = num(pa[1]), num(pa[2])
            sz = kid(pd, 'size'); sx, sy = (num(sz[1]), num(sz[2])) if sz else (0, 0)
            ax = x + px * math.cos(r) - py * math.sin(r)
            ay = y + px * math.sin(r) + py * math.cos(r)
            n = kid(pd, 'net')
            pads.append(dict(num=str(pd[1]), x=ax - ox, y=ay - oy,
                             r=min(sx, sy) / 2, net=(n[2] if n and len(n) > 2 else None)))
        fps[ref] = dict(ref=ref, x=x - ox, y=y - oy, rot=rot, side=side, dnp=dnp, pads=pads)
    vias = []
    for v in kids(root, 'via'):
        at = kid(v, 'at'); n = kid(v, 'net')
        vias.append((num(at[1]) - ox, num(at[2]) - oy, n[1] if n else None))
    return fps, vias, W, H

# ---------------------------------------------------------------- rules
# cap: (IC ref, IC pin, max gap mm, side rule)  side rule: 'same' or 'under_ok'
CAPS = {
 'C101':('U101','11',1,'under_ok'),'C102':('U101','27',1,'under_ok'),
 'C103':('U101','50',1,'under_ok'),'C104':('U101','75',1,'under_ok'),
 'C105':('U101','100',1,'under_ok'),'C106':('U101','100',3,'under_ok'),
 'C107':('U101','48',1,'under_ok'),'C108':('U101','73',1,'under_ok'),
 'C109':('U101','21',1,'under_ok'),'C110':('U101','21',1,'under_ok'),
 'C111':('U101','20',1,'under_ok'),'C112':('U101','20',1,'under_ok'),
 'C115':('U101','14',1,'under_ok'),'C328':('U101','15',2,'under_ok'),
 'C329':('U101','16',2,'under_ok'),
 'C113':('Y101','1',1,'same'),'C114':('Y101','3',1,'same'),
 'C207':('U204','8',1,'same'),'C208':('U204','8',1,'same'),'C209':('U204','5',1,'same'),
 'C201':('U201','4',1,'same'),'C202':('U201','1',1,'same'),
 'C210':('U205','5',1,'same'),'C211':('U205','8',1,'same'),
 'C203':('U202','4',1,'same'),'C204':('U202','1',1,'same'),
 'C212':('U206','6',1,'same'),'C213':('U206','8',1,'same'),
 'C214':('U207','1',1,'same'),'C215':('U207','10',1,'same'),
 'C205':('U203','4',1,'same'),'C206':('U203','1',1,'same'),
 'C302':('U301','1',3,'under_ok'),'C303':('U301','1',1,'same'),'C304':('U301','4',1,'same'),
 'C305':('L301','2',3,'same'),'C306':('L301','2',3,'same'),'C307':('L301','2',3,'same'),
 'C310':('U302','1',3,'under_ok'),'C311':('U302','1',1,'same'),'C312':('U302','4',1,'same'),
 'C313':('L302','2',3,'same'),'C314':('L302','2',3,'same'),'C315':('L302','2',3,'same'),
 'C316':('L302','2',3,'same'),'C330':('L302','2',3,'same'),'C331':('L302','2',3,'same'),
 'C319':('Q302','3',3,'same'),
 'C502':('U502','3',1,'same'),'C503':('U502','21',1,'same'),'C504':('U502','24',1,'same'),
 'C505':('U502','3',3,'same'),'C506':('U502','19',2,'same'),'C508':('U502','22',2,'same'),
 'C509':('U502','26',3,'same'),'C510':('U502','25',3,'same'),'C507':('U503','5',1,'same'),
 'C501':('U501','8',1,'same'),
 'C320':('U303','3',1,'same'),'C322':('U303','2',1,'same'),'C321':('U303','6',1,'same'),
 'C323':('U304','3',1,'same'),'C325':('U304','2',1,'same'),'C324':('U304','6',1,'same'),
 'C326':('U305','1',1,'same'),'C327':('U305','5',3,'same'),
 'C603':('U602','5',1,'same'),'C401':('F401','2',3,'same'),
}
NET_TARGETS = [('USB_D', 12), ('UART', 15), ('SPI2', 12), ('SPI3', 12),
               ('OSD_CS', 12), ('FLASH_CS', 12)]
def k_motor(n):
    return re.fullmatch(r'/M[1-8]', n) is not None

def pad_gap(a, b):
    d = math.hypot(a['x'] - b['x'], a['y'] - b['y'])
    return max(0.0, d - a['r'] - b['r'])

def main():
    path = sys.argv[1]
    out_csv = sys.argv[sys.argv.index('--csv') + 1] if '--csv' in sys.argv else None
    fps, vias, W, H = load(path)
    rows, fails = [], 0
    def rec(group, item, value, limit, ok, note=''):
        nonlocal fails
        fails += (not ok)
        rows.append([group, item, value, limit, 'PASS' if ok else 'FAIL', note])

    mt = time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(os.path.getmtime(path)))
    print(f'File: {path}\nSaved: {mt}\nBoard: {W:.2f} x {H:.2f} mm\n')

    # 1. every footprint inside outline
    for ref, f in fps.items():
        if ref.startswith('H') or not f['pads']: continue
        inside = all(-0.01 <= p['x'] <= W + 0.01 and -0.01 <= p['y'] <= H + 0.01 for p in f['pads'])
        if not inside:
            rec('outline', ref, f"({f['x']:.1f},{f['y']:.1f})", 'inside', False, 'pad outside board')

    # 2. caps
    for cap, (ic, pin, lim, rule) in CAPS.items():
        c, i = fps.get(cap), fps.get(ic)
        if not c or not i:
            rec('cap', cap, 'missing', lim, False, f'{cap} or {ic} not on board'); continue
        ip = [p for p in i['pads'] if p['num'] == pin]
        if not ip:
            rec('cap', cap, '?', lim, False, f'{ic} pin {pin} not found'); continue
        ip = ip[0]
        cp = [p for p in c['pads'] if p['net'] == ip['net']] or c['pads']
        g = min(pad_gap(p, ip) for p in cp)
        side_ok = (c['side'] == i['side']) or rule == 'under_ok'
        note = f"cap {c['side']} / {ic} {i['side']}" + ('' if side_ok else ' — must be same side')
        if c['dnp']: note += ' (DNP)'
        ok = (g <= lim and side_ok) or c['dnp']
        rec('cap', f'{cap}->{ic}.{pin}', f'{g:.2f}', lim, ok, note)

    # 3. MCU net lengths (Manhattan to farthest endpoint)
    u = fps.get('U101')
    if u:
        for p in u['pads']:
            n = p['net'] or ''
            tgt = next((t for k, t in NET_TARGETS if k in n), None)
            if k_motor(n): tgt = 15
            if tgt is None or 'GND' in n: continue
            ends = [q for r, f in fps.items() if r != 'U101' and not f['dnp']
                    for q in f['pads'] if q['net'] == n]
            if not ends: continue
            L = max(abs(q['x'] - p['x']) + abs(q['y'] - p['y']) for q in ends)
            rec('net', n, f'{L:.1f}', tgt, L <= tgt)

    # 4. buck switch nodes
    for ic, L in (('U301', 'L301'), ('U302', 'L302')):
        a, b = fps.get(ic), fps.get(L)
        if a and b:
            sw = [p for p in a['pads'] if p['net'] and 'SW' in p['net']]
            if sw:
                lp = [q for q in b['pads'] if q['net'] == sw[0]['net']]
                d = min(abs(q['x'] - s['x']) + abs(q['y'] - s['y']) for q in lp for s in sw)
                rec('buck', f'{ic} SW node', f'{d:.1f}', 3, d <= 3,
                    f"{ic} {a['side']} / {L} {b['side']}")

    # 5. IMUs near centre, keep-outs
    cx, cy = W / 2, H / 2
    for imu in ('U204', 'U205'):
        f = fps.get(imu)
        if f:
            d = math.hypot(f['x'] - cx, f['y'] - cy)
            rec('imu', f'{imu} to centre', f'{d:.1f}', 6, d <= 6, f['side'])
    for s in ('U204', 'U205', 'U206', 'U207', 'Y501'):
        f = fps.get(s)
        if not f: continue
        for n in ('L301', 'L302', 'U301', 'U302'):
            g = fps.get(n)
            if g:
                d = math.hypot(f['x'] - g['x'], f['y'] - g['y'])
                rec('keepout', f'{s} to {n}', f'{d:.1f}', 8, d >= 8)

    # 6. under the MCU (bottom) — no switching parts
    if u:
        xs = [p['x'] for p in u['pads']]; ys = [p['y'] for p in u['pads']]
        for r, f in fps.items():
            if f['side'] != u['side'] and min(xs) <= f['x'] <= max(xs) and min(ys) <= f['y'] <= max(ys):
                bad = r.startswith('L3') or r in ('U301', 'U302') or r in (
                    'C305','C306','C307','C313','C314','C315','C316','C330','C331')
                if bad: rec('under_mcu', r, 'under MCU', 'none', False, 'switching part under MCU')

    # print
    w = max(len(r[1]) for r in rows) if rows else 10
    for g in ('outline', 'cap', 'net', 'buck', 'imu', 'keepout', 'under_mcu'):
        sel = [r for r in rows if r[0] == g]
        if not sel: continue
        p = sum(r[4] == 'PASS' for r in sel)
        print(f'== {g}: {p}/{len(sel)} pass')
        for r in sel:
            if r[4] == 'FAIL':
                print(f'   FAIL {r[1]:<{w}} {r[2]:>8} (limit {r[3]}) {r[5]}')
    print(f'\nTOTAL: {len(rows) - fails}/{len(rows)} pass, {fails} fail')
    if out_csv:
        with open(out_csv, 'w', newline='') as fh:
            cw = csv.writer(fh); cw.writerow(['group','item','value','limit','result','note'])
            cw.writerows(rows)
        print(f'CSV: {out_csv}')
    sys.exit(1 if fails else 0)

if __name__ == '__main__':
    main()
