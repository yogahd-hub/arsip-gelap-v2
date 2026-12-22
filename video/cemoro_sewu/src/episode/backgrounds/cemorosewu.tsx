import React from 'react';
import type {AssetProps} from '../../engine/types';

// Jalur Cemoro Sewu (Tawangmangu–Magetan) malam berkabut: aspal gunung berkelok, cemara tinggi, warung kayu tutup, tebing, jurang.
// Warna: hijau gelap cemara + kuning kabut dingin. SEMUA pose bergerak (kabut mengalir, cemara bergoyang, mobil melaju, wiper, lampu, tetesan).
const INK = '#040605';
const CM = '#16301e', CM_L = '#2a5034', CM_D = '#0a1a10', ASPAL = '#1c1e20', KBT = '#d8c890', KBT_D = '#8a8460', LAMPU = '#ffd870', MERAH = '#ff2a1a';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };
const md = (a: number, b: number) => ((a % b) + b) % b;

const Blur = ({id, s}: {id: string; s: number}) => <defs><filter id={id} x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation={s} /></filter></defs>;
// kabut kuning mengalir (beberapa lapis bergerak)
const Kabut: React.FC<{y: number; f: number; o?: number; sp?: number}> = ({y, f, o = 0.3, sp = 1}) => (
  <g opacity={o} filter="url(#cs-kb)"><Blur id="cs-kb" s={46} />
    {[0, 1, 2].map((i) => <ellipse key={i} cx={md(f * sp * (1.2 + i * 0.5) + i * 400, 1800) - 360} cy={y + i * 120} rx={620 - i * 80} ry={110 - i * 15} fill={KBT} />)}
    <ellipse cx={540 + Math.sin(f / 40) * 100} cy={y + 60} rx="800" ry="90" fill={KBT} opacity="0.7" />
  </g>
);
const Langit: React.FC<{f: number; h?: number; senja?: number; moon?: boolean}> = ({f, h = 1920, senja = 0, moon}) => <g>
  <defs><linearGradient id="cs-l" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#060c14" /><stop offset="1" stopColor={senja ? '#3a4a6a' : '#16222e'} /></linearGradient></defs>
  <rect width="1080" height={h} fill="url(#cs-l)" />
  {senja > 0 && <rect width="1080" height={h} fill="#c8884a" opacity={senja * 0.35} />}
  {moon && <><circle cx="780" cy="300" r="56" fill="#e8e8d0" opacity="0.8" /><circle cx="780" cy="300" r="200" fill="#e8e8d0" opacity="0.06" /></>}
</g>;
const Cemara: React.FC<{x: number; y: number; h: number; f: number; c?: string}> = ({x, y, h, f, c = CM}) => {
  const sw = Math.sin(f / 20 + x * 0.01) * 3;
  return <g transform={`rotate(${sw} ${x} ${y})`}>
    <rect x={x - h * 0.02} y={y - h * 0.2} width={h * 0.04} height={h * 0.2} fill="#1a140e" />
    {[0, 1, 2, 3, 4].map((i) => { const w = h * (0.3 - i * 0.05), yy = y - h * 0.15 - i * h * 0.17; return <path key={i} d={`M${x - w} ${yy} L${x} ${yy - h * 0.28} L${x + w} ${yy} Z`} fill={c} stroke={CM_L} strokeWidth="3" />; })}
  </g>;
};
// jalan perspektif berkelok dengan marka bergerak
const Jalan: React.FC<{f: number; spd?: number; vy?: number; bend?: number}> = ({f, spd = 0.006, vy = 900, bend = 0}) => {
  const cx = (k: number) => 540 + bend * (1 - k) * (1 - k) * 260 + Math.sin(f / 60) * 20 * (1 - k);
  const N = 30; let L = '', R = '';
  for (let i = 0; i <= N; i++) { const k = i / N; const y = vy + (1920 - vy) * k * k; const hw = 30 + 560 * k * k; L += `${i ? 'L' : 'M'}${cx(k) - hw} ${y} `; R = `L${cx(k) + hw} ${y} ` + R; }
  return <g>
    <path d={`${L}${R}Z`} fill={ASPAL} />
    {Array.from({length: 10}, (_, i) => { const k = md(i / 10 + f * spd, 1); const k2 = Math.min(1, k + 0.035); const y1 = vy + (1920 - vy) * k * k, y2 = vy + (1920 - vy) * k2 * k2; return <path key={i} d={`M${cx(k)} ${y1} L${cx(k2)} ${y2}`} stroke="#e8e4d0" strokeWidth={3 + 16 * k} opacity={0.5} />; })}
    {Array.from({length: 8}, (_, i) => { const k = md(i / 8 + f * spd, 1); const y = vy + (1920 - vy) * k * k; const hw = 30 + 560 * k * k; return <g key={'p' + i}><rect x={cx(k) - hw - 30 * k} y={y - 60 * k} width={10 + 14 * k} height={60 * k} fill="#e8e4d0" opacity="0.6" /><rect x={cx(k) + hw + 20 * k} y={y - 60 * k} width={10 + 14 * k} height={60 * k} fill="#e8e4d0" opacity="0.6" /></g>; })}
  </g>;
};
const Hutan: React.FC<{f: number; y: number; n?: number; h?: number; dark?: number}> = ({f, y, n = 14, h = 700, dark = 0}) => <g>
  {Array.from({length: n}, (_, i) => <Cemara key={i} x={(i * 1080) / (n - 1) + Math.sin(i * 3) * 30} y={y + (i % 3) * 30} h={h + (i % 4) * 90} f={f + i * 7} c={i % 2 ? CM : CM_D} />)}
  {dark > 0 && <rect x="0" y="0" width="1080" height="1920" fill="#000" opacity={dark} />}
</g>;
const Embun: React.FC<{f: number; o: number}> = ({f, o}) => <g>
  <rect width="1080" height="1920" fill="#d8dcc8" opacity={o * 0.35} />
  {Array.from({length: 50}, (_, i) => <circle key={i} cx={(i * 173) % 1080} cy={(i * 311) % 1920} r={4 + (i % 4) * 3} fill="#eef0e0" opacity={o * 0.75} />)}
  {Array.from({length: 6}, (_, i) => { const x = 140 + i * 160, y = md(f * (2 + i % 3) + i * 260, 1500) + 200; return <g key={'d' + i} opacity={o}><path d={`M${x} ${y - 150} Q${x + 4} ${y - 60} ${x} ${y}`} stroke="#eef0e0" strokeWidth="5" fill="none" opacity="0.6" /><circle cx={x} cy={y} r="9" fill="#f4f6ea" /></g>; })}
</g>;

const Cemorosewu: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const m = pose ?? 'jalur';
  const T = f / Math.max(1, D);
  const svg = (c: React.ReactNode) => <svg width={1080} height={1920} viewBox="0 0 1080 1920">{c}</svg>;
  const rock = Math.sin(f / 5) * 3;

  if (m === 'jalur' || m === 'tikungan' || m === 'keluar') {
    const road = m === 'keluar' ? 'M540 2000 Q560 1500 520 1200 Q480 1000 560 820' : 'M120 2000 Q700 1700 640 1400 Q560 1150 820 1000 Q980 900 760 760';
    const p = md(f / 160, 1);
    return svg(<>
      <Langit f={f} senja={m === 'jalur' ? 1 - ease(T) : 0} moon={m === 'keluar'} />
      <Hutan f={f} y={900} n={16} h={560} />
      <path d="M0 860 H1080 V1920 H0 Z" fill="#0c1610" />
      <path d={road} stroke={ASPAL} strokeWidth={m === 'keluar' ? 300 : 210} fill="none" strokeLinecap="round" />
      <path d={road} stroke="#e8e4d0" strokeWidth="6" strokeDasharray="44 44" strokeDashoffset={-f * 3} fill="none" opacity="0.45" />
      {m === 'tikungan' && [0, 1, 2, 3, 4].map((i) => <rect key={i} x={860 + i * 30} y={1000 + i * 40} width="18" height="50" fill="#e8e4d0" opacity="0.6" />)}
      {m === 'jalur' && <g>
        {/* satu mobil melaju menyusuri tikungan, lampu menyorot */}
        {(() => { const t = p; const x = 140 + t * 620 + Math.sin(t * 6) * 140, y = 1950 - t * 1150; const s = 1.2 - t * 0.9; return <g transform={`translate(${x} ${y}) scale(${s})`}>
          <path d="M0 0 L-260 -520 H260 Z" fill={LAMPU} opacity="0.13" />
          <rect x="-70" y="-40" width="140" height="70" rx="16" fill="#2a3440" stroke={INK} strokeWidth="5" />
          <circle cx="-44" cy="-36" r="12" fill={LAMPU} /><circle cx="44" cy="-36" r="12" fill={LAMPU} />
        </g>; })()}
      </g>}
      {m === 'keluar' && <rect width="1080" height="1920" fill="#4a6a9a" opacity={0.08 + ease(T) * 0.1} />}
      <Kabut y={1000} f={f} o={m === 'keluar' ? 0.35 - ease(T) * 0.2 : 0.45} />
      <Kabut y={1450} f={f + 80} o={m === 'keluar' ? 0.25 - ease(T) * 0.15 : 0.35} sp={1.6} />
    </>);
  }

  if (m === 'pucuk') return svg(<>
    <Langit f={f} senja={1 - ease(T)} />
    {Array.from({length: 8}, (_, i) => { const a = -Math.PI / 2 + (i - 3.5) * 0.22; const bx = 540 + (i - 3.5) * 150; return <g key={i} transform={`rotate(${Math.sin(f / 18 + i) * 2.5} ${bx} 2000)`}>
      <path d={`M${bx} 2000 L${bx + Math.cos(a) * 1500} ${2000 + Math.sin(a) * 1500}`} stroke="#1a140e" strokeWidth={50 - Math.abs(i - 3.5) * 6} />
      {Array.from({length: 6}, (_, j) => { const t = 0.35 + j * 0.11; const px = bx + Math.cos(a) * 1500 * t, py = 2000 + Math.sin(a) * 1500 * t; const w = 220 - j * 30; return <path key={j} d={`M${px - w} ${py + 60} L${px} ${py - 80} L${px + w} ${py + 60} Z`} fill={j % 2 ? CM : CM_D} stroke={CM_L} strokeWidth="3" />; })}
    </g>; })}
    <Kabut y={1500} f={f} o={0.3} />
  </>);

  if (m === 'kaca_embun' || m === 'pov_jalan' || m === 'pov_lampu') {
    const wiper = m === 'kaca_embun' ? Math.sin(f / 9) * 70 : null;
    return svg(<g transform={`translate(0 ${rock})`}>
      <Langit f={f} h={900} />
      <Hutan f={f} y={950} n={12} h={520} dark={0.2} />
      <path d="M0 900 H1080 V1920 H0 Z" fill="#0c1610" />
      <Jalan f={f} spd={0.007} vy={900} bend={Math.sin(f / 80)} />
      {/* sorot lampu mobil ke depan / kiri */}
      <path d={m === 'pov_lampu' ? 'M300 1600 L-200 1000 L300 900 Z' : 'M220 1800 L430 950 H650 L860 1800 Z'} fill={LAMPU} opacity="0.16" />
      {m === 'pov_lampu' && <path d="M760 1600 L360 960 H620 Z" fill={LAMPU} opacity="0.08" />}
      <Kabut y={1000} f={f} o={0.5} sp={2} />
      <Kabut y={1300} f={f + 40} o={0.35} sp={2.5} />
      {m === 'kaca_embun' && <><Embun f={f} o={0.8} />
        <g transform={`rotate(${wiper} 300 1500)`}><path d="M300 1500 L300 700" stroke="#101010" strokeWidth="18" strokeLinecap="round" /><path d="M300 1500 L300 900" stroke="#2a2a2a" strokeWidth="8" /></g>
        {Array.from({length: 4}, (_, i) => <circle key={i} cx={400 + i * 90} cy="1000" r={70 + Math.sin(f / 4 + i) * 10} fill={LAMPU} opacity="0.12" />)}
      </>}
      <path d="M0 0 H1080 V200 Q540 160 0 200 Z" fill="#101214" />
      <path d="M0 1500 Q540 1440 1080 1500 V1920 H0 Z" fill="#141618" />
      <rect x="380" y="1560" width="320" height="80" rx="16" fill="#0a0a0a" />
      <circle cx="460" cy="1600" r="14" fill="#4ad8a0" opacity="0.6" /><circle cx="620" cy="1600" r="14" fill={LAMPU} opacity="0.5" />
    </g>);
  }

  if (m === 'kabin') {
    const look = Math.sin(f / 30) * 6;
    return svg(<g transform={`translate(0 ${rock})`}>
      <rect width="1080" height="1920" fill="#0c0e10" />
      <rect x="80" y="260" width="920" height="560" rx="60" fill="#1a2422" />
      <rect x="80" y="260" width="920" height="560" rx="60" fill={KBT} opacity={0.2 + 0.05 * Math.sin(f / 7)} />
      {[0, 1].map((i) => <g key={i} transform={`translate(${330 + i * 420} 1300)`}>
        <path d="M-150 400 Q-160 60 0 30 Q160 60 150 400 Z" fill="#141a1c" stroke="#2a3a3a" strokeWidth="5" />
        <g transform={`rotate(${i ? -look : look * 0.5} 0 -60)`}><ellipse cx="0" cy="-110" rx="90" ry="110" fill="#181e20" stroke="#2a3a3a" strokeWidth="5" />
          <ellipse cx={i ? -40 : 40} cy="-90" rx="40" ry="60" fill="#4ad8a0" opacity="0.07" /></g>
      </g>)}
      <ellipse cx="330" cy="1180" rx="140" ry="40" fill="none" stroke="#2a2a2a" strokeWidth="26" transform={`rotate(${Math.sin(f / 20) * 6} 330 1180)`} />
      <rect x="0" y="1500" width="1080" height="420" fill="#141618" />
      <rect x="380" y="1540" width="320" height="100" rx="18" fill="#0a0a0a" />
      <ellipse cx="540" cy="1590" rx="500" ry="300" fill="#4ad8a0" opacity="0.06" />
      <circle cx="460" cy="1590" r="16" fill="#4ad8a0" opacity="0.7" /><circle cx="620" cy="1590" r="16" fill={LAMPU} opacity="0.6" />
      {Array.from({length: 3}, (_, i) => <rect key={i} x={md(1300 - f * 20 - i * 500, 1400) - 200} y={500 + i * 40} width="200" height="8" fill={LAMPU} opacity="0.2" />)}
    </g>);
  }

  if (m === 'warung') return svg(<>
    <Langit f={f} h={900} />
    <Hutan f={f} y={900} n={10} h={600} dark={0.3} />
    <rect x="0" y="1400" width="1080" height="520" fill={ASPAL} />
    {[0, 1, 2].map((i) => { const x = 60 + i * 340; const lift = Math.sin(f / 4 + i) * 6 * (Math.floor(f / 30 + i) % 3 === 0 ? 1 : 0.2); return <g key={i}>
      <rect x={x} y="900" width="300" height="520" fill="#4a3624" stroke={INK} strokeWidth="8" />
      {Array.from({length: 7}, (_, j) => <rect key={j} x={x + 10} y={940 + j * 66} width="280" height="56" fill={j % 2 ? '#5a4430' : '#3e2e1e'} stroke="#2a1e12" strokeWidth="4" />)}
      <path d={`M${x - 30} ${900 + lift} L${x + 150} ${800 - lift} L${x + 330} 900 Z`} fill="#6a7276" stroke={INK} strokeWidth="6" />
      {Array.from({length: 6}, (_, j) => <path key={'s' + j} d={`M${x - 20 + j * 60} ${895 + lift * (1 - j / 6)} l40 -30`} stroke="#4a5256" strokeWidth="4" />)}
    </g>; })}
    <rect x="80" y="1000" width="200" height="40" fill="#c8b070" transform={`rotate(${Math.sin(f / 8) * 4} 180 1000)`} />
    <path d="M0 1400 L1080 1400" stroke="#e8e4d0" strokeWidth="6" opacity="0.4" />
    {(() => { const x = md(f * 14, 2600) - 800; return <path d={`M${x} 1700 L${x + 700} 1100 L${x + 1100} 1700 Z`} fill={LAMPU} opacity="0.08" />; })()}
    <Kabut y={1300} f={f} o={0.4} />
  </>);

  if (m === 'papan_arah') return svg(<>
    <rect width="1080" height="1920" fill="#0c1410" />
    <Hutan f={f} y={1500} n={8} h={900} dark={0.5} />
    <rect x="510" y="900" width="40" height="1100" fill="#4a4a46" stroke={INK} strokeWidth="6" />
    <g transform={`rotate(${Math.sin(f / 14) * 2.5} 530 760)`}>
      <path d="M150 600 H820 L930 720 L820 840 H150 Z" fill="#2a6a3a" stroke={INK} strokeWidth="10" />
      <path d="M170 620 H810 L905 720 L810 820 H170 Z" fill="none" stroke="#e8e8d8" strokeWidth="6" />
      <text x="500" y="705" fontSize="64" fontWeight="bold" fill="#e8e8d8" textAnchor="middle" fontFamily="sans-serif">MAGETAN</text>
      <text x="500" y="790" fontSize="44" fill="#e8e8d8" textAnchor="middle" fontFamily="sans-serif">Sarangan  12 km</text>
      {Array.from({length: 9}, (_, i) => <ellipse key={i} cx={180 + (i * 87) % 700} cy={620 + (i * 53) % 200} rx={30 + (i % 3) * 14} ry="16" fill="#8a4a24" opacity="0.8" />)}
      {Array.from({length: 5}, (_, i) => <circle key={'d' + i} cx={220 + i * 140} cy={850 + md(f * 4 + i * 60, 300)} r="7" fill="#c8d8d0" opacity="0.7" />)}
    </g>
    <Kabut y={1100} f={f} o={0.45} />
  </>);

  if (m === 'jurang' || m === 'lereng') return svg(<>
    <Langit f={f} moon={m === 'lereng'} />
    {[0, 1, 2].map((r) => <g key={r} opacity={0.5 + r * 0.25}><Hutan f={f + r * 30} y={900 + r * 360} n={11 + r * 2} h={600 + r * 200} dark={0.4 - r * 0.15} /></g>)}
    {m === 'lereng' && <rect width="1080" height="1920" fill="#c8d0d8" opacity="0.05" />}
    <Kabut y={900} f={f} o={0.5} sp={0.8} />
    <Kabut y={1400} f={f + 60} o={0.45} sp={1.3} />
  </>);

  if (m === 'atas_hutan' || m === 'turun') return svg(<>
    <rect width="1080" height="1920" fill="#0a140e" />
    {Array.from({length: 70}, (_, i) => <circle key={i} cx={(i * 157) % 1080} cy={(i * 263) % 1920} r={50 + (i % 4) * 16} fill={i % 2 ? CM : CM_D} stroke={CM_L} strokeWidth="3" />)}
    <path d="M520 -40 Q700 400 460 800 Q280 1200 600 1560 Q760 1760 640 1980" stroke={ASPAL} strokeWidth="110" fill="none" />
    <path d="M520 -40 Q700 400 460 800 Q280 1200 600 1560 Q760 1760 640 1980" stroke="#e8e4d0" strokeWidth="4" strokeDasharray="30 30" fill="none" opacity="0.4" />
    {m === 'turun' && <>
      <rect width="1080" height="1920" fill="#000" opacity="0.4" />
      {Array.from({length: 40}, (_, i) => <circle key={'k' + i} cx={300 + (i * 97) % 600} cy={1780 + (i * 31) % 130} r={3 + (i % 3)} fill={LAMPU} opacity={0.4 + 0.5 * Math.abs(Math.sin(f / 9 + i))} />)}
      {(() => { const t = ease(T); const pts = [[520, 0], [700, 400], [460, 800], [300, 1150], [600, 1560]]; const seg = Math.min(3, Math.floor(t * 4)); const lt = t * 4 - seg; const a = pts[seg], b = pts[seg + 1]; const x = a[0] + (b[0] - a[0]) * lt, y = a[1] + (b[1] - a[1]) * lt; return <g><circle cx={x} cy={y} r="14" fill={LAMPU} /><circle cx={x} cy={y} r="70" fill={LAMPU} opacity="0.2" /></g>; })()}
    </>}
    <g opacity="0.6">{[0, 1, 2].map((i) => <ellipse key={i} cx={md(f * (2 + i) + i * 400, 1700) - 300} cy={300 + i * 600} rx="420" ry="150" fill="#e0e0d0" opacity="0.35" filter="url(#cs-ab)" />)}<Blur id="cs-ab" s={40} /></g>
  </>);

  if (m === 'marka') {
    const spd = 0.01;
    return svg(<>
      <rect width="1080" height="1920" fill="#2a2a22" />
      <rect y="0" width="1080" height="1920" fill={ASPAL} />
      {Array.from({length: 90}, (_, i) => <circle key={i} cx={(i * 131) % 1080} cy={md((i * 211) + f * 8, 1920)} r={3 + (i % 3)} fill="#2c2e30" />)}
      {Array.from({length: 6}, (_, i) => { const k = md(i / 6 + f * spd, 1); const y = 300 + 1700 * k * k; return <rect key={i} x={540 - (20 + 80 * k)} y={y} width={40 + 160 * k} height={60 + 380 * k} fill="#e8e4d0" opacity={0.25 + 0.5 * k} />; })}
      <defs><linearGradient id="cs-mk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={KBT} stopOpacity="1" /><stop offset="0.55" stopColor={KBT} stopOpacity="0" /></linearGradient></defs>
      <rect width="1080" height="1920" fill="url(#cs-mk)" opacity="0.85" />
      <Kabut y={700} f={f} o={0.6} sp={2} />
    </>);
  }

  if (m === 'tepi_aspal' || m === 'tebing' || m === 'tebing_semak') {
    return svg(<>
      <Langit f={f} h={1100} />
      {m === 'tepi_aspal' ? <>
        <Hutan f={f} y={1300} n={9} h={1000} dark={0.25} />
        <rect x="0" y="1400" width="1080" height="520" fill={ASPAL} />
        <path d="M0 1420 H1080" stroke="#e8e4d0" strokeWidth="8" opacity="0.5" />
        <path d="M1080 1900 L200 1300 L1080 1200 Z" fill={LAMPU} opacity="0.12" />
      </> : <>
        <path d="M-40 1920 V500 Q200 380 380 520 Q600 300 800 480 Q960 360 1120 500 V1920 Z" fill="#2a2018" stroke="#4a3a28" strokeWidth="6" />
        {Array.from({length: 12}, (_, i) => <path key={i} d={`M${(i * 97) % 1080} ${560 + (i * 131) % 900} q60 40 120 10`} stroke="#1a140e" strokeWidth="8" fill="none" />)}
        {Array.from({length: 9}, (_, i) => <Cemara key={'c' + i} x={60 + i * 120} y={520 + (i % 2) * 40} h={420} f={f + i} c={CM_D} />)}
        {Array.from({length: 18}, (_, i) => <g key={'s' + i} transform={`rotate(${Math.sin(f / 9 + i) * 6} ${(i * 67) % 1080} 1500)`}>{[0, 1, 2].map((j) => <path key={j} d={`M${(i * 67) % 1080} 1560 q${(j - 1) * 50} -260 ${(j - 1) * 90} -${380 + (i % 4) * 60}`} stroke={j % 2 ? CM_L : CM} strokeWidth="18" fill="none" />)}</g>)}
        <rect x="0" y="1560" width="1080" height="360" fill={ASPAL} />
        {m === 'tebing_semak' && <path d="M1080 1900 L300 1200 L1080 1000 Z" fill={LAMPU} opacity="0.1" />}
      </>}
      <Kabut y={1200} f={f} o={0.4} sp={1.4} />
    </>);
  }

  if (m === 'lampu_kuning') return svg(<>
    <rect width="1080" height="1920" fill="#0a0c08" />
    <ellipse cx="900" cy="700" rx="700" ry="900" fill={LAMPU} opacity="0.12" />
    <Kabut y={700} f={f} o={0.35} sp={2} /><Kabut y={1400} f={f + 30} o={0.3} sp={2} />
  </>);

  if (m === 'batang') return svg(<>
    <rect width="1080" height="1920" fill="#0a120c" />
    <rect x="300" y="0" width="480" height="1920" fill="#3a2e22" stroke={INK} strokeWidth="10" />
    {Array.from({length: 16}, (_, i) => <path key={i} d={`M${320 + (i % 4) * 110} ${i * 130} q20 60 0 120`} stroke="#1e160e" strokeWidth="10" fill="none" />)}
    {Array.from({length: 8}, (_, i) => <rect key={'b' + i} x={330 + (i * 61) % 420} y={(i * 233) % 1800} width="60" height="120" rx="10" fill="#4a3a2a" />)}
    {Array.from({length: 6}, (_, i) => { const p = md(f / 25 + i / 6, 1); return <rect key={'p' + i} x={480 + i * 30 + p * 40} y={900 + p * 900} width="16" height="10" fill="#5a4630" transform={`rotate(${f * 8 + i * 60} ${480 + i * 30} ${900 + p * 900})`} />; })}
    <Kabut y={600} f={f} o={0.3} />
  </>);

  if (m === 'ranting') return svg(<>
    <rect width="1080" height="1920" fill="#0a120e" />
    <ellipse cx="300" cy="300" rx="600" ry="500" fill="#e8e8d0" opacity="0.05" />
    {[0, 1, 2].map((r) => <g key={r} transform={`rotate(${Math.sin(f / (14 + r * 4) + r) * 5} ${-60} ${500 + r * 500})`}>
      <path d={`M-60 ${500 + r * 500} Q500 ${450 + r * 500} 1100 ${560 + r * 500}`} stroke="#2a1e14" strokeWidth={30 - r * 6} fill="none" />
      {Array.from({length: 14}, (_, i) => { const x = 40 + i * 76; const y = 490 + r * 500 + Math.sin(i) * 10; return <g key={i}>{Array.from({length: 7}, (_, j) => <path key={j} d={`M${x} ${y} l${Math.cos(j * 0.9 - 2.7) * 90} ${Math.sin(j * 0.9 - 2.7) * 90 + 60}`} stroke={j % 2 ? CM_L : CM} strokeWidth="6" />)}</g>; })}
    </g>)}
    {Array.from({length: 10}, (_, i) => { const p = md(f / 30 + i / 10, 1); return <circle key={'d' + i} cx={100 + i * 95} cy={600 + p * 1200} r="7" fill="#c8d8d0" opacity={0.8 * (1 - p)} />; })}
  </>);

  if (m === 'tombol') {
    const P = 60; const p = md(f, P) / P; const press = p < 0.3 ? Math.sin(p / 0.3 * Math.PI) * 30 : 0;
    return svg(<g transform={`translate(0 ${rock})`}>
      <rect width="1080" height="1920" fill="#0e1012" />
      <rect x="0" y="700" width="1080" height="1220" fill="#1c1e22" />
      <rect x="160" y="820" width="760" height="380" rx="40" fill="#121416" stroke="#2a2c30" strokeWidth="8" />
      {[0, 1].map((i) => <g key={i}><rect x={260 + i * 300} y="900" width="200" height="220" rx="20" fill="#26282c" stroke="#3a3c40" strokeWidth="6" /><path d={`M${360 + i * 300} 950 l-30 40 h60 Z M${360 + i * 300} 1070 l-30 -40 h60 Z`} fill="#6a6e74" /></g>)}
      <rect x="760" y="960" width="110" height="110" rx="16" fill={p < 0.3 ? '#c83a2a' : '#5a2a22'} stroke="#3a3c40" strokeWidth="6" />
      <path d="M795 1010 h40 v40 h-40 Z M802 1010 v-14 a13 13 0 0 1 26 0 v14" stroke="#e8e8e0" strokeWidth="6" fill="none" />
      <g transform={`translate(0 ${press})`}>
        <path d="M1100 1700 Q960 1400 900 1150 L840 1100 Q800 1060 820 1020 L860 1000 Q900 1010 940 1080 L1080 1240 Z" fill="#b07a52" stroke={INK} strokeWidth="8" />
        <path d="M1100 1500 Q1000 1300 960 1200" stroke="#8a5a3a" strokeWidth="6" fill="none" />
      </g>
      <rect width="1080" height="1920" fill={KBT} opacity="0.05" />
    </g>);
  }

  if (m === 'kaca_belakang' || m === 'telapak') {
    const show = m === 'kaca_belakang' ? (T > 0.2 && T < 0.75 ? Math.min(1, (T - 0.2) * 6, (0.75 - T) * 6) : 0) : 0;
    const tel = ease((T - 0.15) / 0.5);
    return svg(<g transform={`translate(0 ${rock})`}>
      <rect width="1080" height="1920" fill="#0c0e10" />
      <rect x="100" y="400" width="880" height="900" rx="80" fill="#0e1612" />
      <Kabut y={800} f={f} o={0.4} sp={2} />
      <g opacity={show}>
        <ellipse cx="420" cy="820" rx="110" ry="50" fill={MERAH} opacity="0.3" /><ellipse cx="660" cy="820" rx="110" ry="50" fill={MERAH} opacity="0.3" />
        <ellipse cx="420" cy="820" rx="44" ry="20" fill="#ff5030" /><ellipse cx="660" cy="820" rx="44" ry="20" fill="#ff5030" />
      </g>
      {m === 'telapak' && <><Embun f={f} o={0.75} />
        <g opacity={tel}>
          <path d="M430 1180 Q400 960 460 880 L700 890 Q760 960 720 1190 Q580 1250 430 1180 Z" fill="#0e1614" opacity="0.8" />
          {[0, 1, 2, 3].map((i) => <g key={i}><path d={`M${470 + i * 70} 900 L${450 + i * 76} ${600 - Math.abs(i - 1.5) * 60}`} stroke="#0e1614" strokeWidth="44" strokeLinecap="round" opacity="0.8" />
            <path d={`M${450 + i * 76} ${600 - Math.abs(i - 1.5) * 60} L${446 + i * 78} ${460 - Math.abs(i - 1.5) * 60}`} stroke="#c8d0c8" strokeWidth="22" strokeLinecap="round" /><path d={`M${450 + i * 76} ${600 - Math.abs(i - 1.5) * 60} L${446 + i * 78} ${460 - Math.abs(i - 1.5) * 60}`} stroke="#000" strokeWidth="13" strokeLinecap="round" /></g>)}
          <path d="M430 1080 Q360 1020 330 920" stroke="#0e1614" strokeWidth="44" strokeLinecap="round" opacity="0.8" />
          {[0, 1, 2].map((i) => <path key={'t' + i} d={`M${480 + i * 90} 1190 v${60 + md(f * 3 + i * 50, 260)}`} stroke="#0e1614" strokeWidth="10" opacity="0.6" />)}
        </g></>}
      <path d="M0 0 H1080 V1920 H0 Z M100 480 Q100 400 180 400 H900 Q980 400 980 480 V1220 Q980 1300 900 1300 H180 Q100 1300 100 1220 Z" fillRule="evenodd" fill="#16181a" />
      <rect x="0" y="1300" width="1080" height="620" fill="#121416" />
    </g>);
  }

  if (m === 'sarung_tangan') return svg(<>
    <Langit f={f} h={1000} />
    <Hutan f={f} y={1050} n={12} h={700} dark={0.3} />
    <path d="M0 1050 H1080 V1920 H0 Z" fill="#0c1610" />
    <path d="M-100 1920 Q300 1500 700 1300 Q900 1200 1200 1180 V1400 Q900 1420 760 1520 Q500 1700 400 1920 Z" fill={ASPAL} />
    <g transform={`translate(260 1640) rotate(${-20 + Math.sin(f / 10) * 2})`}>
      <path d="M-80 60 Q-90 -40 -40 -70 L60 -60 Q110 -20 100 60 Z" fill="#1a1a1c" stroke="#5a5a5e" strokeWidth="5" />
      {[0, 1, 2, 3].map((i) => <rect key={i} x={-60 + i * 36} y={-150} width="30" height="90" rx="14" fill="#1a1a1c" stroke="#5a5a5e" strokeWidth="5" />)}
      <rect x="-90" y="50" width="200" height="40" rx="10" fill="#c83a2a" />
    </g>
    {Array.from({length: 8}, (_, i) => { const p = md(f / 30 + i / 8, 1); return <ellipse key={i} cx={p * 1200 - 60} cy={1500 + i * 40 - Math.sin(p * 6) * 30} rx="14" ry="6" fill="#3a5a2a" opacity={0.7 * (1 - p)} />; })}
    <Kabut y={1300} f={f} o={0.35} />
  </>);

  return svg(<rect width="1080" height="1920" fill="#000" />);
};
export default Cemorosewu;
