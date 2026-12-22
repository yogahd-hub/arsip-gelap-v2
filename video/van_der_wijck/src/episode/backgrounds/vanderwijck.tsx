import React from 'react';
import type {AssetProps} from '../../engine/types';

// Benteng Van Der Wijck (Gombong) — mengikuti 3 foto referensi naskah:
// (1) halaman dalam segi delapan: dinding bata merah 2 lantai, arkade lengkung bawah + balkon/jendela lengkung atas, lantai beton retak basah, langit gelap berawan;
// (2) tampak atas oktagonal: cincin bata luar, arkade dalam, halaman rumput dengan jalan silang, pepohonan & kabut di sekeliling;
// (3) lorong lantai 2: dinding bata kiri dengan pintu lengkung & jendela krepyak, pilar bata kanan, balok plafon, lantai batu/bata, menjauh ke titik hilang.
// Warna: merah bata tua + hitam lorong besi. SEMUA pose bergerak.
const INK = '#060404';
const BATA = '#7a3a2c', BATA_D = '#4a2218', BATA_L = '#9a5440', MORTAR = '#2e1812', BETON = '#4a4a48', BETON_D = '#2a2a2a', BESI = '#141418', KAYU = '#3a2a1e', KAYU_L = '#5a4230', LUMUT = '#3a5a2a', LANGIT = '#0c1424', LAMPU = '#ffb85a';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };
const md = (a: number, b: number) => ((a % b) + b) % b;
const lerp = (a: number, b: number, t: number) => a + (b - a) * t;

const Defs = () => <defs>
  <pattern id="vb" width="96" height="44" patternUnits="userSpaceOnUse">
    <rect width="96" height="44" fill={MORTAR} />
    <rect x="2" y="2" width="44" height="18" fill={BATA} /><rect x="50" y="2" width="44" height="18" fill="#6e3428" />
    <rect x="-22" y="24" width="44" height="18" fill="#843f30" /><rect x="26" y="24" width="44" height="18" fill={BATA} /><rect x="74" y="24" width="44" height="18" fill="#6a3226" />
  </pattern>
  <pattern id="vbs" width="48" height="22" patternUnits="userSpaceOnUse">
    <rect width="48" height="22" fill={MORTAR} />
    <rect x="1" y="1" width="22" height="9" fill={BATA} /><rect x="25" y="1" width="22" height="9" fill="#6e3428" />
    <rect x="-11" y="12" width="22" height="9" fill="#843f30" /><rect x="13" y="12" width="22" height="9" fill={BATA} /><rect x="37" y="12" width="22" height="9" fill="#6a3226" />
  </pattern>
  <filter id="vb-bl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="30" /></filter>
  <filter id="vb-bl2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="8" /></filter>
</defs>;
const Kabut: React.FC<{y: number; f: number; o?: number}> = ({y, f, o = 0.2}) => <g opacity={o} filter="url(#vb-bl)">
  <ellipse cx={md(f * 1.2, 1700) - 300} cy={y} rx="560" ry="90" fill="#8a9aa8" />
  <ellipse cx={md(f * 0.8 + 800, 1700) - 300} cy={y + 120} rx="480" ry="70" fill="#8a9aa8" />
</g>;
const Langit: React.FC<{f: number; h?: number; bulan?: boolean}> = ({f, h = 1920, bulan}) => <g>
  <rect width="1080" height={h} fill={LANGIT} />
  {bulan && <><circle cx="800" cy="260" r="60" fill="#e8ecf0" opacity="0.85" /><circle cx="800" cy="260" r="200" fill="#c8d4e8" opacity="0.07" /></>}
  <g filter="url(#vb-bl2)">{[0, 1, 2, 3].map((i) => <ellipse key={i} cx={md(f * (0.8 + i * 0.3) + i * 380, 1600) - 260} cy={140 + i * 110} rx={300 - i * 30} ry={50} fill="#1c2638" opacity="0.9" />)}</g>
</g>;
// pintu/arkade lengkung: x tengah, alas y, lebar w, tinggi h
const Lengkung = ({x, y, w, h, fill = '#0c0806', stroke = BATA_L, sw = 4}: {x: number; y: number; w: number; h: number; fill?: string; stroke?: string; sw?: number}) =>
  <path d={`M${x - w / 2} ${y} V${y - h + w / 2} A${w / 2} ${w / 2} 0 0 1 ${x + w / 2} ${y - h + w / 2} V${y} Z`} fill={fill} stroke={stroke} strokeWidth={sw} />;

// satu sisi dinding oktagon (halaman): x1..x2, atas t1..t2, bawah b1..b2, n lengkung tiap lantai
const Sisi: React.FC<{x1: number; t1: number; b1: number; x2: number; t2: number; b2: number; n: number; f: number; lamps?: number[]}> = ({x1, t1, b1, x2, t2, b2, n, f, lamps = []}) => {
  const els: React.ReactNode[] = [];
  for (let i = 0; i < n; i++) {
    const u = (i + 0.5) / n; const x = lerp(x1, x2, u), t = lerp(t1, t2, u), b = lerp(b1, b2, u), H = b - t; const w = Math.abs(x2 - x1) / n * 0.55;
    const on = lamps.includes(i); const fl = on ? (Math.floor(f / 5 + i * 3) % 13 === 0 ? 0.3 : 1) : 0;
    els.push(<g key={i}>
      <Lengkung x={x} y={b} w={w} h={H * 0.42} fill={on ? '#2a1a10' : '#0c0806'} />
      {i % 2 === 0 ? <><Lengkung x={x} y={t + H * 0.46} w={w} h={H * 0.34} fill={on ? '#2a1a10' : '#0e0a08'} />
        <path d={`M${x - w / 2} ${t + H * 0.4} H${x + w / 2}`} stroke={BESI} strokeWidth={Math.max(2, H * 0.012)} />
        {Array.from({length: 5}, (_, k) => <path key={k} d={`M${x - w / 2 + (k + 0.5) * w / 5} ${t + H * 0.4} V${t + H * 0.46}`} stroke={BESI} strokeWidth="2" />)}</>
        : <><Lengkung x={x} y={t + H * 0.42} w={w * 0.6} h={H * 0.24} fill="#2a2622" stroke={KAYU_L} sw={3} /><path d={`M${x} ${t + H * 0.2} V${t + H * 0.42} M${x - w * 0.3} ${t + H * 0.31} H${x + w * 0.3}`} stroke={KAYU_L} strokeWidth="3" /></>}
      {on && <><circle cx={x} cy={b - H * 0.33} r={Math.max(3, H * 0.012)} fill={LAMPU} opacity={fl} /><ellipse cx={x} cy={b - H * 0.25} rx={w * 0.8} ry={H * 0.2} fill={LAMPU} opacity={0.18 * fl} /></>}
    </g>);
  }
  return <g>
    <path d={`M${x1} ${t1} L${x2} ${t2} L${x2} ${b2} L${x1} ${b1} Z`} fill="url(#vb)" stroke={INK} strokeWidth="4" />
    <path d={`M${x1} ${lerp(t1, b1, 0.5)} L${x2} ${lerp(t2, b2, 0.5)}`} stroke={BATA_L} strokeWidth="10" />
    <path d={`M${x1} ${t1} L${x2} ${t2}`} stroke={BATA_L} strokeWidth="14" />
    {[0.2, 0.7].map((k) => <path key={k} d={`M${lerp(x1, x2, k)} ${lerp(t1, t2, k)} q${Math.sin(f / 30 + k) * 4} ${(lerp(b1, b2, k) - lerp(t1, t2, k)) * 0.5} 0 ${(lerp(b1, b2, k) - lerp(t1, t2, k)) * 0.9}`} stroke={LUMUT} strokeWidth="16" opacity="0.6" fill="none" />)}
    {els}
  </g>;
};
const Halaman: React.FC<{f: number; lamps?: boolean}> = ({f, lamps = true}) => <g>
  <Langit f={f} h={1100} />
  <Sisi x1={-260} t1={120} b1={1520} x2={60} t2={420} b2={1330} n={2} f={f} />
  <Sisi x1={60} t1={420} b1={1330} x2={300} t2={560} b2={1250} n={3} f={f} lamps={lamps ? [1] : []} />
  <Sisi x1={300} t1={560} b1={1250} x2={780} t2={560} b2={1250} n={5} f={f} lamps={lamps ? [] : []} />
  <Sisi x1={780} t1={560} b1={1250} x2={1020} t2={420} b2={1330} n={3} f={f} lamps={lamps ? [1] : []} />
  <Sisi x1={1020} t1={420} b1={1330} x2={1340} t2={120} b2={1520} n={2} f={f} />
  <path d="M-260 1520 L60 1330 L300 1250 H780 L1020 1330 L1340 1520 V1920 H-260 Z" fill={BETON} />
  <path d="M60 1360 L300 1290 H780 L1020 1360" stroke="#5a5a56" strokeWidth="26" fill="none" />
  {Array.from({length: 9}, (_, i) => <path key={i} d={`M${100 + i * 110} ${1400 + (i % 3) * 120} l${40 - (i % 2) * 80} 90 l60 30`} stroke={BETON_D} strokeWidth="5" fill="none" />)}
  {Array.from({length: 6}, (_, i) => <ellipse key={'p' + i} cx={180 + i * 150} cy={1500 + (i % 3) * 120} rx={110 + Math.sin(f / 12 + i) * 8} ry="22" fill="#6a7a8a" opacity="0.25" />)}
  <ellipse cx="270" cy="1560" rx="60" ry="10" fill={LAMPU} opacity="0.15" />
</g>;
// lorong perspektif lantai 2 (foto 3). cam = jarak tempuh; bend = belok kanan; light = terang (0..1)
const Koridor: React.FC<{f: number; cam?: number; bend?: number; light?: number; doorOpen?: number}> = ({f, cam = 0, bend = 0, light = 0.6, doorOpen = 0}) => {
  const VX = 720, VY = 880;
  const P = (side: number, y: number, z: number) => ({x: VX + bend * (1 - 1 / z) * 320 + (side < 0 ? -900 : 620) / z, y: VY + y / z});
  const doors: React.ReactNode[] = [];
  for (let j = 0; j < 9; j++) {
    const z = 1.2 + md(j * 1.6 - cam, 9 * 1.6); const z2 = z + 0.55; if (z > 13) continue;
    const a = P(-1, 1300, z), b = P(-1, 1300, z2), at = P(-1, -300, z), bt = P(-1, -300, z2);
    const sa = P(-1, -650, z), sb = P(-1, -650, z2), sat = P(-1, -1000, z), sbt = P(-1, -1000, z2);
    const sh = 1 - Math.min(1, z / 13);
    doors.push(<g key={j} opacity={0.35 + 0.65 * sh}>
      <path d={`M${a.x} ${a.y} L${at.x} ${at.y} Q${(a.x + b.x) / 2} ${at.y - (a.y - at.y) * 0.25} ${bt.x} ${bt.y} L${b.x} ${b.y} Z`} fill="#0c0806" stroke={BATA_L} strokeWidth={3 * sh + 1} />
      {j % 3 === 1 && <path d={`M${a.x} ${a.y} L${at.x} ${at.y} L${at.x + (bt.x - at.x) * 0.5} ${at.y + 10} L${a.x + (b.x - a.x) * 0.5} ${a.y} Z`} fill={KAYU} stroke={KAYU_L} strokeWidth="2" />}
      <path d={`M${sa.x} ${sa.y} L${sat.x} ${sat.y} L${sbt.x} ${sbt.y} L${sb.x} ${sb.y} Z`} fill="#3a4250" stroke={KAYU_L} strokeWidth="2" />
      {Array.from({length: 5}, (_, k) => { const tt = (k + 1) / 6; return <path key={k} d={`M${sa.x + (sb.x - sa.x) * 0} ${lerp(sa.y, sat.y, tt)} L${sb.x} ${lerp(sb.y, sbt.y, tt)}`} stroke="#22262e" strokeWidth="2" />; })}
    </g>);
  }
  const beams: React.ReactNode[] = []; const pillars: React.ReactNode[] = [];
  for (let j = 0; j < 12; j++) {
    const z = 1 + md(j * 1.1 - cam, 12 * 1.1); const l = P(-1, -1100, z), r = P(1, -1100, z);
    beams.push(<path key={j} d={`M${l.x} ${l.y} L${r.x} ${r.y}`} stroke="#1a100c" strokeWidth={Math.max(2, 26 / z)} />);
    if (j % 3 === 0) { const a = P(1, 1300, z), b = P(1, 1300, z + 0.5), at = P(1, -1100, z), bt = P(1, -1100, z + 0.5); pillars.push(<path key={'p' + j} d={`M${a.x} ${a.y} L${at.x} ${at.y} L${bt.x} ${bt.y} L${b.x} ${b.y} Z`} fill="url(#vb)" stroke={INK} strokeWidth="3" />); }
  }
  const far = P(1, 0, 14);
  return <g>
    <rect width="1080" height="1920" fill="#120a08" />
    {/* plafon, lantai, dinding kanan (bukaan gelap) */}
    <path d={`M0 0 H1080 L${P(1, -1100, 14).x} ${P(1, -1100, 14).y} L${P(-1, -1100, 14).x} ${P(-1, -1100, 14).y} Z`} fill="#24150f" />
    <path d={`M0 1920 H1080 L${P(1, 1300, 14).x} ${P(1, 1300, 14).y} L${P(-1, 1300, 14).x} ${P(-1, 1300, 14).y} Z`} fill={BETON} />
    {Array.from({length: 12}, (_, j) => { const z = 1 + md(j * 0.8 - cam * 1, 12 * 0.8); const l = P(-1, 1300, z), r = P(1, 1300, z); return <path key={'f' + j} d={`M${l.x} ${l.y} L${r.x} ${r.y}`} stroke={j % 2 ? '#3a3a38' : '#5a3a30'} strokeWidth={Math.max(1, 10 / z)} opacity="0.6" />; })}
    <path d={`M1080 0 L${P(1, -1100, 14).x} ${P(1, -1100, 14).y} L${P(1, 1300, 14).x} ${P(1, 1300, 14).y} L1080 1920 Z`} fill="#0e0806" />
    {/* dinding kiri bata */}
    <path d={`M0 0 L${P(-1, -1100, 14).x} ${P(-1, -1100, 14).y} L${P(-1, 1300, 14).x} ${P(-1, 1300, 14).y} L0 1920 Z`} fill="url(#vb)" />
    {beams}{doors}{pillars}
    <ellipse cx={far.x} cy={far.y} rx="40" ry="90" fill="#8aa0b8" opacity={0.25 + light * 0.3} />
    {doorOpen > 0 && <path d={`M${far.x - 10} ${far.y + 80} V${far.y - 70} L${far.x - 10 - doorOpen * 30} ${far.y - 60} V${far.y + 80} Z`} fill={KAYU_L} />}
    {/* gelap menurut kedalaman + cahaya jendela */}
    <defs><radialGradient id="vb-dk" cx={far.x / 1080} cy={far.y / 1920} r="0.7"><stop offset="0" stopColor="#000" stopOpacity="0.2" /><stop offset="0.25" stopColor="#000" stopOpacity={0.75 - light * 0.4} /><stop offset="1" stopColor="#000" stopOpacity={0.35 - light * 0.3} /></radialGradient></defs>
    <rect width="1080" height="1920" fill="url(#vb-dk)" />
    {Array.from({length: 3}, (_, i) => { const z = 2 + md(i * 3 - cam, 9); const a = P(-1, 1300, z); return <ellipse key={'c' + i} cx={a.x + 120 / z * 4} cy={a.y - 20 / z} rx={260 / z * 2} ry={60 / z * 2} fill="#b8c8d8" opacity={0.12 * light} />; })}
    {Array.from({length: 16}, (_, i) => <circle key={'d' + i} cx={md(i * 191 + f * 0.6, 1080)} cy={md(i * 277 - f * 0.9, 1920)} r={2 + (i % 3)} fill="#e8e0d0" opacity={0.35 * light} />)}
  </g>;
};
const Orang = ({x, y, s, f, ph, c}: {x: number; y: number; s: number; f: number; ph: number; c: string}) => { const a = Math.sin(f / 5 + ph) * 14; return <g transform={`translate(${x} ${y}) scale(${s})`}>
  <path d={`M0 -90 L${-a * 0.6} 0 M0 -90 L${a * 0.6} 0`} stroke="#1a1a1e" strokeWidth="16" strokeLinecap="round" />
  <rect x="-24" y="-190" width="48" height="110" rx="16" fill={c} /><circle cx="0" cy="-214" r="24" fill="#2a1e18" />
</g>; };

const Vanderwijck: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const m = pose ?? 'halaman';
  const T = f / Math.max(1, D);
  const svg = (c: React.ReactNode) => <svg width={1080} height={1920} viewBox="0 0 1080 1920"><Defs />{c}</svg>;
  const step = Math.abs(Math.sin(f / 7)) * 12;

  if (m === 'halaman') return svg(<><Halaman f={f} /><Kabut y={1400} f={f} o={0.18} /></>);

  if (m === 'aerial' || m === 'parkir_atas') {
    const oct = (r: number, cx = 540, cy = 960) => Array.from({length: 8}, (_, i) => { const a = Math.PI / 8 + i * Math.PI / 4; return `${cx + Math.cos(a) * r} ${cy + Math.sin(a) * r}`; }).join(' L');
    return svg(<>
      <rect width="1080" height="1920" fill="#0e1a12" />
      {Array.from({length: 40}, (_, i) => <circle key={i} cx={(i * 157) % 1080} cy={(i * 263) % 1920} r={50 + (i % 4) * 18} fill={i % 2 ? '#16301c' : '#0c2014'} transform={`translate(${Math.sin(f / 30 + i) * 3} 0)`} />)}
      <path d="M520 1920 V1400 M540 0 V500" stroke="#2a2a28" strokeWidth="50" />
      <path d={`M${oct(500)} Z`} fill="url(#vbs)" stroke="#6a6a66" strokeWidth="14" />
      <path d={`M${oct(470)} Z`} fill="none" stroke={BATA_D} strokeWidth="6" />
      <path d={`M${oct(360)} Z`} fill="#1a0e0a" stroke="#6a6a66" strokeWidth="10" />
      {Array.from({length: 40}, (_, i) => { const a = (i / 40) * Math.PI * 2; return <path key={'a' + i} d={`M${540 + Math.cos(a) * 335} ${960 + Math.sin(a) * 335} m-14 0 a14 14 0 0 1 28 0`} fill="#050302" stroke={BATA_L} strokeWidth="4" transform={`rotate(${a * 180 / Math.PI + 90} ${540 + Math.cos(a) * 335} ${960 + Math.sin(a) * 335})`} />; })}
      <path d={`M${oct(300)} Z`} fill="#26341e" />
      <path d="M540 680 V1240 M260 960 H820" stroke="#4a4a46" strokeWidth="70" />
      {[0, 2, 4, 6].map((i) => { const a = Math.PI / 8 + i * Math.PI / 4; return <circle key={'l' + i} cx={540 + Math.cos(a) * 320} cy={960 + Math.sin(a) * 320} r="6" fill={LAMPU} opacity={0.6 + 0.4 * Math.sin(f / 4 + i)} />; })}
      {m === 'aerial' && [0, 1, 2, 3, 4, 5].map((i) => { const p = clamp(T * 1.2 - i * 0.05); const y = 1880 - p * 820; return <g key={'r' + i}><circle cx={520 + (i % 2 ? 14 : -14) + Math.sin(f / 4 + i) * 3} cy={y + i * 22} r="10" fill={['#e8e8e0', '#c84a3a', '#3a6ac8', '#e8c04a', '#e8e8e0', '#8a4ac8'][i]} /></g>; })}
      {m === 'parkir_atas' && <><rect width="1080" height="1920" fill="#000" opacity="0.5" />
        <rect x="760" y="1640" width="220" height="160" fill="#2a2a2a" /><circle cx="870" cy="1640" r="12" fill="#fff0c8" opacity={0.7 + 0.3 * Math.sin(f / 6)} /><circle cx="870" cy="1650" r="110" fill={LAMPU} opacity="0.18" />
        {[0, 1].map((i) => <rect key={i} x={790 + i * 90} y="1700" width="60" height="90" rx="10" fill="#1a1e26" />)}</>}
      <g opacity="0.55" filter="url(#vb-bl)">{[0, 1, 2].map((i) => <ellipse key={i} cx={md(f * (1.5 + i * 0.5) + i * 500, 1800) - 360} cy={300 + i * 650} rx="420" ry="140" fill="#9aa8b0" opacity="0.4" />)}</g>
    </>);
  }

  if (m === 'jendela' || m === 'kaca_debu' || m === 'kisi_mata') {
    const blink = md(f, 75) < 4;
    if (m === 'jendela') return svg(<>
      <rect width="1080" height="1920" fill="url(#vb)" />
      {[0, 1, 2].map((r) => [0, 1].map((c) => { const x = 270 + c * 540; const y = 380 + r * 560; return <g key={r + '' + c}>
        <Lengkung x={x} y={y + 380} w={300} h={420} fill={KAYU} stroke={BATA_L} sw={10} />
        <path d={`M${x} ${y + 40} V${y + 380} M${x - 150} ${y + 180} H${x + 150}`} stroke={KAYU_L} strokeWidth="10" />
        {[0, 1].map((k) => <rect key={k} x={x - 135 + k * 150} y={y + 195} width="120" height="170" fill="#1a1e26" />)}
        <path d={`M${x - 130} ${y + 200} L${x - 30} ${y + 360}`} stroke="#c8d4e8" strokeWidth="10" opacity={0.08 + 0.06 * Math.sin(f / 15 + r + c)} />
        <rect x={x - 170} y={y + 380} width="340" height="30" fill={BATA_L} />
      </g>; }))}
      <rect width="1080" height="1920" fill="#000" opacity="0.35" />
    </>);
    return svg(<>
      <rect width="1080" height="1920" fill="url(#vb)" /><rect width="1080" height="1920" fill="#000" opacity="0.4" />
      <Lengkung x={540} y={1500} w={700} h={1150} fill="#0a0c10" stroke={BATA_L} sw={20} />
      {m === 'kaca_debu' ? <>
        <path d="M540 360 V1500 M190 900 H890" stroke={KAYU_L} strokeWidth="24" />
        {Array.from({length: 60}, (_, i) => <circle key={i} cx={210 + (i * 97) % 660} cy={420 + (i * 131) % 1060} r={3 + (i % 4) * 2} fill="#8a8a80" opacity="0.4" />)}
        <path d="M260 420 Q400 380 520 400" stroke="#c8d4e8" strokeWidth="14" opacity="0.07" fill="none" />
        {Array.from({length: 8}, (_, i) => { const p = md(f / 60 + i / 8, 1); return <circle key={'m' + i} cx={300 + i * 70 + Math.sin(f / 20 + i) * 30} cy={500 + p * 900} r="3" fill="#c8c0b0" opacity={0.5 * (1 - p)} />; })}
      </> : <>
        <g opacity={blink ? 0 : ease(T * 3)}>
          <ellipse cx="470" cy="900" rx="80" ry="34" fill="#ff2a1a" opacity="0.35" /><ellipse cx="620" cy="900" rx="80" ry="34" fill="#ff2a1a" opacity="0.35" />
          <ellipse cx={470 + Math.sin(f / 18) * 8} cy="900" rx="26" ry="12" fill="#ff5a3a" /><ellipse cx={620 + Math.sin(f / 18) * 8} cy="900" rx="26" ry="12" fill="#ff5a3a" />
        </g>
        {Array.from({length: 18}, (_, i) => <rect key={i} x="190" y={380 + i * 62} width="700" height="34" fill={KAYU} stroke={KAYU_L} strokeWidth="3" transform={`rotate(-4 540 ${397 + i * 62})`} />)}
      </>}
    </>);
  }

  if (m === 'pov_lorong') return svg(<g transform={`translate(0 ${step})`}><Koridor f={f} cam={f * 0.03} bend={0.4} light={0.6} /></g>);
  if (m === 'koridor_pintu') return svg(<Koridor f={f} cam={f * 0.012} bend={0.2} light={0.85} />);
  if (m === 'koridor_kanan') return svg(<Koridor f={f} cam={f * 0.008} bend={1.2} light={0.3} />);
  if (m === 'pov_ujung') return svg(<Koridor f={f} cam={f * 0.006} bend={0.5} light={0.2} doorOpen={0.6 + Math.sin(f / 20) * 0.2} />);
  if (m === 'sudut') return svg(<>
    <Koridor f={f} cam={0} bend={0.6} light={0.45} />
    {[0, 1, 2].map((i) => { const p = clamp(0.2 + T * 0.8); const z = 3 + p * 8 + i * 0.6; const s = 3 / z; return <Orang key={i} x={720 + 0.6 * (1 - 1 / z) * 320 + (i - 1) * 60 * s} y={880 + 1300 / z} s={s * 1.4} f={f} ph={i} c={['#e8e8e0', '#3a6ac8', '#c84a3a'][i]} />; })}
  </>);
  if (m === 'balik_tiang') return svg(<>
    <Koridor f={f} cam={0} bend={0.8} light={0.35} />
    <rect x="-20" y="0" width="360" height="1920" fill="url(#vb)" stroke={INK} strokeWidth="8" />
    <rect x="250" y="0" width="90" height="1920" fill="#000" opacity="0.4" />
    <rect x="-20" y="0" width="360" height="1920" fill="#000" opacity={0.3 + 0.05 * Math.sin(f / 10)} />
  </>);
  if (m === 'topi') return svg(<>
    <Koridor f={f} cam={0} bend={0.4} light={0.4} />
    <g transform={`translate(560 1500) rotate(${Math.sin(f / 18) * 2})`}>
      <ellipse cx="0" cy="40" rx="200" ry="44" fill="#26324a" stroke={INK} strokeWidth="6" />
      <path d="M-120 40 Q-120 -80 0 -90 Q120 -80 120 40 Z" fill="#2a3a5a" stroke={INK} strokeWidth="6" />
      <path d="M-40 -40 h80 v40 h-80 Z" fill="#e8c84a" /><path d="M120 40 Q220 30 260 60" stroke="#26324a" strokeWidth="30" fill="none" />
    </g>
    <ellipse cx="560" cy="1560" rx="240" ry="30" fill="#000" opacity="0.4" />
  </>);

  if (m === 'tali_sepatu') {
    const p = (f % 60) / 60; const pull = Math.sin(p * Math.PI * 2);
    return svg(<>
      <rect width="1080" height="1920" fill="url(#vb)" /><rect width="1080" height="1920" fill="#000" opacity="0.45" />
      {Array.from({length: 30}, (_, i) => <circle key={i} cx={(i * 173) % 1080} cy={(i * 311) % 1920} r={2 + (i % 3)} fill="#a89a88" opacity="0.4" />)}
      {/* sepatu sekolah hitam tampak samping: ujung kanan, tumit kiri, sol putih */}
      <path d="M140 1500 Q130 1300 220 1240 L420 1220 Q520 1180 620 1200 Q820 1240 900 1330 Q960 1400 940 1480 L940 1520 H140 Z" fill="#1c1c20" stroke="#4a4a52" strokeWidth="8" />
      <path d="M130 1520 H950 Q960 1560 930 1580 H150 Q120 1560 130 1520 Z" fill="#e8e4dc" stroke={INK} strokeWidth="6" />
      <path d="M420 1220 Q520 1300 640 1220" stroke="#3a3a42" strokeWidth="10" fill="none" />
      {[0, 1, 2, 3].map((i) => <g key={i}><circle cx={460 + i * 50} cy={1250 - i * 6} r="8" fill="#8a8a90" /><path d={`M${450 + i * 50} ${1240 - i * 6} L${500 + i * 50} ${1270 - i * 6}`} stroke="#e8e4dc" strokeWidth="9" /></g>)}
      <g transform={`translate(620 1190) rotate(${pull * 14})`}>
        <path d={`M0 0 q-110 ${-70 - pull * 30} -50 -150 q55 40 50 150`} stroke="#f0ece4" strokeWidth="12" fill="none" />
        <path d={`M0 0 q110 ${-70 + pull * 30} 50 -150 q-55 40 -50 150`} stroke="#f0ece4" strokeWidth="12" fill="none" />
        <path d={`M0 0 l${-60 - pull * 20} 80 M0 0 l${60 - pull * 20} 90`} stroke="#f0ece4" strokeWidth="12" />
      </g>
      {[-1, 1].map((sd) => <g key={sd} transform={`translate(${620 + sd * (120 + pull * 25)} ${1040 - Math.abs(pull) * 20})`}>
        <path d={`M${sd * 300} -700 Q${sd * 200} -200 0 0`} stroke="#c08a5a" strokeWidth="110" strokeLinecap="round" fill="none" />
        <path d={`M${sd * 300} -700 Q${sd * 200} -200 ${sd * 60} -140`} stroke="#e8e6e0" strokeWidth="130" strokeLinecap="round" fill="none" />
        <ellipse cx="0" cy="20" rx="70" ry="54" fill="#c08a5a" stroke={INK} strokeWidth="6" />
        {[0, 1, 2].map((k) => <path key={k} d={`M${-sd * 10 - sd * k * 22} 40 l${-sd * 30} 60`} stroke="#c08a5a" strokeWidth="26" strokeLinecap="round" />)}
      </g>)}
    </>);
  }

  if (m === 'engsel' || m === 'pintu_tutup') {
    const ang = m === 'engsel' ? Math.sin(f / 14) * 6 : -60 * (1 - ease(T / 0.7));
    const slam = m === 'pintu_tutup' && T > 0.7 && T < 0.75;
    return svg(<g transform={slam ? `translate(${Math.sin(f * 3) * 6} 0)` : undefined}>
      <rect width="1080" height="1920" fill="url(#vb)" /><rect width="1080" height="1920" fill="#000" opacity="0.45" />
      <rect x="240" y="200" width="600" height="1500" fill="#050302" stroke={BATA_L} strokeWidth="20" />
      <g transform={`translate(260 0) scale(${Math.cos(ang * Math.PI / 180)} 1) translate(-260 0)`}>
        <rect x="260" y="220" width="560" height="1460" fill={KAYU} stroke={INK} strokeWidth="8" />
        {Array.from({length: 7}, (_, i) => <path key={i} d={`M${260 + i * 80} 220 V1680`} stroke="#2a1e14" strokeWidth="6" />)}
        {[420, 1400].map((y) => <g key={y}><rect x="260" y={y} width="260" height="44" fill="#3a2a20" stroke={INK} strokeWidth="5" />{Array.from({length: 4}, (_, i) => <ellipse key={i} cx={290 + i * 60} cy={y + 22} rx="16" ry="10" fill="#8a4a24" opacity="0.8" />)}<circle cx="290" cy={y + 22} r="10" fill={BESI} /></g>)}
        <circle cx="760" cy="950" r="24" fill={BESI} />
      </g>
      {m === 'engsel' && <ellipse cx="540" cy="950" rx="400" ry="700" fill="#b8c8d8" opacity={0.04 + 0.03 * Math.sin(f / 14)} />}
    </g>);
  }

  if (m === 'ambang' || m === 'ruang_gelap' || m === 'kusen') {
    if (m === 'ambang') return svg(<>
      <rect width="1080" height="1920" fill="url(#vb)" />
      <rect width="1080" height="1920" fill="#000" opacity="0.35" />
      <Lengkung x={540} y={1920} w={700} h={1820} fill="#050302" stroke={BATA_L} sw={30} />
      {Array.from({length: 13}, (_, i) => { const a = Math.PI + (i / 12) * Math.PI; return <path key={i} d={`M${540 + Math.cos(a) * 350} ${450 + Math.sin(a) * 350} L${540 + Math.cos(a) * 430} ${450 + Math.sin(a) * 430}`} stroke={MORTAR} strokeWidth="8" />; })}
      <ellipse cx="540" cy="1100" rx="200" ry="400" fill="#c8d0d8" opacity={0.03 + 0.03 * Math.abs(Math.sin(f / 25))} />
      {Array.from({length: 12}, (_, i) => <circle key={'d' + i} cx={md(i * 191 + f * 0.5, 1080)} cy={md(i * 277 - f * 0.8, 1920)} r="2" fill="#e8e0d0" opacity="0.3" />)}
    </>);
    return svg(<>
      <rect width="1080" height="1920" fill="#0a0604" />
      {m === 'ruang_gelap' ? <>
        <rect x="0" y="0" width="1080" height="1500" fill="url(#vb)" /><rect width="1080" height="1500" fill="#000" opacity="0.7" />
        <rect x="0" y="1500" width="1080" height="420" fill={BETON_D} />
        <Lengkung x={720} y={1100} w={260} h={500} fill="#1a2028" stroke={BATA_L} sw={6} />
        <ellipse cx="720" cy="1000" rx="300" ry="500" fill="#8aa0b8" opacity="0.06" />
      </> : <>
        <ellipse cx="540" cy="900" rx="500" ry="700" fill="#8aa0b8" opacity="0.05" />
        <rect x="80" y="0" width="140" height="1920" fill={KAYU} stroke={KAYU_L} strokeWidth="8" />
        <rect x="0" y="0" width="80" height="1920" fill="url(#vb)" />
      </>}
    </>);
  }

  if (m === 'tangga' || m === 'pilar_tangga' || m === 'gelap_bata') {
    if (m === 'gelap_bata') return svg(<><rect width="1080" height="1920" fill="url(#vb)" /><rect width="1080" height="1920" fill="#000" opacity="0.72" /><ellipse cx="300" cy="700" rx="500" ry="700" fill="#b8c8d8" opacity="0.05" /></>);
    if (m === 'tangga') {
      const run = md(f, 24) / 24;
      return svg(<>
        <rect width="1080" height="1920" fill="url(#vb)" /><rect width="1080" height="1920" fill="#000" opacity="0.45" />
        {Array.from({length: 8}, (_, i) => <g key={i}><rect x={-20 + i * 30} y={600 + i * 170} width="1120" height="60" fill={BETON} stroke={INK} strokeWidth="5" /><rect x={-20 + i * 30} y={660 + i * 170} width="1120" height="110" fill={BETON_D} /></g>)}
        <g transform={`translate(${Math.sin(f * 2.3) * 5} ${Math.cos(f * 1.9) * 3})`}>
          <path d="M80 300 L980 1700" stroke={BESI} strokeWidth="30" />
          {Array.from({length: 8}, (_, i) => <path key={i} d={`M${140 + i * 115} ${390 + i * 178} V${630 + i * 170}`} stroke={BESI} strokeWidth="14" />)}
        </g>
        <g transform={`translate(${-300 + run * 1600} ${1100 - run * 200})`} opacity="0.85">
          <path d="M0 0 L60 -200 L120 0" stroke="#1a1e2a" strokeWidth="50" strokeLinecap="round" fill="none" />
          <path d="M-20 10 h90 M100 10 h90" stroke="#e8e4dc" strokeWidth="34" strokeLinecap="round" />
        </g>
        {Array.from({length: 6}, (_, i) => <path key={'m' + i} d={`M${-300 + run * 1600 - 60 - i * 40} ${1050 - run * 200 + i * 20} h-120`} stroke="#e8e4dc" strokeWidth="4" opacity={0.3 - i * 0.04} />)}
      </>);
    }
    return svg(<>
      <rect width="1080" height="1920" fill="url(#vb)" /><rect width="1080" height="1920" fill="#000" opacity="0.5" />
      <rect x="0" y="1460" width="1080" height="460" fill={BETON_D} />
      {Array.from({length: 6}, (_, i) => <rect key={i} x={800 + i * 50} y={1460 - i * 110} width="400" height="40" fill={BETON} stroke={INK} strokeWidth="4" />)}
      <path d="M820 1500 L1080 900" stroke={BESI} strokeWidth="20" />
      <ellipse cx="560" cy="900" rx="420" ry="700" fill="#b8c8d8" opacity={0.05 + 0.02 * Math.sin(f / 9)} />
    </>);
  }

  if (m === 'luar_bulan' || m === 'gerbang_jauh') {
    const away = m === 'gerbang_jauh' ? 1 - ease(T) * 0.35 : 1;
    return svg(<>
      <Langit f={f} bulan />
      <g transform={`translate(540 1450) scale(${away}) translate(-540 -1450)`}>
        <path d="M-200 1450 V760 L180 620 H900 L1280 760 V1450 Z" fill="url(#vb)" stroke={INK} strokeWidth="8" />
        <path d="M180 620 V1450 M900 620 V1450" stroke={BATA_D} strokeWidth="10" />
        {Array.from({length: 6}, (_, i) => <Lengkung key={i} x={250 + i * 116} y={1000} w={60} h={160} fill="#0a0604" stroke={BATA_L} sw={4} />)}
        {Array.from({length: 6}, (_, i) => <Lengkung key={'b' + i} x={250 + i * 116} y={1430} w={70} h={260} fill="#0a0604" stroke={BATA_L} sw={4} />)}
        {m === 'gerbang_jauh' && <><Lengkung x={540} y={1450} w={260} h={460} fill="#050302" stroke={BATA_L} sw={14} /><ellipse cx="540" cy="1300" rx="80" ry="120" fill={LAMPU} opacity={0.12 + 0.05 * Math.sin(f / 6)} /></>}
        <rect x="-200" y="620" width="1480" height="830" fill="#000" opacity="0.35" />
      </g>
      <rect x="0" y="1450" width="1080" height="470" fill="#141c14" />
      {Array.from({length: 50}, (_, i) => <path key={i} d={`M${i * 22} 1920 q${Math.sin(f / 12 + i * 0.4) * 18} -120 ${Math.sin(f / 12 + i * 0.4) * 28} -${180 + (i % 5) * 40}`} stroke={i % 3 ? '#1e3020' : '#2a4028'} strokeWidth="8" fill="none" />)}
      {Array.from({length: 6}, (_, i) => <circle key={'k' + i} cx={100 + i * 170} cy={1600 + (i % 2) * 80} r="3" fill="#d8e8a0" opacity={Math.abs(Math.sin(f / 7 + i * 2))} />)}
      <Kabut y={1450} f={f} o={0.25} />
    </>);
  }

  if (m === 'bata_lumut') return svg(<>
    <rect width="1080" height="1920" fill="url(#vb)" />
    <rect width="1080" height="1920" fill="#000" opacity="0.4" />
    {Array.from({length: 14}, (_, i) => <ellipse key={i} cx={(i * 211) % 1080} cy={(i * 337) % 1920} rx={70 + (i % 4) * 30} ry={34 + (i % 3) * 14} fill={i % 2 ? LUMUT : '#2a4a22'} opacity="0.8" />)}
    <g transform={`translate(${Math.sin(f / 18) * 60} ${Math.cos(f / 23) * 20})`} opacity="0.55">
      <path d="M-100 300 Q300 400 700 300 M300 360 L500 700 M600 320 L900 600 M100 400 L200 900" stroke="#000" strokeWidth="26" fill="none" />
      {Array.from({length: 10}, (_, i) => <ellipse key={'d' + i} cx={150 + i * 80} cy={420 + (i % 3) * 120} rx="50" ry="20" fill="#000" transform={`rotate(${i * 30} ${150 + i * 80} ${420 + (i % 3) * 120})`} />)}
    </g>
    <ellipse cx="760" cy="300" rx="400" ry="500" fill="#c8d4e8" opacity="0.06" />
  </>);

  return svg(<rect width="1080" height="1920" fill="#000" />);
};
export default Vanderwijck;
