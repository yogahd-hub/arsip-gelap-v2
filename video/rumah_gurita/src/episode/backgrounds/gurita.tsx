import React from 'react';
import type {AssetProps} from '../../engine/types';

// Rumah tua besar berpatung gurita hitam raksasa di atap, perumahan Bandung malam. Warna: kuning lampu teras tua + biru gelap malam kota.
// SEMUA pose bergerak: awan melintasi bulan, kelelawar, pohon bergoyang, lampu berkedip, ngengat di lampu, motor melaju, pagar melintas, embun di helm.
const INK = '#04060a';
const MLM = '#0a1428', MLM_L = '#1c2c4a', KNG = '#ffcf6a', KNG_D = '#b07a2a', DIND = '#3a3e4a', DIND_L = '#5a5e6a', PAGAR = '#1a1c22', ASPAL = '#1c1e24', DAUN = '#101c18', GUR = '#16161e', GUR_L = '#6a7088';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };
const md = (a: number, b: number) => ((a % b) + b) % b;

const Blur = ({id, s}: {id: string; s: number}) => <defs><filter id={id} x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation={s} /></filter></defs>;
const Langit: React.FC<{f: number; h?: number; moonX?: number; moonY?: number}> = ({f, h = 1920, moonX = 820, moonY = 300}) => <g>
  <defs><linearGradient id="rg-l" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#040814" /><stop offset="1" stopColor={MLM_L} /></linearGradient></defs>
  <rect width="1080" height={h} fill="url(#rg-l)" />
  <circle cx={moonX} cy={moonY} r="70" fill="#e8ecf0" opacity="0.85" /><circle cx={moonX} cy={moonY} r="220" fill="#c8d4e8" opacity="0.07" />
  <g filter="url(#rg-aw)"><Blur id="rg-aw" s={20} />{[0, 1, 2].map((i) => <ellipse key={i} cx={md(f * (1.2 + i * 0.4) + i * 500, 1700) - 300} cy={moonY - 60 + i * 90} rx={260 - i * 40} ry="40" fill="#1a2440" opacity="0.85" />)}</g>
  {[0, 1].map((i) => { const x = md(f * 4 + i * 700, 1500) - 200, y = 250 + i * 180 + Math.sin(f / 6 + i) * 30; const wv = Math.sin(f / 2 + i) * 14; return <path key={'k' + i} d={`M${x - 30} ${y + wv} Q${x - 15} ${y - 6} ${x} ${y + 4} Q${x + 15} ${y - 6} ${x + 30} ${y + wv}`} stroke="#000" strokeWidth="6" fill="none" />; })}
</g>;
const Pohon: React.FC<{x: number; y: number; s: number; f: number}> = ({x, y, s, f}) => <g transform={`translate(${x} ${y}) scale(${s}) rotate(${Math.sin(f / 22 + x) * 2})`}>
  <path d="M-30 0 Q-20 -300 -10 -420 L10 -420 Q20 -300 30 0 Z" fill="#14100c" />
  {[0, 1, 2, 3, 4, 5].map((i) => <circle key={i} cx={Math.cos(i * 1.1) * 150} cy={-480 + Math.sin(i * 1.7) * 90} r={130 - (i % 3) * 18} fill={i % 2 ? DAUN : '#0c1612'} />)}
</g>;
// rumah tua dengan patung gurita
const Rumah: React.FC<{f: number; x?: number; y?: number; s?: number; lamp?: number}> = ({f, x = 540, y = 1500, s = 1, lamp = 1}) => <g transform={`translate(${x} ${y}) scale(${s})`}>
  <rect x="-420" y="-700" width="840" height="700" fill={DIND} stroke={INK} strokeWidth="10" />
  <path d="M-470 -700 L0 -900 L470 -700 Z" fill="#2a2c36" stroke={INK} strokeWidth="10" />
  {[-260, 0, 260].map((wx) => <g key={wx}><rect x={wx - 70} y="-600" width="140" height="180" fill="#0a0c12" stroke={INK} strokeWidth="6" /><rect x={wx - 70} y="-600" width="140" height="180" fill="#1a1e2a" opacity="0.6" /></g>)}
  <rect x="-300" y="-380" width="600" height="40" fill={DIND_L} stroke={INK} strokeWidth="6" />
  {Array.from({length: 13}, (_, i) => <rect key={i} x={-290 + i * 48} y="-440" width="10" height="60" fill={PAGAR} />)}
  <rect x="-90" y="-300" width="180" height="300" fill="#1a120c" stroke={INK} strokeWidth="6" />
  <circle cx="160" cy="-280" r="16" fill={KNG} opacity={lamp} /><circle cx="160" cy="-280" r="90" fill={KNG} opacity={0.2 * lamp} />
  {/* patung gurita di atap: kepala bulat + tentakel menjuntai melingkupi atap */}
  <g transform="translate(0 -900)">
    {[-1, 1].map((sd) => [0, 1, 2].map((k) => { const d = `M${sd * 60} 40 Q${sd * (200 + k * 70)} ${60 + k * 40} ${sd * (330 + k * 40)} ${220 + k * 120} Q${sd * (380 + k * 40)} ${330 + k * 140} ${sd * (300 + k * 50)} ${380 + k * 160}`; return <g key={sd + '' + k}><path d={d} stroke={GUR_L} strokeWidth={68 - k * 10} strokeLinecap="round" fill="none" /><path d={d} stroke={GUR} strokeWidth={56 - k * 10} strokeLinecap="round" fill="none" /></g>; }))}
    <ellipse cx="0" cy="-90" rx="150" ry="190" fill={GUR} stroke={GUR_L} strokeWidth="12" /><ellipse cx="-50" cy="-170" rx="50" ry="70" fill="#3a3e52" opacity="0.6" />
    <ellipse cx="-45" cy="-20" rx="26" ry="18" fill="#1c1c26" /><ellipse cx="45" cy="-20" rx="26" ry="18" fill="#1c1c26" />
    <path d="M-120 -170 Q-60 -260 40 -250" stroke="#3a3e52" strokeWidth="10" fill="none" opacity="0.6" />
  </g>
</g>;
const Pagar: React.FC<{f: number; off?: number; y0?: number; h?: number; gap?: number; w?: number}> = ({off = 0, y0 = 700, h = 1000, gap = 90, w = 16}) => <g>
  <rect x="0" y={y0} width="1080" height="18" fill={PAGAR} /><rect x="0" y={y0 + h - 60} width="1080" height="18" fill={PAGAR} />
  {Array.from({length: Math.ceil(1080 / gap) + 2}, (_, i) => { const x = md(i * gap - off, 1080 + gap) - gap / 2; return <g key={i}><rect x={x} y={y0 - 40} width={w} height={h} fill={PAGAR} stroke="#2a2c36" strokeWidth="2" /><path d={`M${x - 8} ${y0 - 40} L${x + w / 2} ${y0 - 80} L${x + w + 8} ${y0 - 40} Z`} fill={PAGAR} /></g>; })}
</g>;

const Gurita: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const m = pose ?? 'jalan_wide';
  const T = f / Math.max(1, D);
  const svg = (c: React.ReactNode) => <svg width={1080} height={1920} viewBox="0 0 1080 1920">{c}</svg>;
  const bump = Math.sin(f / 4) * 3;
  const lampFlick = (Math.floor(f / 6) % 17 === 0) ? 0.3 : 1;

  if (m === 'jalan_wide' || m === 'jalan_hangat' || m === 'ujung_jalan') {
    const hangat = m !== 'jalan_wide';
    return svg(<>
      <Langit f={f} h={1100} />
      <path d="M0 1920 L460 900 H620 L1080 1920 Z" fill={ASPAL} />
      <path d="M540 900 V1920" stroke="#e8e4d0" strokeWidth="8" strokeDasharray="60 60" strokeDashoffset={m === 'jalan_wide' ? -f * 4 : 0} opacity="0.35" />
      {[0.15, 0.3, 0.5, 0.75, 1].map((k, i) => <g key={i}><Pohon x={440 - 520 * k} y={900 + 900 * k} s={0.25 + k * 0.9} f={f} /><Pohon x={640 + 520 * k} y={900 + 900 * k} s={0.25 + k * 0.9} f={f + 30} /></g>)}
      {[0.3, 0.6, 1].map((k, i) => <g key={'l' + i}><rect x={640 + 380 * k} y={900 + 900 * k - 700 * k} width={8 * k + 2} height={700 * k} fill="#2a2a30" /><circle cx={640 + 380 * k} cy={900 + 900 * k - 700 * k} r={10 * k + 3} fill={KNG} /><ellipse cx={640 + 380 * k} cy={900 + 900 * k} rx={160 * k} ry={40 * k} fill={KNG} opacity={hangat ? 0.25 : 0.12} /></g>)}
      {m === 'jalan_wide' && (() => { const p = md(f / 150, 1); const y = 920 + p * p * 1100, s = 0.15 + p * 1.2; return <g transform={`translate(${560 + p * 60} ${y}) scale(${s})`}>
        <path d="M0 0 L-300 400 H300 Z" fill={KNG} opacity="0.18" /><circle cx="0" cy="-10" r="22" fill="#fff4c8" /><circle cx="0" cy="-10" r="80" fill={KNG} opacity="0.3" />
        <rect x="-20" y="-90" width="40" height="70" rx="12" fill="#14161c" /><circle cx="0" cy="-110" r="24" fill="#2a2e3a" />
      </g>; })()}
      {m === 'ujung_jalan' && <>
        <rect x="380" y="860" width="320" height="60" fill={KNG} opacity="0.35" />
        {[0, 1, 2].map((i) => <rect key={i} x={md(f * (12 + i * 4) + i * 300, 700) + 190} y={868 + i * 14} width="50" height="14" rx="6" fill={i % 2 ? '#ff6a4a' : '#fff4c8'} />)}
        <ellipse cx="540" cy="880" rx="360" ry="120" fill={KNG} opacity="0.12" />
      </>}
      {hangat && <rect width="1080" height="1920" fill={KNG} opacity="0.05" />}
    </>);
  }

  if (m === 'pov_motor' || m === 'pov_gerbang') {
    const off = f * (m === 'pov_motor' ? 9 : 3);
    return svg(<g transform={`translate(0 ${bump})`}>
      <Langit f={f} h={900} />
      {m === 'pov_motor' ? <>
        <path d="M0 1920 L480 860 H600 L1080 1920 Z" fill={ASPAL} />
        {[0, 1].map((sd) => <g key={sd}>{Array.from({length: 7}, (_, i) => { const k = md(i / 7 + f * 0.008, 1); const x = sd ? 620 + 460 * k : 460 - 460 * k - 40 * k; return <g key={i} opacity={0.4 + 0.6 * k}><rect x={x} y={860 - 500 * k} width={40 * k + 6} height={500 * k + 60} fill={DIND} /><rect x={x} y={860 - 520 * k} width={40 * k + 6} height={20 * k} fill={PAGAR} /><Pohon x={x + 20 * k} y={860 - 480 * k} s={0.2 + 0.5 * k} f={f} /></g>; })}</g>)}
        <path d="M0 1920 L480 860 H600 L1080 1920 Z" fill="none" />
        <path d="M380 1920 L480 900 H600 L700 1920 Z" fill={KNG} opacity="0.1" />
      </> : <>
        <rect x="0" y="0" width="1080" height="1920" fill="#0a0e18" />
        <Rumah f={f} x={540 - (off % 1200) + 600} y={1250} s={0.8} lamp={0} />
        <Pagar f={f} off={off} y0={600} h={1200} gap={100} w={20} />
        <rect x="0" y="1700" width="1080" height="220" fill={ASPAL} />
        <rect width="1080" height="1920" fill="#000" opacity="0.1" /><ellipse cx="760" cy="700" rx="500" ry="600" fill="#c8d4e8" opacity="0.07" />
      </>}
      {/* setang & spidometer motor */}
      <path d="M100 1920 Q200 1660 540 1620 Q880 1660 980 1920 Z" fill="#14161c" stroke="#2a2e3a" strokeWidth="6" />
      <path d="M60 1660 Q300 1600 540 1610 Q780 1600 1020 1660" stroke="#20232a" strokeWidth="40" strokeLinecap="round" fill="none" />
      <ellipse cx="540" cy="1720" rx="90" ry="60" fill="#0a0a0e" stroke="#3a3e48" strokeWidth="6" />
      <ellipse cx="540" cy="1720" rx="70" ry="44" fill="#4ad8ff" opacity="0.15" />
    </g>);
  }

  if (m === 'papan_jalan') return svg(<>
    <Langit f={f} />
    <Pohon x={260} y={1900} s={2} f={f} />
    <rect x="620" y="800" width="30" height="1200" fill="#4a4e58" stroke={INK} strokeWidth="6" />
    <g transform={`rotate(${Math.sin(f / 16) * 1.5} 635 760)`}>
      <rect x="330" y="620" width="620" height="200" rx="14" fill="#2a5aa0" stroke={INK} strokeWidth="10" />
      <rect x="350" y="640" width="580" height="160" rx="8" fill="none" stroke="#e8ecf0" strokeWidth="6" />
      <text x="640" y="745" fontSize="76" fontWeight="bold" fill="#e8ecf0" textAnchor="middle" fontFamily="sans-serif">JL. KENANGA</text>
      {Array.from({length: 18}, (_, i) => <circle key={i} cx={350 + (i * 47) % 580} cy={640 + (i * 31) % 160} r={4 + (i % 3) * 2} fill="#e8f0ff" opacity="0.6" />)}
      {Array.from({length: 5}, (_, i) => <circle key={'d' + i} cx={380 + i * 130} cy={830 + md(f * 4 + i * 50, 300)} r="7" fill="#c8d8f0" opacity="0.7" />)}
    </g>
    <circle cx="900" cy="400" r="200" fill={KNG} opacity="0.06" />
  </>);

  if (m === 'rumah_bawah' || m === 'balkon_wide' || m === 'fasad' || m === 'fasad_kedip') {
    const kedip = m === 'fasad_kedip' ? (T > 0.35 && T < 0.42 ? 0.05 : 1) : (m === 'fasad' ? lampFlick : 1);
    const s = m === 'rumah_bawah' ? 1.15 : m === 'balkon_wide' ? 1.7 : 1;
    const y = m === 'rumah_bawah' ? 1800 : m === 'balkon_wide' ? 2200 : 1550;
    return svg(<>
      <Langit f={f} />
      <Pohon x={80} y={1700} s={1.8} f={f} /><Pohon x={1010} y={1750} s={1.6} f={f + 40} />
      <Rumah f={f} y={y} s={s} lamp={kedip} />
      {(m === 'fasad' || m === 'fasad_kedip') && <><Pagar f={f} y0={1250} h={420} gap={70} w={14} /><rect x="0" y="1620" width="1080" height="300" fill={ASPAL} /></>}
      <rect width="1080" height="1920" fill="#000" opacity="0.15" />
      {Array.from({length: 4}, (_, i) => { const a = f / 6 + i * 1.6; return <circle key={i} cx={700 + Math.cos(a) * 40} cy={(m === 'fasad' || m === 'fasad_kedip' ? 1270 : y - 280 * s) + Math.sin(a * 1.3) * 30} r="4" fill="#e8e0c0" opacity={0.8 * kedip} />; })}
    </>);
  }

  if (m === 'tentakel') return svg(<>
    <Langit f={f} moonX={860} moonY={260} />
    <path d="M-100 1920 Q200 1400 420 1100 Q620 820 900 760 Q1100 740 1180 820 L1180 1100 Q1000 1000 860 1060 Q640 1160 520 1500 Q440 1760 460 1920 Z" fill={GUR} stroke={GUR_L} strokeWidth="8" />
    {Array.from({length: 14}, (_, i) => { const t = i / 14; const x = 340 + t * 700 - t * t * 200, y = 1700 - t * 900 + t * t * 120; return <g key={i}><ellipse cx={x} cy={y} rx={40 - t * 18} ry={30 - t * 14} fill="#1c1c26" stroke="#3a3a48" strokeWidth="4" /><ellipse cx={x} cy={y} rx={16 - t * 6} ry={12 - t * 5} fill="#08080c" /></g>; })}
    {Array.from({length: 30}, (_, i) => <circle key={'t' + i} cx={300 + (i * 97) % 700} cy={900 + (i * 131) % 900} r={3 + (i % 3)} fill="#2a2a36" />)}
    {/* sorot bulan menyapu tekstur */}
    <path d={`M${600 + Math.sin(f / 30) * 200} 0 L${300 + Math.sin(f / 30) * 200} 1920 H${700 + Math.sin(f / 30) * 200} L${800 + Math.sin(f / 30) * 200} 0 Z`} fill="#c8d4e8" opacity="0.07" />
    <g filter="url(#rg-sh)"><Blur id="rg-sh" s={40} /><ellipse cx={md(f * 3, 1800) - 360} cy="1100" rx="400" ry="300" fill="#000" opacity="0.4" /></g>
  </>);

  if (m === 'jendela_gorden') return svg(<>
    <rect width="1080" height="1920" fill={DIND} />
    {Array.from({length: 20}, (_, i) => <rect key={i} x="0" y={i * 100} width="1080" height="4" fill="#2e323c" />)}
    <rect x="200" y="400" width="680" height="980" fill="#0c0e14" stroke={INK} strokeWidth="14" />
    {[0, 1].map((sd) => <path key={sd} d={`M${sd ? 880 : 200} 410 ${Array.from({length: 9}, (_, i) => `Q${(sd ? 880 - 170 : 200 + 170) + Math.sin(f / 30 + i) * (i === 5 && T > 0.5 ? 20 : 4)} ${460 + i * 110} ${sd ? 880 - 340 : 200 + 340} ${410 + (i + 1) * 107}`).join(' ')} L${sd ? 880 : 200} 1370 Z`} fill={sd ? '#1a1420' : '#20182a'} stroke="#2e2638" strokeWidth="4" />)}
    {Array.from({length: 6}, (_, i) => <path key={'l' + i} d={`M${260 + i * 100} 420 V1360`} stroke="#120e18" strokeWidth="6" opacity="0.6" />)}
    <rect x="180" y="380" width="720" height="40" fill={DIND_L} stroke={INK} strokeWidth="6" />
    <rect x="180" y="1370" width="720" height="40" fill={DIND_L} stroke={INK} strokeWidth="6" />
    <ellipse cx="540" cy="1700" rx="500" ry="200" fill={KNG} opacity={0.1 * lampFlick} />
  </>);

  if (m === 'halaman' || m === 'semak_mata') {
    const blink = md(f, 80) < 4;
    return svg(<>
      <Langit f={f} h={900} />
      <rect x="0" y="880" width="1080" height="1040" fill="#0c1410" />
      {[150, 520, 900].map((x, i) => <Pohon key={i} x={x} y={1300} s={1.4} f={f + i * 20} />)}
      {Array.from({length: 4}, (_, i) => <ellipse key={i} cx={200 + i * 230} cy={1450 + (i % 2) * 60} rx="180" ry="30" fill="#000" opacity="0.5" transform={`skewX(${Math.sin(f / 22 + i) * 12})`} />)}
      {m === 'semak_mata' ? <>
        {Array.from({length: 14}, (_, i) => <g key={'s' + i} transform={`rotate(${Math.sin(f / 10 + i) * 4} ${i * 80} 1700)`}>{[0, 1, 2].map((j) => <ellipse key={j} cx={i * 80 + (j - 1) * 30} cy={1500 - j * 60} rx="90" ry="60" fill={(i + j) % 2 ? DAUN : '#18261e'} />)}</g>)}
        <g opacity={ease(T * 3) * (blink ? 0 : 1)}>
          <ellipse cx="500" cy="1400" rx="50" ry="22" fill="#ff2a1a" opacity="0.35" /><ellipse cx="620" cy="1400" rx="50" ry="22" fill="#ff2a1a" opacity="0.35" />
          <ellipse cx={500 + Math.sin(f / 20) * 6} cy="1400" rx="18" ry="9" fill="#ff5a3a" /><ellipse cx={620 + Math.sin(f / 20) * 6} cy="1400" rx="18" ry="9" fill="#ff5a3a" />
        </g>
        <rect x="0" y="1650" width="1080" height="270" fill={ASPAL} />
      </> : <><ellipse cx="540" cy="1100" rx="520" ry="500" fill="#c8d4e8" opacity="0.08" /><Pagar f={f} off={f * 0.6} y0={300} h={1700} gap={160} w={34} /></>}
    </>);
  }

  if (m === 'gembok') return svg(<>
    <rect width="1080" height="1920" fill="#0a0e18" />
    {Array.from({length: 6}, (_, i) => <rect key={i} x={60 + i * 190} y="0" width="40" height="1920" fill={PAGAR} stroke="#2a2c36" strokeWidth="3" />)}
    <path d="M0 700 H1080" stroke={PAGAR} strokeWidth="40" />
    <path d="M300 760 Q540 860 780 760" stroke="#5a4a3a" strokeWidth="18" fill="none" strokeDasharray="30 8" />
    <g transform={`rotate(${Math.sin(f / 14) * 6} 540 820)`}>
      <path d="M470 1000 V900 a70 70 0 0 1 140 0 V1000" stroke="#6a5a48" strokeWidth="30" fill="none" />
      <rect x="420" y="990" width="240" height="260" rx="24" fill="#7a5a36" stroke={INK} strokeWidth="10" />
      {Array.from({length: 8}, (_, i) => <ellipse key={i} cx={440 + (i * 37) % 200} cy={1010 + (i * 53) % 220} rx="24" ry="14" fill="#a85a24" opacity="0.8" />)}
      <circle cx="540" cy="1100" r="20" fill="#1a120a" /><rect x="532" y="1110" width="16" height="50" fill="#1a120a" />
    </g>
    {Array.from({length: 3}, (_, i) => <path key={'r' + i} d={`M${-100 + Math.sin(f / 20 + i) * 60} ${300 + i * 500} Q400 ${200 + i * 500} 1200 ${400 + i * 500 + Math.sin(f / 18 + i) * 40}`} stroke="#000" strokeWidth="26" opacity="0.5" fill="none" />)}
    <ellipse cx="900" cy="400" rx="400" ry="500" fill={KNG} opacity="0.06" />
  </>);

  if (m === 'helm') {
    const fog = 0.2 + ease(T) * 0.6 + 0.08 * Math.sin(f / 10);
    return svg(<g transform={`translate(0 ${bump})`}>
      <Langit f={f} h={1000} />
      <rect x="0" y="900" width="1080" height="1020" fill={ASPAL} />
      <Pagar f={f} off={f * 3} y0={700} h={500} gap={80} w={14} />
      <ellipse cx="540" cy="960" rx="700" ry="760" fill="#d8e0ec" opacity={fog * 0.45} />
      {Array.from({length: 60}, (_, i) => <circle key={i} cx={(i * 173) % 1080} cy={300 + (i * 211) % 1300} r={3 + (i % 4) * 2} fill="#eef2f8" opacity={fog * 0.7} />)}
      <path d="M0 0 H1080 V1920 H0 Z M120 980 Q120 360 540 300 Q960 360 960 980 Q960 1500 540 1560 Q120 1500 120 980 Z" fillRule="evenodd" fill="#0c0e12" />
      <path d="M120 980 Q120 360 540 300 Q960 360 960 980 Q960 1500 540 1560 Q120 1500 120 980 Z" fill="none" stroke="#2a2e3a" strokeWidth="20" />
      <path d="M220 600 Q400 420 640 400" stroke="#fff" strokeWidth="14" opacity="0.08" fill="none" />
    </g>);
  }

  if (m === 'balkon' || m === 'balkon_dekat') return svg(<>
    <Langit f={f} h={1920} />
    {m === 'balkon' ? <>
      <rect x="0" y="300" width="1080" height="1620" fill={DIND} />
      <rect x="220" y="420" width="640" height="1000" fill="#060810" stroke={INK} strokeWidth="10" />
      {[-1, 1].map((sd) => <path key={sd} d={`M${540 + sd * 600} 300 Q${540 + sd * 400} ${500 + Math.sin(f / 40) * 6} ${540 + sd * 360} 900`} stroke={GUR} strokeWidth="70" strokeLinecap="round" fill="none" />)}
      <path d="M-40 260 Q540 200 1120 260" stroke={GUR} strokeWidth="90" fill="none" />
      <rect x="0" y="1420" width="1080" height="500" fill={DIND_L} />
    </> : <>
      <rect width="1080" height="1920" fill="#06080e" />
      <path d="M1120 200 Q800 500 860 1100" stroke={GUR} strokeWidth="140" strokeLinecap="round" fill="none" />
      <ellipse cx="540" cy="900" rx="500" ry="700" fill={KNG} opacity="0.06" />
      <rect x="0" y="1240" width="1080" height="50" fill="#3a3e4a" stroke="#9aa0b0" strokeWidth="6" />
      {Array.from({length: 9}, (_, i) => <rect key={i} x={20 + i * 130} y="1290" width="24" height="700" fill="#2a2e38" stroke="#6a7080" strokeWidth="3" />)}
    </>}
  </>);

  if (m === 'spion' || m === 'gelap_lampu') {
    if (m === 'gelap_lampu') return svg(<>
      <rect width="1080" height="1920" fill="#0a0c12" />
      <ellipse cx="540" cy="300" rx="600" ry="700" fill={KNG} opacity="0.14" />
      {Array.from({length: 6}, (_, i) => { const a = f / 5 + i; return <circle key={i} cx={540 + Math.cos(a) * 200} cy={220 + Math.sin(a * 1.4) * 80} r="5" fill="#e8e0c0" opacity="0.7" />; })}
    </>);
    const recede = ease(T);
    return svg(<>
      <rect width="1080" height="1920" fill="#0a0c12" />
      <g transform={`translate(${Math.sin(f * 1.3) * 4} ${Math.cos(f * 1.7) * 3})`}>
        <path d="M600 1920 L560 1400" stroke="#1a1a1e" strokeWidth="40" />
        <ellipse cx="540" cy="900" rx="380" ry="480" fill="#1a1c22" stroke="#4a4e58" strokeWidth="18" />
        <clipPath id="rg-sp"><ellipse cx="540" cy="900" rx="350" ry="450" /></clipPath>
        <g clipPath="url(#rg-sp)">
          <rect x="0" y="0" width="1080" height="1920" fill="#0c1220" />
          <path d="M300 1400 L520 900 H560 L780 1400 Z" fill={ASPAL} />
          <g transform={`translate(540 ${880 - recede * 30}) scale(${0.7 - recede * 0.45})`}><Rumah f={f} x={0} y={0} s={0.5} lamp={1} /></g>
          <circle cx={540 + 40 * (0.7 - recede * 0.45)} cy={880 - 140 * (0.7 - recede * 0.45)} r={60 * (1 - recede * 0.6)} fill={KNG} opacity="0.25" />
        </g>
        <path d="M260 600 Q380 520 520 520" stroke="#fff" strokeWidth="12" opacity="0.1" fill="none" />
      </g>
    </>);
  }

  if (m === 'tiang_lampu') return svg(<>
    <Langit f={f} h={1920} />
    <Rumah f={f} x={240} y={1450} s={0.55} lamp={1} />
    <rect x="0" y="1450" width="1080" height="470" fill={ASPAL} />
    <rect x="380" y="300" width="26" height="1170" fill="#3a3e48" stroke={INK} strokeWidth="5" />
    <path d="M393 300 Q500 260 600 300" stroke="#3a3e48" strokeWidth="18" fill="none" />
    <path d="M560 300 H640 L620 330 H580 Z" fill="#2a2e38" />
    <ellipse cx="600" cy="340" rx="36" ry="14" fill="#fff0b8" opacity={lampFlick} />
    <path d="M570 340 L360 1460 H860 L630 340 Z" fill={KNG} opacity={0.16 * lampFlick} />
    <ellipse cx="610" cy="1460" rx="260" ry="50" fill={KNG} opacity={0.2 * lampFlick} />
    {Array.from({length: 7}, (_, i) => { const a = f / 4 + i * 0.9; return <circle key={i} cx={600 + Math.cos(a) * (40 + i * 8)} cy={360 + Math.sin(a * 1.3) * 30 + i * 6} r="4" fill="#f0e8c8" />; })}
  </>);

  if (m === 'pohon') return svg(<>
    <Langit f={f} />
    <Rumah f={f} y={1600} s={0.9} lamp={1} />
    <Pagar f={f} y0={1300} h={420} gap={70} w={14} />
    <g transform={`rotate(${Math.sin(f / 16) * 3} 540 1900)`}><Pohon x={540} y={1900} s={2.6} f={f} /></g>
    {Array.from({length: 6}, (_, i) => { const p = md(f / 40 + i / 6, 1); return <ellipse key={i} cx={200 + i * 140 + p * 200} cy={400 + p * 1300} rx="12" ry="6" fill="#3a4a2a" opacity={1 - p} transform={`rotate(${f * 5 + i * 40} ${200 + i * 140 + p * 200} ${400 + p * 1300})`} />; })}
    <rect x="0" y="1700" width="1080" height="220" fill={ASPAL} />
  </>);

  if (m === 'atas_motor') {
    const t = ease(T * 1.2);
    return svg(<>
      <rect width="1080" height="1920" fill="#0a0e16" />
      {Array.from({length: 12}, (_, i) => <rect key={i} x={(i % 3) * 400 - 40} y={Math.floor(i / 3) * 520 - 60} width="300" height="400" fill="#1a1e2a" stroke="#2a2e3a" strokeWidth="6" />)}
      {Array.from({length: 20}, (_, i) => <circle key={'t' + i} cx={(i * 211) % 1080} cy={(i * 307) % 1920} r={60 + (i % 3) * 20} fill={DAUN} />)}
      <path d="M300 -40 V1960 M-40 1000 H1120" stroke={ASPAL} strokeWidth="120" />
      <path d="M300 -40 V1960 M-40 1000 H1120" stroke="#e8e4d0" strokeWidth="4" strokeDasharray="30 30" opacity="0.4" />
      {(() => { const x = t < 0.5 ? 300 : 300 + (t - 0.5) * 2 * 900; const y = t < 0.5 ? 1800 - t * 2 * 800 : 1000; return <g><circle cx={x} cy={y} r="12" fill="#fff4c8" /><circle cx={x} cy={y} r="70" fill={KNG} opacity="0.25" /><path d={`M${x} ${y} ${t < 0.5 ? 'l-60 -300 h120 Z' : 'l300 -60 v120 Z'}`} fill={KNG} opacity="0.15" /></g>; })()}
      <circle cx="300" cy="1000" r="160" fill={KNG} opacity="0.06" />
    </>);
  }

  if (m === 'speedo') {
    const ang = -120 + ease(T) * 150 + Math.sin(f / 3) * 2;
    return svg(<g transform={`translate(0 ${bump})`}>
      <rect width="1080" height="1920" fill="#0a0c10" />
      <circle cx="540" cy="900" r="380" fill="#101418" stroke="#3a3e48" strokeWidth="20" />
      <circle cx="540" cy="900" r="340" fill="#4ad8ff" opacity="0.06" />
      {Array.from({length: 13}, (_, i) => { const a = (-120 + i * 20) * Math.PI / 180; return <g key={i}><path d={`M${540 + Math.sin(a) * 300} ${900 - Math.cos(a) * 300} L${540 + Math.sin(a) * 340} ${900 - Math.cos(a) * 340}`} stroke="#8ad8f0" strokeWidth="8" /><text x={540 + Math.sin(a) * 250} y={912 - Math.cos(a) * 250} fontSize="34" fill="#8ad8f0" textAnchor="middle" fontFamily="sans-serif">{i * 10}</text></g>; })}
      <g transform={`rotate(${ang} 540 900)`}><path d="M532 900 L540 600 L548 900 Z" fill="#ff5a3a" /></g>
      <circle cx="540" cy="900" r="30" fill="#2a2e38" />
      <rect x="440" y="1080" width="200" height="70" rx="8" fill="#0a1418" /><text x="540" y="1130" fontSize="46" fill="#8ad8f0" textAnchor="middle" fontFamily="monospace">{Math.round(10 + ease(T) * 65)}</text>
    </g>);
  }

  if (m === 'daun') {
    const p = ease(T * 0.9); const x = 540 + Math.sin(T * 9) * 160 * (1 - p), y = 300 + p * 1150;
    return svg(<>
      <rect width="1080" height="1920" fill="#0a0e18" />
      <Pagar f={f} y0={200} h={1100} gap={140} w={30} />
      <rect x="0" y="1300" width="1080" height="620" fill={ASPAL} />
      {Array.from({length: 40}, (_, i) => <circle key={i} cx={(i * 173) % 1080} cy={1320 + (i * 61) % 600} r={2 + (i % 3)} fill="#2a2c34" />)}
      <ellipse cx="540" cy="900" rx="600" ry="700" fill={KNG} opacity="0.07" />
      <g transform={`translate(${x} ${y}) rotate(${Math.sin(T * 9) * 50 + p * 20})`}>
        <path d="M-70 0 Q0 -40 70 0 Q0 40 -70 0 Z" fill="#8a6a3a" stroke="#3a2a14" strokeWidth="4" /><path d="M-70 0 H80" stroke="#3a2a14" strokeWidth="4" />
      </g>
      <ellipse cx={x} cy="1470" rx={60 * p} ry="10" fill="#000" opacity={0.4 * p} />
    </>);
  }

  return svg(<rect width="1080" height="1920" fill="#000" />);
};
export default Gurita;
