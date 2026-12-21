import React from 'react';
import type {AssetProps} from '../../engine/types';

// Pantai Parangtritis malam: pasir hitam basah, ombak besar pantai selatan, buih hijau pucat, gumuk pasir, cemara udang, warung bambu.
// Warna: biru laut malam + hijau pucat ombak. SEMUA pose bergerak (ombak bergulung, buih maju-mundur, angin, kain berkibar, orang bergerak).
const INK = '#040608';
const LAUT = '#0c2038', LAUT_L = '#1c466a', BUIH = '#cfe8dc', HIJ = '#9ad8b0', PASIR = '#17181d', PASIR_L = '#2a2c34', CEMARA = '#1a3a2e';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };
const md = (a: number, b: number) => ((a % b) + b) % b;

const Blur = ({id, s}: {id: string; s: number}) => <defs><filter id={id} x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation={s} /></filter></defs>;
const Kabut: React.FC<{y: number; f: number; o?: number}> = ({y, f, o = 0.25}) => (
  <g opacity={o} filter="url(#pt-kb)"><Blur id="pt-kb" s={44} />
    <ellipse cx={540 + Math.sin(f / 40) * 120} cy={y} rx="760" ry="110" fill="#7a9ab8" />
    <ellipse cx={400 - Math.sin(f / 29) * 100} cy={y + 150} rx="640" ry="90" fill="#7a9ab8" opacity="0.8" />
  </g>
);
const Langit: React.FC<{f: number; senja?: number; moon?: boolean; h?: number}> = ({f, senja = 0, moon = true, h = 1920}) => <g>
  <defs><linearGradient id="pt-l" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#040a18" /><stop offset="0.7" stopColor={senja ? '#2a3a6a' : '#0c1a34'} /><stop offset="1" stopColor={senja ? '#c87a6a' : '#1c3050'} /></linearGradient></defs>
  <rect width="1080" height={h} fill="url(#pt-l)" />
  {senja > 0 && <rect width="1080" height={h} fill="#0a1430" opacity={senja} />}
  {Array.from({length: 30}, (_, i) => <circle key={i} cx={(i * 197) % 1080} cy={(i * 131) % (h * 0.6)} r={1.5 + (i % 3)} fill="#e8f0ff" opacity={0.3 + 0.5 * Math.abs(Math.sin(f / 15 + i))} />)}
  {moon && <><circle cx="800" cy="280" r="46" fill="#e8eee0" opacity="0.85" /><circle cx="782" cy="270" r="44" fill="#0c1a34" opacity="0.9" /><circle cx="800" cy="280" r="160" fill="#c8d8e0" opacity="0.07" /></>}
</g>;
// laut: baris ombak bergerak + ombak besar bergulung + pantulan bulan
const Laut: React.FC<{f: number; y0: number; y1: number; big?: number; moonX?: number}> = ({f, y0, y1, big = 1, moonX = 800}) => {
  const rows = 9;
  return <g>
    <rect x="0" y={y0} width="1080" height={y1 - y0} fill={LAUT} />
    {Array.from({length: rows}, (_, r) => {
      const k = r / (rows - 1); const y = y0 + (y1 - y0) * k * k; const amp = 4 + 22 * k * big; const wl = 120 + 260 * k;
      let d = `M-40 ${y}`; for (let x = -40; x <= 1120; x += 40) d += ` L${x} ${y + Math.sin((x + f * (2 + 4 * k)) / wl * Math.PI * 2) * amp}`;
      return <path key={r} d={d} stroke={k > 0.6 ? HIJ : LAUT_L} strokeWidth={2 + 8 * k} fill="none" opacity={0.25 + 0.45 * k} />;
    })}
    <path d={`M${moonX - 30} ${y0} L${moonX - 160} ${y1} H${moonX + 160} L${moonX + 30} ${y0} Z`} fill="#c8d8e0" opacity="0.06" />
    {Array.from({length: 8}, (_, i) => <rect key={'m' + i} x={moonX - 60 + Math.sin(f / 6 + i) * 40 - i * 8} y={y0 + 20 + i * (y1 - y0) / 9} width={60 + i * 18} height="5" fill="#e8f0e8" opacity="0.25" />)}
  </g>;
};
// buih yang maju-mundur di pasir (y garis buih)
const Buih: React.FC<{f: number; y: number; amp?: number; period?: number}> = ({f, y, amp = 120, period = 110}) => {
  const ph = (f % period) / period; const adv = Math.sin(ph * Math.PI * 2) * amp; const yy = y + adv;
  let d = `M-40 ${yy}`; for (let x = -40; x <= 1120; x += 30) d += ` L${x} ${yy + Math.sin(x / 70 + f / 10) * 14}`;
  return <g>
    <path d={`${d} L1120 ${y - amp - 200} L-40 ${y - amp - 200} Z`} fill={LAUT_L} opacity="0.55" />
    <path d={d} stroke={BUIH} strokeWidth="18" fill="none" opacity="0.85" />
    <path d={d} stroke={HIJ} strokeWidth="44" fill="none" opacity="0.2" transform="translate(0 -20)" />
    {Array.from({length: 16}, (_, i) => <circle key={i} cx={i * 70 + Math.sin(f / 8 + i) * 10} cy={yy - 20 + Math.sin(i * 2.3) * 16} r={5 + (i % 3) * 3} fill={BUIH} opacity="0.7" />)}
    <rect x="0" y={yy + 10} width="1080" height="60" fill="#3a5a6a" opacity="0.18" />
  </g>;
};
const Orang: React.FC<{x: number; y: number; s: number; f: number; c: string; kid?: boolean; ph?: number; duduk?: boolean}> = ({x, y, s, f, c, kid, ph = 0, duduk}) => {
  const fl = Math.sin(f / 4 + ph) * 8;
  return <g transform={`translate(${x} ${y}) scale(${s * (kid ? 0.62 : 1)})`}>
    {duduk ? <path d="M-40 0 Q0 -20 40 0" stroke="#0a0c10" strokeWidth="30" strokeLinecap="round" /> : <><path d="M-12 -110 L-16 0 M12 -110 L16 0" stroke="#0a0c10" strokeWidth="18" strokeLinecap="round" /></>}
    <path d={`M-34 ${duduk ? -10 : -110} Q-40 -200 0 -210 Q40 -200 34 ${duduk ? -10 : -110} L${44 + fl} ${duduk ? -30 : -130} Z`} fill={c} stroke={INK} strokeWidth="4" />
    <circle cx="0" cy="-236" r="28" fill="#1a1c22" stroke={INK} strokeWidth="4" />
    <path d={`M-26 -246 Q0 -272 26 -246 L${34 + fl} -230 Z`} fill="#0a0a0c" />
  </g>;
};
const KainHijau: React.FC<{f: number; x: number; y: number; s?: number; o?: number}> = ({f, x, y, s = 1, o = 1}) => {
  const p = (i: number) => Math.sin(f / 5 + i * 0.9) * 26;
  return <g transform={`translate(${x} ${y}) scale(${s})`} opacity={o}>
    <path d={`M-200 0 Q-100 ${-30 + p(0)} 0 ${p(1) - 10} Q100 ${p(2) - 40} 220 ${p(3) - 20} L240 ${80 + p(4)} Q120 ${60 + p(2)} 0 ${90 + p(1)} Q-100 ${70 + p(0)} -190 90 Z`} fill={HIJ} stroke={INK} strokeWidth="6" />
    <path d={`M-150 30 Q-40 ${30 + p(1)} 60 ${40 + p(2)} Q160 ${30 + p(3)} 210 ${40 + p(4)}`} stroke="#6aa882" strokeWidth="8" fill="none" />
  </g>;
};
const Cemara: React.FC<{x: number; y: number; h: number; f: number}> = ({x, y, h, f}) => <g transform={`rotate(${Math.sin(f / 18 + x) * 3} ${x} ${y})`}>
  <rect x={x - 8} y={y - h * 0.3} width="16" height={h * 0.3} fill="#0a0e0c" />
  {[0, 1, 2, 3].map((i) => <path key={i} d={`M${x - h * (0.28 - i * 0.05)} ${y - h * 0.25 - i * h * 0.17} L${x} ${y - h * 0.55 - i * h * 0.15} L${x + h * (0.28 - i * 0.05)} ${y - h * 0.25 - i * h * 0.17} Z`} fill={CEMARA} stroke="#4a6a5a" strokeWidth="4" />)}
</g>;

const Parangtritis: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const m = pose ?? 'senja';
  const T = f / Math.max(1, D);
  const svg = (c: React.ReactNode) => <svg width={1080} height={1920} viewBox="0 0 1080 1920">{c}</svg>;
  const step = Math.abs(Math.sin(f / 7)) * 14;

  if (m === 'senja' || m === 'arus' || m === 'langit_warung') {
    const big = m === 'arus' ? 1.8 : 1.2;
    const breakP = md(f, 90) / 90;
    return svg(<>
      <Langit f={f} senja={m === 'senja' ? ease(T) * 0.8 : 0.9} moon={m !== 'senja' || T > 0.5} h={900} />
      <Laut f={f} y0={880} y1={1300} big={big} />
      {/* ombak besar bergulung lalu pecah */}
      <g opacity={breakP < 0.7 ? 1 : 1 - (breakP - 0.7) / 0.3}>
        <path d={`M-40 ${1240 - breakP * 60} Q300 ${1120 - breakP * 120} 540 ${1180 - breakP * 90} Q800 ${1100 - breakP * 140} 1120 ${1230 - breakP * 60} V1320 H-40 Z`} fill={LAUT_L} />
        <path d={`M-40 ${1240 - breakP * 60} Q300 ${1120 - breakP * 120} 540 ${1180 - breakP * 90} Q800 ${1100 - breakP * 140} 1120 ${1230 - breakP * 60}`} stroke={BUIH} strokeWidth={10 + breakP * 30} fill="none" opacity={0.6 + breakP * 0.4} />
      </g>
      <rect x="0" y="1300" width="1080" height="620" fill={PASIR} />
      <Buih f={f} y={1360} amp={60} />
      {Array.from({length: 10}, (_, i) => <ellipse key={i} cx={(i * 211) % 1080} cy={1500 + (i * 97) % 380} rx={60 + (i % 3) * 40} ry="6" fill="#4a6a8a" opacity="0.25" />)}
      {m === 'langit_warung' && <g>
        {[0, 1, 2, 3, 4].map((i) => <g key={i}><rect x={80 + i * 60} y={1240} width="40" height="34" fill="#2a1e14" /><circle cx={100 + i * 60} cy={1232} r={8} fill="#ffc870" opacity={0.7 + 0.3 * Math.sin(f / 5 + i)} /><circle cx={100 + i * 60} cy={1232} r={40} fill="#ffc870" opacity="0.12" /></g>)}
      </g>}
      {m === 'arus' && Array.from({length: 6}, (_, i) => <circle key={'s' + i} cx={md(i * 190 + f * 3, 1080)} cy={1250 - ((f * 4 + i * 40) % 140)} r="6" fill={BUIH} opacity="0.6" />)}
      <Kabut y={1200} f={f} o={0.18} />
    </>);
  }

  if (m === 'keluarga') return svg(<>
    <Langit f={f} senja={0.5} moon={false} h={900} />
    <Laut f={f} y0={880} y1={1320} />
    <rect x="0" y="1300" width="1080" height="620" fill={PASIR} />
    <Buih f={f} y={1370} amp={50} />
    <Orang x={330} y={1560} s={1.6} f={f} c="#2a2e3a" ph={0} />
    <Orang x={520} y={1560} s={1.55} f={f} c="#3a2a3a" ph={1} />
    <Orang x={650} y={1560} s={1.6} f={f} c="#1e2a3a" kid ph={2} />
    <g transform={`rotate(${-20 + Math.sin(f / 12) * 12} 700 1350)`}><path d="M700 1350 L800 1290" stroke="#1a1c22" strokeWidth="18" strokeLinecap="round" /></g>
    <Orang x={790} y={1560} s={1.6} f={f} c="#2a3a2e" kid ph={3} />
    <rect y="1560" width="1080" height="360" fill={PASIR} />
    {Array.from({length: 8}, (_, i) => <ellipse key={i} cx={200 + i * 100} cy={1580 + (i % 2) * 30} rx="60" ry="5" fill="#4a6a8a" opacity="0.3" />)}
  </>);

  if (m === 'kain_hijau' || m === 'kain_tenggelam') {
    const tenggelam = m === 'kain_tenggelam'; const pull = ease(T);
    return svg(<>
      <rect width="1080" height="1920" fill={PASIR} />
      {Array.from({length: 40}, (_, i) => <circle key={i} cx={(i * 173) % 1080} cy={(i * 311) % 1920} r={2 + (i % 3)} fill={PASIR_L} />)}
      {tenggelam ? <>
        <rect x="0" y="0" width="1080" height="900" fill={LAUT} />
        <Buih f={f} y={900} amp={90} period={90} />
        <KainHijau f={f} x={540} y={1300 - pull * 600} s={1.2 - pull * 0.5} o={1 - pull * 0.75} />
        <rect x="0" y="0" width="1080" height={Math.max(0, 900 - pull * 0)} fill={LAUT} opacity={0.2 + pull * 0.3} />
      </> : <>
        <rect x="0" y="0" width="1080" height="500" fill={LAUT} />
        <Buih f={f} y={560} amp={70} />
        <KainHijau f={f} x={540 + Math.sin(f / 20) * 30} y={1150} s={1.3} />
        {Array.from({length: 6}, (_, i) => { const p = md(f / 30 + i / 6, 1); return <circle key={'p' + i} cx={100 + p * 900} cy={1000 + i * 80 + Math.sin(p * 6) * 20} r="4" fill="#8a8a8a" opacity={0.6 * (1 - p)} />; })}
      </>}
      <rect width="1080" height="1920" fill="#000" opacity="0.2" />
    </>);
  }

  if (m === 'pov_pasir') return svg(<g transform={`translate(0 ${step})`}>
    <Langit f={f} h={760} />
    <Laut f={f} y0={740} y1={1100} />
    <rect x="0" y="1080" width="1080" height="860" fill={PASIR} />
    <Buih f={f} y={1150} amp={90} />
    {Array.from({length: 7}, (_, i) => { const k = md(i / 7 + f * 0.006, 1); return <ellipse key={i} cx={540 + (i % 2 ? 1 : -1) * 120 * k} cy={1200 + 720 * k * k} rx={20 + 60 * k} ry={8 + 30 * k} fill="#0a0a0e" opacity="0.7" />; })}
    {Array.from({length: 12}, (_, i) => <ellipse key={'w' + i} cx={(i * 197) % 1080} cy={1300 + (i * 61) % 600} rx="80" ry="5" fill="#4a6a8a" opacity="0.3" />)}
    <Kabut y={1000} f={f} o={0.2} />
  </g>);

  if (m === 'atas_duduk' || m === 'pantai_atas' || m === 'jejak') {
    const diag = (y: number, amp: number) => { const yy = y + Math.sin(f / 18) * amp; let d = `M-40 ${yy}`; for (let x = -40; x <= 1120; x += 30) d += ` L${x} ${yy + Math.sin(x / 90 + f / 12) * 18 - x * 0.25}`; return d; };
    if (m === 'jejak') {
      const p = md(f, 120) / 120; const wash = p < 0.5 ? p / 0.5 : 1 - (p - 0.5) / 0.5; const erase = ease((T - 0.45) / 0.55);
      return svg(<>
        <rect width="1080" height="1920" fill={PASIR} />
        {Array.from({length: 60}, (_, i) => <circle key={i} cx={(i * 173) % 1080} cy={(i * 311) % 1920} r={2 + (i % 3)} fill={PASIR_L} />)}
        {Array.from({length: 6}, (_, i) => <g key={i} transform={`translate(${430 + (i % 2) * 150} ${1700 - i * 260}) rotate(-8)`} opacity={(1 - erase) * 0.9}>
          <path d="M-30 40 Q-44 -20 -26 -60 Q0 -80 26 -60 Q40 -20 26 40 Q0 66 -30 40 Z" fill="#3a4a5a" stroke="#8aa0b8" strokeWidth="4" />
          {[-30, -12, 4, 19, 32].map((dx, j) => <circle key={j} cx={dx} cy={-100 + Math.abs(dx) * 0.5} r={j === 0 ? 13 : 9} fill="#3a4a5a" stroke="#8aa0b8" strokeWidth="3" />)}
        </g>)}
        <path d={`M-40 -40 H1120 V${200 + wash * 1300} Q540 ${300 + wash * 1300} -40 ${220 + wash * 1300} Z`} fill={LAUT_L} opacity="0.6" />
        <path d={`M-40 ${220 + wash * 1300} Q540 ${300 + wash * 1300} 1120 ${200 + wash * 1300}`} stroke={BUIH} strokeWidth="26" fill="none" opacity="0.9" />
        {Array.from({length: 14}, (_, i) => <circle key={'b' + i} cx={i * 80 + 20} cy={250 + wash * 1300 + Math.sin(i) * 20} r={8 + (i % 3) * 4} fill={BUIH} />)}
      </>);
    }
    return svg(<>
      <rect width="1080" height="1920" fill={PASIR} />
      {Array.from({length: 50}, (_, i) => <circle key={i} cx={(i * 173) % 1080} cy={(i * 311) % 1920} r={2 + (i % 3)} fill={PASIR_L} />)}
      <path d={`${diag(700, 60)} L1120 -40 L-40 -40 Z`} fill={LAUT} />
      <path d={diag(700, 60)} stroke={BUIH} strokeWidth="20" fill="none" opacity="0.85" />
      <path d={diag(640, 40)} stroke={HIJ} strokeWidth="10" fill="none" opacity="0.4" />
      <path d={diag(520, 30)} stroke={LAUT_L} strokeWidth="10" fill="none" opacity="0.6" />
      {m === 'atas_duduk' && <>
        {[0, 1, 2, 3, 4, 5].map((i) => <g key={i}><rect x={820 + (i % 2) * 120} y={1300 + i * 90} width="110" height="70" fill="#3a2a1a" /><circle cx={875 + (i % 2) * 120} cy={1335 + i * 90} r="50" fill="#ffc870" opacity={0.2 + 0.08 * Math.sin(f / 5 + i)} /></g>)}
        {[0, 1].map((i) => <g key={'o' + i} transform={`translate(${420 + i * 110} ${1060})`}>
          <ellipse cx="0" cy="0" rx="56" ry="40" fill={i ? '#4a6a8a' : '#6a4a5a'} stroke="#c8d4e0" strokeWidth="4" />
          <circle cx="0" cy={-30 + Math.sin(f / 20 + i) * 4} r="26" fill="#2a2a32" stroke="#c8d4e0" strokeWidth="3" />
          <ellipse cx="20" cy="110" rx="70" ry="22" fill="#000" opacity="0.4" transform={`rotate(30 20 110)`} />
        </g>)}
      </>}
      {m === 'pantai_atas' && <><rect width="1080" height="1920" fill="#000" opacity="0.4" /><Kabut y={600} f={f} o={0.45} /><Kabut y={1200} f={f + 30} o={0.35} /></>}
    </>);
  }

  if (m === 'buih' || m === 'cahaya_hijau' || m === 'kabut_laut' || m === 'air_hitam' || m === 'malam_laut' || m === 'kabut') {
    if (m === 'air_hitam') return svg(<>
      <rect width="1080" height="1920" fill="#040a14" />
      {Array.from({length: 22}, (_, i) => { const y = 200 + i * 80; let d = `M-40 ${y}`; for (let x = -40; x <= 1120; x += 30) d += ` L${x} ${y + Math.sin((x + f * 3 + i * 40) / 90) * (6 + i)}`; return <path key={i} d={d} stroke={i % 3 ? '#1c3a5a' : '#4a7aa8'} strokeWidth={3 + i * 0.4} fill="none" opacity={0.4 + (i % 4) * 0.12} />; })}
      {Array.from({length: 10}, (_, i) => <ellipse key={'g' + i} cx={540 + Math.sin(f / 9 + i) * 80} cy={500 + i * 110} rx={60 + i * 10} ry="5" fill="#8ab8e8" opacity="0.35" />)}
    </>);
    if (m === 'malam_laut' || m === 'kabut') return svg(<>
      <Langit f={f} moon={false} h={1920} />
      <Laut f={f} y0={1300} y1={1920} />
      <Kabut y={900} f={f} o={m === 'kabut' ? 0.55 : 0.2} /><Kabut y={1500} f={f + 50} o={m === 'kabut' ? 0.45 : 0.15} />
    </>);
    const blink = m === 'cahaya_hijau' ? (T > 0.25 && T < 0.6 ? Math.abs(Math.sin(f / 3)) * (1 - Math.abs(T - 0.42) / 0.18) : 0) : 0;
    return svg(<>
      <Langit f={f} h={760} />
      <Laut f={f} y0={740} y1={1500} big={1.5} />
      {m === 'buih' && Array.from({length: 3}, (_, i) => { const p = md(f / 70 + i / 3, 1); const y = 900 + p * 600; return <g key={i} opacity={1 - p * 0.6}>
        <path d={`M-40 ${y} Q270 ${y - 40 - 30 * Math.sin(p * 3)} 540 ${y} Q810 ${y + 30} 1120 ${y - 20}`} stroke={BUIH} strokeWidth={10 + p * 40} fill="none" />
        {Array.from({length: 10}, (_, j) => <circle key={j} cx={j * 110 + 40} cy={y - 20 - Math.abs(Math.sin(j + f / 7)) * 50 * (1 - p)} r={6 + (j % 3) * 4} fill={BUIH} />)}
      </g>; })}
      {m === 'kabut_laut' && <><Kabut y={1000} f={f} o={0.55} /><Kabut y={1300} f={f + 40} o={0.5} /><rect width="1080" height="1920" fill="#7a9ab8" opacity="0.08" /></>}
      {m === 'cahaya_hijau' && <g opacity={blink}>
        <circle cx="620" cy="1080" r="18" fill="#c8ffd8" /><circle cx="620" cy="1080" r="90" fill={HIJ} opacity="0.35" /><circle cx="620" cy="1080" r="240" fill={HIJ} opacity="0.08" />
      </g>}
      <rect x="0" y="1500" width="1080" height="420" fill={PASIR} />
      <Buih f={f} y={1540} amp={60} />
    </>);
  }

  if (m === 'rumput_laut') return svg(<>
    <rect width="1080" height="1920" fill={PASIR} />
    {Array.from({length: 60}, (_, i) => <circle key={i} cx={(i * 173) % 1080} cy={(i * 311) % 1920} r={2 + (i % 3)} fill={PASIR_L} />)}
    {Array.from({length: 10}, (_, i) => <ellipse key={'w' + i} cx={(i * 211) % 1080} cy={300 + (i * 157) % 1400} rx="120" ry="6" fill="#4a6a8a" opacity="0.3" />)}
    {[0, 1].map((k) => { const x = md(f * (3 + k) + k * 600, 1500) - 300; return <g key={k} transform={`translate(${x} ${900 + k * 380}) rotate(${f * (2 + k)})`}>
      {Array.from({length: 7}, (_, i) => <path key={i} d={`M0 0 q${40 + i * 10} ${-60 + i * 20} ${120 + i * 12} ${-20 + i * 25}`} stroke={i % 2 ? '#5a4a2a' : '#3a4a2a'} strokeWidth={10 - i * 0.6} fill="none" transform={`rotate(${i * 52})`} />)}
    </g>; })}
    {Array.from({length: 12}, (_, i) => { const p = md(f / 20 + i / 12, 1); return <path key={'s' + i} d={`M${p * 1200 - 100} ${400 + i * 110} h-${60 + i * 6}`} stroke="#8a8a90" strokeWidth="3" opacity={0.4 * (1 - p)} />; })}
  </>);

  if (m === 'papan' || m === 'menara') return svg(<>
    <Langit f={f} h={1100} />
    <Laut f={f} y0={1060} y1={1360} />
    <rect x="0" y="1340" width="1080" height="580" fill={PASIR} />
    <Buih f={f} y={1400} amp={50} />
    {m === 'papan' ? <g transform={`rotate(${-9 + Math.sin(f / 9) * 1.2} 420 1720)`}>
      <rect x="400" y="1000" width="26" height="720" fill="#5a4630" stroke={INK} strokeWidth="5" />
      <rect x="220" y="760" width="420" height="280" rx="12" fill="#c83a2a" stroke={INK} strokeWidth="8" />
      <rect x="240" y="780" width="380" height="240" rx="8" fill="none" stroke="#f0e8d8" strokeWidth="6" />
      <text x="430" y="860" fontSize="54" fontWeight="bold" fill="#f0e8d8" textAnchor="middle" fontFamily="sans-serif">DILARANG</text>
      <text x="430" y="930" fontSize="54" fontWeight="bold" fill="#f0e8d8" textAnchor="middle" fontFamily="sans-serif">MANDI</text>
      <text x="430" y="990" fontSize="30" fill="#f0e8d8" textAnchor="middle" fontFamily="sans-serif">OMBAK BERBAHAYA</text>
    </g> : <g>
      {[0, 1].map((i) => <path key={i} d={`M${420 + i * 240} 1700 L${470 + i * 140} 1000`} stroke="#6a5030" strokeWidth="26" />)}
      <path d="M440 1450 L640 1200 M640 1450 L440 1200" stroke="#5a4028" strokeWidth="14" />
      <rect x="400" y="880" width="280" height="140" fill="#7a5a36" stroke={INK} strokeWidth="8" />
      <path d="M380 880 L540 780 L700 880 Z" fill="#5a3e24" stroke={INK} strokeWidth="8" />
      <rect x="430" y="900" width="220" height="70" fill="#0a0e18" />
      <line x1="690" y1="880" x2="690" y2="620" stroke="#3a2a1a" strokeWidth="8" />
      <path d={`M690 630 Q760 ${620 + Math.sin(f / 3) * 20} 830 ${640 + Math.sin(f / 3 + 1) * 24} L830 ${700 + Math.sin(f / 3 + 2) * 20} Q760 ${690 + Math.sin(f / 3) * 18} 690 690 Z`} fill="#c83a2a" />
    </g>}
    <Kabut y={1300} f={f} o={0.2} />
  </>);

  if (m === 'gumuk' || m === 'pov_gumuk' || m === 'gumuk_atas') {
    const pan = m === 'pov_gumuk' ? -ease(T) * 240 : 0;
    return svg(<g transform={`translate(${pan} 0)`}>
      <Langit f={f} h={1920} />
      <rect x="-300" y="0" width="1680" height="1920" fill="none" />
      <path d={`M-300 ${m === 'gumuk' ? 1000 : 1300} Q300 ${m === 'gumuk' ? 620 : 1000} 700 ${m === 'gumuk' ? 760 : 1150} Q1100 ${m === 'gumuk' ? 820 : 1180} 1500 1100 V1920 H-300 Z`} fill="#2a2e3c" stroke="#7a8aa8" strokeWidth="8" />
      {Array.from({length: 7}, (_, i) => <path key={'r' + i} d={`M${-200 + i * 250} ${1500 + i * 30} q120 -40 240 0`} stroke="#2a2c36" strokeWidth="6" fill="none" />)}
      {(m === 'gumuk' ? [100, 300, 820, 980, 1200] : [-120, 120, 900, 1100, 1300]).map((x, i) => <Cemara key={i} x={x} y={m === 'gumuk' ? 900 + (i % 2) * 60 : 1220} h={m === 'gumuk' ? 900 : 700} f={f} />)}
      {Array.from({length: 40}, (_, i) => { const p = md(f / 25 + i / 40, 1); return <circle key={'p' + i} cx={-200 + p * 1600} cy={1250 + (i * 37) % 600 - Math.sin(p * 5) * 30} r="3" fill="#8a8a90" opacity={0.45 * (1 - p)} />; })}
      <Kabut y={1400} f={f} o={0.25} />
    </g>);
  }

  if (m === 'tarik') {
    const p = md(f, 50) / 50; const tug = p < 0.2 ? Math.sin(p / 0.2 * Math.PI) * 60 : 0;
    return svg(<>
      <rect width="1080" height="1920" fill="#0a0e18" />
      <rect width="1080" height="1920" fill="#4a6a9a" opacity="0.08" />
      <g transform={`translate(${-tug} 0)`}>
        <path d="M1120 760 L380 820 Q300 830 300 900 L300 1080 Q300 1140 380 1150 L1120 1200 Z" fill="#3a6a5a" stroke={INK} strokeWidth="10" />
        {[0, 1, 2].map((i) => <path key={i} d={`M${600 + i * 140} 790 Q${620 + i * 140 + tug * 0.3} 980 ${600 + i * 140} 1170`} stroke="#2a4e42" strokeWidth="8" fill="none" />)}
        <path d="M300 880 Q200 890 190 990 Q200 1080 300 1090" fill="#b07a52" stroke={INK} strokeWidth="8" />
      </g>
      <g transform={`translate(${-tug * 1.3} ${tug * 0.2})`}>
        <path d="M-60 1400 Q200 1300 420 1180 L500 1250 Q300 1400 -60 1520 Z" fill="#2a2e3a" stroke={INK} strokeWidth="8" />
        <path d="M430 1180 Q520 1080 640 1020 Q720 1000 740 1050 L700 1150 Q600 1180 520 1250 Z" fill="#a8744c" stroke={INK} strokeWidth="8" />
        {[0, 1, 2, 3].map((i) => <path key={i} d={`M${600 + i * 32} 1040 Q${640 + i * 30} ${960 - i * 6} ${680 + i * 24} 1000`} stroke="#a8744c" strokeWidth="30" strokeLinecap="round" fill="none" />)}
      </g>
      <rect width="1080" height="1920" fill="#000" opacity="0.15" />
    </>);
  }

  if (m === 'warung') return svg(<>
    <Langit f={f} h={1100} />
    <rect x="0" y="1060" width="1080" height="860" fill={PASIR} />
    <path d="M80 700 L540 520 L1000 700 Z" fill="#3a3020" stroke={INK} strokeWidth="10" />
    {Array.from({length: 10}, (_, i) => <path key={i} d={`M${120 + i * 90} 690 l${(i - 5) * 6} 20`} stroke="#2a2216" strokeWidth="8" />)}
    <rect x="140" y="700" width="800" height="760" fill="#120e0a" />
    <rect x="160" y="1080" width="760" height="60" fill="#3a2a1a" stroke={INK} strokeWidth="6" />
    {[180, 900].map((x) => <rect key={x} x={x - 14} y="700" width="28" height="780" fill="#7a6a3a" stroke={INK} strokeWidth="6" />)}
    {Array.from({length: 5}, (_, i) => <rect key={'k' + i} x={200 + i * 150} y="760" width="110" height="80" fill="#1a140e" stroke="#2a2016" strokeWidth="4" />)}
    <path d={`M200 700 Q${400 + Math.sin(f / 9) * 20} 760 600 700`} stroke="#5a7a4a" strokeWidth="6" fill="none" opacity="0.6" />
    <rect x="300" y="720" width="70" height="40" fill="#8a3a2a" transform={`rotate(${Math.sin(f / 7) * 8} 335 720)`} />
    <Kabut y={1300} f={f} o={0.3} />
  </>);

  if (m === 'sandal') {
    const p = md(f, 100) / 100; const wy = 700 + Math.sin(p * Math.PI * 2) * 220;
    return svg(<>
      <rect width="1080" height="1920" fill={PASIR} />
      {Array.from({length: 50}, (_, i) => <circle key={i} cx={(i * 173) % 1080} cy={(i * 311) % 1920} r={2 + (i % 3)} fill={PASIR_L} />)}
      <path d={`M-40 -40 H1120 V${wy} Q540 ${wy + 70} -40 ${wy} Z`} fill={LAUT_L} opacity="0.7" />
      <path d={`M-40 ${wy} Q540 ${wy + 70} 1120 ${wy}`} stroke={BUIH} strokeWidth="24" fill="none" />
      <rect x="0" y={wy} width="1080" height="200" fill="#3a5a6a" opacity="0.2" />
      <g transform={`translate(540 1250) rotate(${-14 + Math.sin(f / 14) * 2})`}>
        <path d="M-90 -230 Q0 -270 90 -230 Q120 0 80 220 Q0 270 -80 220 Q-120 0 -90 -230 Z" fill="#2a8a6a" stroke={INK} strokeWidth="8" />
        <path d="M-60 -120 L0 -170 L60 -120 M0 -170 V-140" stroke="#e8e8e0" strokeWidth="16" fill="none" strokeLinecap="round" />
      </g>
      <ellipse cx="540" cy="1490" rx="160" ry="20" fill="#000" opacity="0.4" />
    </>);
  }

  return svg(<rect width="1080" height="1920" fill="#000" />);
};
export default Parangtritis;
