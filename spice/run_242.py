"""Exercise the live Model 242 schematic. Run with Python 3.10+."""
import argparse
import csv
import itertools
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import uuid

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
LIB = HERE / 'models'
KICAD = os.getenv('KICAD_CLI') or shutil.which('kicad-cli') or r'C:\Program Files\KiCad\10.0\bin\kicad-cli.exe'
NG = (os.getenv('NGSPICE_EXE') or shutil.which('ngspice') or
      ROOT.parent / 'triton_540/spice/runtime/ngspice-46/bin/ngspice_con.exe')


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def save(name, headings, rows):
    with (work / (name + '.csv')).open('w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(headings.split())
        writer.writerows(rows)


def run(deck, commands, vectors=None):
    output = work / 'data.txt'
    output.unlink(missing_ok=True)
    if vectors:
        commands += '\nset wr_singlescale\nset numdgt=12\nwrdata data.txt ' + vectors
    path = work / 'test.cir'
    path.write_text(deck + '\n.control\n' + commands + '\nquit\n.endc\n.end\n')
    proc = subprocess.run([NG, '-b', path], cwd=work, capture_output=True,
                          text=True, errors='replace', timeout=45)
    log = proc.stdout + '\n' + proc.stderr
    require(not proc.returncode and not re.search(
        'error:|analysis aborted|timestep too small|fatal error', log, re.I), log[-1500:])
    if not vectors:
        return log
    require(output.exists(), log[-1500:])
    data = [list(map(float, line.split())) for line in output.read_text().splitlines()]
    require(data and all(math.isfinite(v) for row in data for v in row), log[-1500:])
    return data


def include(name):
    return f'.include "{(LIB / name).as_posix()}"\n'


def export(args):
    path = work / '242.cir'
    proc = subprocess.run([KICAD, 'sch', 'export', 'netlist', '--format', 'spice',
                           '-o', path, ROOT / '242_remote_vfo.kicad_sch'],
                          cwd=ROOT, capture_output=True, text=True, errors='replace')
    require(not proc.returncode and path.exists(), proc.stderr[-1000:])
    raw = path.read_text()
    base = raw[:raw.rindex('.end')] + include('Loaded_242.sub')
    for name in ('XLA1', 'XLA2', 'XLA3', 'XT35-1', 'XT35-2', 'XS33-1', 'XS33-2'):
        require('\n' + name + ' ' in base, 'Missing ' + name)
    for key in ('MODE33', 'REMOTE33', 'SEG34', 'VFO_BAND', 'PTO_L3'):
        require(base.count(key + '=') == 1, key)
    # Populate only requested sockets across their actual pad nets.
    for i, freq in enumerate((args.x1, args.x2), 1):
        if freq:
            base += (f'Xfixed{i} Net-_C33-{i}-Pad2_ Net-_J33-{i}-_-Pad2_ '
                     f'XTAL242 FL={freq}Meg CL=20p\n')
    if args.options:
        for i, freq in enumerate((14.990, 15.490), 1):
            base += (f'Xopt{i} Net-_C34-1-Pad1_ Net-_J34-{i}-_-Pad2_ '
                     f'XTAL242 FL={freq}Meg CL=20p\n')
    for node in re.findall(r'^X(?:opt|fixed)\d (.*?) XTAL242', base, re.M):
        for pin in node.split():
            require(pin in raw, 'Socket net changed ' + pin)
    return base


def fixture(mode, remote, tx, band=1, segment=1, l3=13, drive=1):
    deck = base
    for key, value in dict(MODE33=mode, REMOTE33=remote, SEG34=segment,
                           VFO_BAND=band, PTO_L3=f'{l3}u').items():
        deck = re.sub(rf'\b{key}=\S+', f'{key}={value}', deck)
    # Use the saved P1 fixture. Hold KEY constant and select the RF drive
    # for each independent study instead of running the sheet transient.
    deck, count = re.subn(r'(?im)^\.tran .*\n', '', deck)
    require(count == 1, 'Expected one top-sheet transient')
    deck, count = re.subn(r'(?m)^V3 /KEY GND .*', f'V3 /KEY GND {10.4 if tx else 0.2}', deck)
    require(count == 1, 'P1 key source changed')
    deck, count = re.subn(r'(?m)^(V4 \S+ GND DC 0 AC )\S+', rf'\g<1>{drive}', deck)
    require(count == 1, 'P1 RF source changed')
    return deck


def states():
    rows = []
    nodes = '/80333/R /80333/T /80333/BTRI /80333/BREM /ETRI /EREM /80277/+12 Net-_D33-6-K_ Net-_Q33-2-E_'
    commands = ('op\nprint ' + ' '.join(f'@d{i}[id]' for i in range(1, 7))
                + '\nprint ' + ' '.join(f'v({n})' for n in nodes.split())
                + '\nprint i(v1) i(v2)')
    for m, r, tx in itertools.product(range(1, 7), range(1, 4), (0, 1)):
        log = run(fixture(m, r, tx), commands)
        values = [float(x) for x in re.findall(r'(?im)^(?:@d\d\[id\]|[vi]\(.*?\)) = ([-+0-9.e]+)', log)]
        require(len(values) == 17, log[-1200:])
        tri = m % 2 == 1 if tx else m in (1, 4, 5, 6)
        rem = m % 2 == 0 if tx else m in (2, 3, 5, 6)
        leds = [r == 3, r == 2, m % 2 == 1, m % 2 == 0, m in (1, 4, 5, 6), m in (2, 3, 5, 6)]
        require([v > .001 for v in values[:6]] == leds, (m, r, tx, values))
        require([v > 6 for v in values[6:13]] == [not tx, bool(tx), tri, rem, tri, rem, rem and r == 1],
                (m, r, tx, values))
        rows.append([m, r, tx] + values[:-2] + [-v for v in values[-2:]])
    save('states', 'mode remote tx D1_A D2_A D3_A D4_A D5_A D6_A R_V T_V BTRI_V BREM_V ETRI_V EREM_V VFO_V Q33_1_D_V Q33_2_E_V supply_A reg_A', rows)


def lamps():
    parts = [l for l in base.splitlines() if l.startswith(('XLA', 'R1 '))]
    require(len(parts) == 4, parts)
    deck = 'Isolated panel branches\n' + include('Lamp.sub') + '\n'.join(parts) + """
Vtest /+12 0 PULSE(0 13.8 1m 10u 10u 1 2)
Vnom nominal 0 6.3
Xref nominal 0 PANEL242
"""
    data = run(deck, 'tran 100u 500m', '-i(vtest) v(Net-_LA3-+_) v(Net-_LA1--_) i(vnom)')
    require(data[-1][0] >= .499 and abs(data[-1][-1] + .05) < .0001, data[-1])
    require(max(x[1] for x in data) > 3*data[-1][1] > 0, data[-1])
    rows = []
    for ms in (0, 1.01, 2, 5, 10, 20, 50, 100, 200, 500):
        t, total, v3, v2, _ = min(data, key=lambda row: abs(row[0]*1000-ms))
        i3 = (13.8-v3)/150 if ms else 0
        rows.append([t, total, total-i3, i3, v2, v3])
    save('lamps', 'time_s total_A pair_A LA3_A LA2_V LA3_V', rows)

def rf():
    rows = []
    for side, mode in [('TRI', 1), ('REM', 2)]:
        # Drive each tap from the same source. Disconnect the remote oscillator
        # at T1 only for the REM substitution, leaving its DC supply load intact.
        baseline = {}
        for case, params in [('base', ''), ('lowL', 'LEND=5u'), ('highL', 'LEND=20u'),
                             ('half', 'F=0.5'), ('loss', 'RCORE=5k CTAP=5p RDC=1'),
                             ('loose', 'KCOUP=0.95'), ('off', '')]:
            m = 3-mode if case == 'off' else mode
            deck = fixture(m, 1, False, drive=int(side == 'TRI'))
            if side == 'REM':
                deck = deck.replace('/80333/RFREM T80335_EST', 'remtap T80335_EST')
                require('remtap' in deck, 'T1 tap changed')
                deck += 'Vrem gen 0 DC 0 AC 1\nRrem gen rac 50\nCrem rac remtap 100n\n'
            deck = deck.replace(' T80335_EST\n', ' T80335_EST ' + params + '\n')
            data = run(deck, 'ac lin 321 5Meg 21Meg', 'db(v(/OUT))')
            require(len(data) == 321, data[-1])
            for mhz in (5, 5.5, 12, 12.5, 13, 16, 16.5, 19, 19.5, 20, 20.5, 21):
                freq, gain = data[round((mhz-5)*20)]
                if case == 'base':
                    baseline[mhz] = gain
                if case == 'off':
                    require(baseline[mhz] - gain > 20, (side, mhz, gain))
                rows.append([side, case, freq, gain])
    save('rf', 'tap case Hz out_dB_per_Vopen', rows)


def crossing(data, col):
    for a, b in zip(data, data[1:]):
        if a[col] > 0 >= b[col]:
            frac = a[col]/(a[col]-b[col])
            return [x + (y-x)*frac for x, y in zip(a, b)]
    raise RuntimeError(('No resonance', data[0], data[-1]))


def pto():
    rows = []
    for l3, q in itertools.product(range(8, 21), (60, 120, 240)):
        deck = fixture(2, 1, False, l3=l3, drive=0)
        deck, count = re.subn(r'(?m)^(XL77-[123] .+)$', rf'\1 Q={q}', deck)
        require(count == 3, 'PTO coils changed')
        deck += 'Iprobe 0 Net-_C77-30-Pad2_ DC 0 AC 1\n'
        data = run(deck, 'ac lin 3001 4Meg 7Meg',
                   'real(v(Net-_C77-30-Pad2_)) imag(v(Net-_C77-30-Pad2_))')
        freq, resistance, _ = crossing(data, 2)
        rows.append([l3, freq, resistance, q])
    require(all(a[1] > b[1] for a, b in zip(rows, rows[3:])), rows)
    save('pto', 'L3_uH zero_reactance_Hz real_Z_ohm Q', rows)


def crystals(args):
    rows = []
    targets = [(ref, float(freq)) for ref, freq in re.findall(
        r'^X(Y\d+-\d+) .* XTAL FREQ=([\d.]+)Meg', base, re.M)]
    require(len(targets) == 5, targets)
    targets += [('212', 14.99), ('213', 15.49), ('X1', args.x1), ('X2', args.x2)]
    for ref, mhz in targets:
        if not mhz:
            continue
        freq = mhz*1e6
        for cl in (15, 20, 25):
            deck = 'Crystal test\n' + include('Loaded_242.sub') + f"""
Iin 0 test DC 0 AC 1
Xtest test 0 XTAL242 FL={freq} CL=20p
Cload test 0 {cl}p
Rdc test 0 1G
"""
            data = run(deck, f'ac lin 2001 {freq*.9995} {freq*1.0005}', 'vm(test)')
            peak, z = max(data, key=lambda x: x[1])
            require(data[0][0] < peak < data[-1][0], (ref, peak))
            rows.append([ref, freq, cl, freq/math.sqrt(1+15e-15/25e-12), peak,
                         (peak/freq-1)*1e6, z])
        require(rows[-3][4] > rows[-2][4] > rows[-1][4], rows[-3:])
    save('crystals', 'device target_Hz external_pF series_Hz peak_Hz shift_ppm peak_ohm', rows)


def sockets(args):
    rows = []
    for i, freq in enumerate((args.x1, args.x2, 14.99, 15.49)):
        fixed = i < 2
        if not freq or (not fixed and not args.options):
            rows.append([f'J{33 if fixed else 34}-{1+i%2}', 'empty', '', ''])
            continue
        deck = fixture(2, i+2 if fixed else 1, False, band=5, segment=1 if fixed else i+1, drive=0)
        common = 'Net-_D33-7-A_' if fixed else '/80277/XTALS'
        socket = f'J{33 if fixed else 34}-{1+i%2}'
        deck += f'Icheck 0 {common} DC 0 AC 1\n'
        data = run(deck, f'ac lin 3 {freq*.9999}Meg {freq*1.0001}Meg',
                   f'mag(v({common})) mag(v(Net-_{socket}-_-Pad2_))')
        hz, a, b = data[1]
        require(a > 1 and abs(a-b)/a < .01, (socket, a, b))
        rows.append([socket, hz, a, b])
    save('sockets', 'socket Hz common_ohm contact_ohm', rows)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--options', action='store_true', help='fit both 212 and 213')
    parser.add_argument('--x1', type=float, help='X-1 loaded frequency in MHz')
    parser.add_argument('--x2', type=float, help='X-2 loaded frequency in MHz')
    parser.add_argument('--out', type=Path, default=HERE/'results')
    parser.add_argument('--deck', type=Path, help='save a local MODE 3 RX deck with absolute model paths')
    args = parser.parse_args()
    for freq in (args.x1, args.x2):
        if freq is not None and not 0 < freq < math.inf:
            parser.error('Give a positive finite crystal frequency in MHz')
    work = HERE / ('test-' + uuid.uuid4().hex)
    work.mkdir()
    try:
        base = export(args)
        sockets(args)
        lamps()
        states()
        rf()
        pto()
        crystals(args)
        if args.deck:
            with args.deck.open('x') as f:
                f.write(fixture(3, 1, False) + '.op\n.end\n')
        args.out.mkdir(exist_ok=True, parents=True)
        for path in work.glob('*.csv'):
            shutil.copyfile(path, args.out/path.name)
        print('Passed lamp, 36 DC, RF, PTO and crystal checks.', args.out)
    finally:
        shutil.rmtree(work)

