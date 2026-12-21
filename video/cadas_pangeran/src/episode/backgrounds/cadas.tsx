import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#060607';
const BATU = '#34363a', BATU_L = '#4a4d52', BATU_H = '#8a8c90', KABUT = '#e8d080', ASPAL = '#1e1f22', LUMUT = '#3a5a2a', HUTAN = '#0e1a10';

// Jalur Cadas Pangeran (jalan gunung berkelok membelah tebing batu hitam basah, jurang, kabut kuning).
// pose: wide | tebing_bawah | papan | dinding_pahat | tikungan_atas | sore | jurang | rumput | pov_kabut | marka | atas_lampu
// | tepi_lampu | semak | gelap_kabut | pohon_bawah | akar | batu_basah | tikungan_kabut | tetes | atas_hutan | klakson
// | mata_jurang | motor_sein | tikungan_tebal | pagar_atas

const Kabut: React.FC<{y: number; f: number; o?: number}> = ({y, f, o = 0.35}) => (
  <g opacity={o} filter="url(#cd-blur)">
    <defs><filter id="cd-blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="40" /></filter></defs>
    <ellipse cx={540 + Math.sin(f / 45) * 70} cy={y} rx="760" ry="110" fill={KABUT} opacity="0.45" />
    <ellipse cx={380 - Math.sin(f / 33) * 60} cy={y + 150} rx="640" ry="90" fill={KABUT} opacity="0.35" />
    <ellipse cx={760 + Math.sin(f / 38) * 50} cy={y - 140} rx="520" ry="80" fill={KABUT} opacity="0.3" />
  </g>
);
// tekstur dinding batu basah
const Tebing: React.FC<{d: string; f: number; seed?: number}> = ({d, f, seed = 1}) => (
  <g>
    <path d={d} fill={BATU} stroke={INK} strokeWidth="10" />
    <clipPath id={`cp-tb-${seed}`}><path d={d} /></clipPath>
    <g clipPath={`url(#cp-tb-${seed})`}>
      {Array.from({length: 26}, (_, i) => { const x = (i * 173 * seed) % 1200 - 60, y = (i * 271 * seed) % 2000 - 40; return <path key={i} d={`M${x} ${y} l${60 + (i % 4) * 30} ${-20 - (i % 3) * 15} l${50} ${70} l${-80} ${40} Z`} fill={i % 3 ? BATU_L : '#232528'} stroke={INK} strokeWidth="4" />; })}
      {Array.from({length: 12}, (_, i) => <path key={'w' + i} d={`M${(i * 97 * seed) % 1080} ${(i * 211) % 1900} q8 ${60 + (i % 3) * 30} 0 ${140}`} stroke={BATU_H} strokeWidth="5" opacity={0.4 + 0.2 * Math.sin(f / 15 + i)} fill="none" />)}
      {Array.from({length: 8}, (_, i) => <ellipse key={'l' + i} cx={(i * 313 * seed) % 1080} cy={(i * 419) % 1900} rx="70" ry="30" fill={LUMUT} opacity="0.55" />)}
    </g>
  </g>
);
// pagar besi pembatas jalan (W-beam) dari samping
const Pagar: React.FC<{y: number; x0?: number; x1?: number; s?: number}> = ({y, x0 = -20, x1 = 1100, s = 1}) => (
  <g>
    {Array.from({length: Math.ceil((x1 - x0) / (180 * s)) + 1}, (_, i) => <rect key={i} x={x0 + i * 180 * s} y={y - 20 * s} width={16 * s} height={160 * s} fill="#4a4c50" stroke={INK} strokeWidth={4 * s} />)}
    <rect x={x0} y={y - 30 * s} width={x1 - x0} height={56 * s} rx={10 * s} fill="#8a8c90" stroke={INK} strokeWidth={6 * s} />
    <rect x={x0} y={y - 10 * s} width={x1 - x0} height={10 * s} fill="#5a5c60" />
    {[0.2, 0.5, 0.8].map((k) => <ellipse key={k} cx={x0 + (x1 - x0) * k} cy={y} rx={30 * s} ry={12 * s} fill="#8a4a22" opacity="0.6" />)}
  </g>
);
const Lampu: React.FC<{x: number; y: number; s?: number; on?: number}> = ({x, y, s = 1, on = 1}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <ellipse cx="80" cy="-560" rx="200" ry="200" fill={KABUT} opacity={0.22 * on} />
    <rect x="-9" y="-560" width="18" height="560" fill="#2a2a2e" stroke={INK} strokeWidth="6" />
    <path d="M0 -555 Q40 -600 90 -565" stroke="#2a2a2e" strokeWidth="14" fill="none" strokeLinecap="round" />
    <path d="M66 -570 H116 L108 -545 H74 Z" fill={on > 0.5 ? '#ffd76a' : '#4a4030'} stroke={INK} strokeWidth="6" />
    <path d="M90 -545 L-120 0 H300 Z" fill={KABUT} opacity={0.1 * on} />
  </g>
);
const Langit = ({f}: {f: number}) => (
  <g>
    <defs><linearGradient id="cd-l" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#040406" /><stop offset="1" stopColor="#2a2414" /></linearGradient></defs>
    <rect width="1080" height="1920" fill="url(#cd-l)" />
    {[[150, 200], [480, 120], [900, 260]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r="3" fill="#e8e0c0" opacity={0.3 + 0.3 * Math.sin(f / 9 + i)} />)}
  </g>
);

const Cadas: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const m = pose ?? 'wide';
  const T = f / Math.max(1, D);
  const svg = (c: React.ReactNode) => <svg width={1080} height={1920} viewBox="0 0 1080 1920">{c}</svg>;

  // jalan berkelok di sela tebing (dipakai banyak pose)
  const jalanKelok = (fog: number, lamp = true, extra?: React.ReactNode) => svg(<>
    <Langit f={f} />
    <path d="M0 600 Q200 420 420 520 Q620 380 820 500 Q960 440 1080 520 V900 H0 Z" fill="#0a120c" stroke={INK} strokeWidth="8" />
    <Tebing d="M-40 0 H520 Q470 500 520 900 Q560 1200 420 1500 L-40 1920 Z" f={f} seed={1} />
    {/* jurang di kanan */}
    <path d="M700 900 Q900 950 1080 900 V1920 H760 Z" fill="#050506" />
    {/* jalan */}
    <path d="M200 1920 Q420 1500 520 1220 Q600 1000 760 900 L840 920 Q700 1020 660 1240 Q600 1560 760 1920 Z" fill={ASPAL} stroke={INK} strokeWidth="9" />
    <path d="M480 1920 Q520 1500 590 1230 Q640 1040 800 910" stroke="#d8d4c0" strokeWidth="9" strokeDasharray="60 60" fill="none" opacity="0.4" />
    <Pagar y={1300} x0={700} x1={1100} s={0.7} />
    {lamp && <Lampu x={640} y={1180} s={0.8} />}
    {extra}
    <Kabut y={1000} f={f} o={fog} />
    <Kabut y={1400} f={f + 70} o={fog * 0.8} />
  </>);

  if (m === 'wide') return jalanKelok(0.45);
  if (m === 'tikungan_kabut') return jalanKelok(0.85, false);
  if (m === 'tikungan_tebal') return jalanKelok(Math.min(1.2, 0.7 + T * 0.6), false, <rect width="1080" height="1920" fill={KABUT} opacity={0.08 + T * 0.12} />);
  if (m === 'tepi_lampu') return jalanKelok(0.35, true, <ellipse cx="660" cy="1250" rx="260" ry="70" fill={KABUT} opacity="0.25" />);

  if (m === 'sore') {
    const t = Math.min(1, T * 1.3);
    const c = (a: number[], b: number[]) => `rgb(${a.map((v, i) => Math.round(v + (b[i] - v) * t)).join(',')})`;
    return svg(<>
      <rect width="1080" height="1920" fill={c([200, 120, 70], [8, 8, 12])} />
      <rect y="500" width="1080" height="400" fill={c([230, 170, 100], [30, 26, 18])} opacity="0.6" />
      <path d="M0 600 Q200 420 420 520 Q620 380 820 500 Q960 440 1080 520 V900 H0 Z" fill={c([60, 80, 50], [10, 18, 12])} />
      <Tebing d="M-40 0 H520 Q470 500 520 900 Q560 1200 420 1500 L-40 1920 Z" f={f} seed={2} />
      <path d="M700 900 Q900 950 1080 900 V1920 H760 Z" fill="#050506" />
      <path d="M200 1920 Q420 1500 520 1220 Q600 1000 760 900 L840 920 Q700 1020 660 1240 Q600 1560 760 1920 Z" fill={c([90, 88, 84], [30, 31, 34])} stroke={INK} strokeWidth="9" />
      {t < 0.6 && [[560, 1400, 1], [690, 1060, 0.6]].map(([x, y, s], i) => <g key={i} transform={`translate(${x} ${y - f * 2 * s}) scale(${s})`} opacity={1 - t * 1.6}><rect x="-50" y="-40" width="100" height="70" rx="14" fill={i ? '#2a4a8a' : '#c23a2a'} stroke={INK} strokeWidth="6" /><circle cx="-30" cy="-30" r="8" fill="#ffd76a" /><circle cx="30" cy="-30" r="8" fill="#ffd76a" /></g>)}
      <Kabut y={1700 - t * 600} f={f} o={0.3 + t * 0.4} />
    </>);
  }

  if (m === 'tebing_bawah') return svg(<>
    <Langit f={f} />
    <Tebing d="M-40 1920 L-40 0 H560 Q420 300 460 700 Q540 1100 600 1920 Z" f={f} seed={3} />
    <Tebing d="M1120 1920 L1120 200 Q900 300 860 700 Q820 1200 740 1920 Z" f={f} seed={5} />
    <path d="M560 0 Q620 120 700 260 Q800 220 900 260" stroke="#0a120c" strokeWidth="40" fill="none" />
    <Kabut y={1700} f={f} o={0.5} />
    <ellipse cx="660" cy="400" rx="200" ry="300" fill={KABUT} opacity="0.06" />
  </>);

  if (m === 'papan') return svg(<>
    <Langit f={f} />
    <Tebing d="M-40 0 H1120 V1920 H-40 Z" f={f} seed={4} />
    <rect width="1080" height="1920" fill="#000" opacity="0.35" />
    <rect x="520" y="1000" width="40" height="920" fill="#4a4c50" stroke={INK} strokeWidth="8" />
    <g transform="translate(540 740) rotate(45)">
      <rect x="-270" y="-270" width="540" height="540" rx="30" fill="#d8b030" stroke={INK} strokeWidth="16" />
      <rect x="-240" y="-240" width="480" height="480" rx="20" fill="none" stroke={INK} strokeWidth="10" />
    </g>
    <path d="M440 900 V700 Q440 620 520 620 H660 M610 570 L670 620 L610 670" stroke={INK} strokeWidth="38" fill="none" strokeLinecap="round" strokeLinejoin="round" />
    {[[380, 560], [700, 880], [520, 1000], [760, 560]].map(([x, y], i) => <ellipse key={i} cx={x} cy={y} rx="40" ry="20" fill="#8a4a1a" opacity="0.85" />)}
    {[420, 560, 700].map((x, i) => <ellipse key={x} cx={x} cy={600 + ((f * 3 + i * 120) % 500)} rx="7" ry="11" fill="#e8f0f0" opacity="0.6" />)}
    <ellipse cx="540" cy="700" rx="420" ry="420" fill={KABUT} opacity="0.12" />
  </>);

  if (m === 'dinding_pahat' || m === 'batu_basah' || m === 'tetes') return svg(<>
    <Tebing d="M-40 -40 H1120 V1960 H-40 Z" f={f} seed={m === 'tetes' ? 7 : 6} />
    {m === 'dinding_pahat' && Array.from({length: 14}, (_, i) => <path key={i} d={`M${80 + (i % 5) * 200} ${200 + Math.floor(i / 5) * 500} l40 ${120} m30 -110 l40 120 m30 -110 l40 120`} stroke="#0a0a0c" strokeWidth="12" strokeLinecap="round" />)}
    {m === 'dinding_pahat' && <rect width="1080" height="1920" fill={KABUT} opacity="0.06" />}
    {m === 'batu_basah' && <>
      <rect y="1250" width="1080" height="670" fill={ASPAL} />
      <path d="M0 1250 H1080" stroke="#d8d4c0" strokeWidth="10" opacity="0.3" />
      <path d="M300 1260 Q300 900 480 860 Q700 830 760 1000 Q800 1180 760 1260 Z" fill="#202226" stroke={INK} strokeWidth="10" />
      <path d="M380 1000 Q480 920 620 940" stroke={BATU_H} strokeWidth="14" fill="none" opacity="0.6" />
    </>}
    {m === 'tetes' && <>
      <path d="M520 0 L560 400 L500 700 L560 1000" stroke={INK} strokeWidth="26" fill="none" />
      <rect y="1300" width="1080" height="620" fill={ASPAL} />
      {[0, 1, 2].map((i) => { const y = 1000 + ((f * 6 + i * 110) % 330); return <ellipse key={i} cx="560" cy={y} rx="9" ry="15" fill="#d8e8f0" opacity="0.8" />; })}
      {[0, 1].map((i) => { const r = ((f * 2 + i * 40) % 80); return <ellipse key={'r' + i} cx="560" cy="1360" rx={r * 2.5} ry={r * 0.6} fill="none" stroke="#a8b8c8" strokeWidth="3" opacity={1 - r / 80} />; })}
      <ellipse cx="560" cy="1360" rx="260" ry="40" fill="#3a4450" opacity="0.5" />
    </>}
    <rect width="1080" height="1920" fill="#000" opacity="0.2" />
  </>);

  if (m === 'tikungan_atas' || m === 'atas_lampu' || m === 'atas_hutan') {
    const a = (T * 1.2) * Math.PI * 0.9;
    const lx = 540 + Math.cos(Math.PI + a) * 380, ly = 1000 + Math.sin(Math.PI + a) * 380;
    return svg(<>
      <rect width="1080" height="1920" fill={HUTAN} />
      {Array.from({length: 30}, (_, i) => <circle key={i} cx={(i * 173) % 1080} cy={(i * 271) % 1920} r={80 + (i % 4) * 25} fill={i % 2 ? '#14241a' : '#0c160e'} stroke={INK} strokeWidth="4" />)}
      {m === 'atas_hutan' ? <>
        <path d="M380 1920 Q600 1500 460 1100 Q320 700 600 300 Q700 140 660 -20" stroke={ASPAL} strokeWidth="150" fill="none" />
        <path d="M380 1920 Q600 1500 460 1100 Q320 700 600 300 Q700 140 660 -20" stroke="#d8d4c0" strokeWidth="6" strokeDasharray="40 40" fill="none" opacity="0.3" />
        <Tebing d="M560 1920 Q760 1500 640 1100 Q520 700 780 300 L1120 300 V1920 Z" f={f} seed={8} />
      </> : <>
        {/* tikungan U di pinggir jurang */}
        <path d="M160 1920 V1000 A380 380 0 0 1 920 1000 V1920" stroke={ASPAL} strokeWidth="170" fill="none" />
        <path d="M160 1920 V1000 A380 380 0 0 1 920 1000 V1920" stroke="#d8d4c0" strokeWidth="6" strokeDasharray="40 40" fill="none" opacity="0.35" />
        <path d="M245 1920 V1000 A295 295 0 0 1 835 1000 V1920 Z" fill="#050506" />
        <path d="M250 1000 A290 290 0 0 1 830 1000" stroke="#8a8c90" strokeWidth="14" fill="none" />
        <Tebing d="M-40 -40 H1120 V560 Q540 380 -40 560 Z" f={f} seed={9} />
        {m === 'atas_lampu' && <g>
          <path d={`M${lx} ${ly} L${lx + Math.cos(a) * 260 - 80} ${ly + Math.sin(a) * 260} L${lx + Math.cos(a) * 260 + 80} ${ly + Math.sin(a) * 260} Z`} fill={KABUT} opacity="0.3" />
          <circle cx={lx} cy={ly} r="22" fill="#fff0b0" />
          <circle cx={lx} cy={ly} r="70" fill={KABUT} opacity="0.3" />
        </g>}
      </>}
      <Kabut y={1300} f={f} o={0.35} />
      <rect width="1080" height="1920" fill="#000" opacity="0.15" />
    </>);
  }

  if (m === 'jurang' || m === 'mata_jurang') {
    const glow = 0.85 + 0.15 * Math.sin(f / 7);
    return svg(<>
      <rect width="1080" height="1920" fill="#030304" />
      <Tebing d="M-40 600 Q200 800 160 1400 L-40 1920 Z" f={f} seed={10} />
      <Tebing d="M1120 500 Q860 760 920 1400 L1120 1920 Z" f={f} seed={11} />
      <Kabut y={1000} f={f} o={0.6} />
      <Kabut y={1400} f={f + 50} o={0.5} />
      {m === 'mata_jurang' && <g opacity={glow}>
        <ellipse cx="460" cy="1050" rx="80" ry="40" fill="#ff2a1a" opacity="0.45" /><ellipse cx="640" cy="1050" rx="80" ry="40" fill="#ff2a1a" opacity="0.45" />
        <ellipse cx="460" cy="1050" rx="30" ry="16" fill="#ff5a3a" /><ellipse cx="640" cy="1050" rx="30" ry="16" fill="#ff5a3a" />
        <circle cx="460" cy="1050" r="6" fill="#200" /><circle cx="640" cy="1050" r="6" fill="#200" />
      </g>}
      {/* pagar besi di depan kamera */}
      <Pagar y={1580} s={1.6} />
      <rect y="1700" width="1080" height="220" fill={ASPAL} />
    </>);
  }

  if (m === 'rumput') {
    const w = Math.sin(f / 4);
    return svg(<>
      <rect width="1080" height="1920" fill="#060608" />
      <Kabut y={700} f={f} o={0.5} />
      <Tebing d="M-40 1400 Q540 1300 1120 1420 V1960 H-40 Z" f={f} seed={12} />
      {Array.from({length: 34}, (_, i) => { const x = 20 + i * 32; return <path key={i} d={`M${x} 1440 Q${x + 20 + w * 30} 1100 ${x + 60 + w * (60 + (i % 3) * 20)} ${780 + (i % 5) * 60}`} stroke={i % 2 ? '#4a6a2a' : '#5a7a34'} strokeWidth="12" fill="none" strokeLinecap="round" />; })}
      {[0, 1, 2, 3].map((i) => <path key={i} d={`M-100 ${500 + i * 160} q300 ${-30 + w * 20} 600 0 t600 0`} stroke={KABUT} strokeWidth="4" fill="none" opacity="0.3" />)}
    </>);
  }

  if (m === 'pov_kabut' || m === 'marka') {
    const marka = m === 'marka';
    return svg(<>
      <rect width="1080" height="1920" fill="#0a0a0c" />
      {marka ? <>
        <rect y="0" width="1080" height="1920" fill={ASPAL} />
        <path d="M620 1920 L560 0" stroke="#d8d4c0" strokeWidth="44" opacity="0.55" strokeDasharray="300 40" />
        <path d="M720 1920 L700 0 H1080 V1920 Z" fill="#050506" />
        {Array.from({length: 30}, (_, i) => <circle key={i} cx={(i * 131) % 700} cy={(i * 271) % 1920} r="4" fill="#2e2f32" />)}
        <rect width="1080" height="900" fill={KABUT} opacity="0.35" />
        <Kabut y={500} f={f} o={1} />
      </> : <>
        <path d="M0 1920 L460 900 H620 L1080 1920 Z" fill={ASPAL} stroke={INK} strokeWidth="9" />
        <path d="M540 1920 L540 900" stroke="#d8d4c0" strokeWidth="12" strokeDasharray="80 80" strokeDashoffset={-f * 4} opacity="0.5" />
        <path d="M0 1920 L420 900" stroke="#d8d4c0" strokeWidth="8" opacity="0.35" />
        <path d="M380 1920 L540 900 L700 1920 Z" fill={KABUT} opacity="0.15" />
        <Kabut y={900} f={f} o={1} />
        <Kabut y={1200} f={f + 40} o={0.8} />
        <rect width="1080" height="1100" fill={KABUT} opacity="0.22" />
      </>}
    </>);
  }

  if (m === 'semak' || m === 'pagar_atas' || m === 'motor_sein') return svg(<>
    <Langit f={f} />
    <rect y="900" width="1080" height="1020" fill="#050506" />
    <Kabut y={1000} f={f} o={0.55} />
    <rect y={m === 'pagar_atas' ? 1300 : 1450} width="1080" height="600" fill={ASPAL} />
    {m === 'pagar_atas' ? <Pagar y={1000} s={2.6} /> : <Pagar y={1360} s={1.3} />}
    {m === 'motor_sein' && (() => {
      const on = Math.floor(f / 12) % 2 === 0;
      return <g transform="translate(540 1500)">
        <ellipse cx="0" cy="30" rx="280" ry="24" fill="#000" opacity="0.6" />
        <circle cx="-180" cy="-30" r="70" fill="#151515" stroke={INK} strokeWidth="10" /><circle cx="190" cy="-30" r="70" fill="#151515" stroke={INK} strokeWidth="10" />
        <path d="M-200 -80 Q-100 -200 60 -190 L200 -120 L170 -60 H-150 Z" fill="#2a3a5a" stroke={INK} strokeWidth="8" />
        <rect x="-140" y="-230" width="180" height="40" rx="18" fill="#141414" stroke={INK} strokeWidth="6" />
        <path d="M150 -150 L190 -280 M150 -280 H240" stroke="#3a3a3a" strokeWidth="14" strokeLinecap="round" />
        <rect x="-250" y="-130" width="40" height="24" rx="6" fill={on ? '#ffa020' : '#5a3a10'} />
        <circle cx="-230" cy="-118" r="60" fill="#ffa020" opacity={on ? 0.35 : 0} />
        <rect x="220" y="-200" width="34" height="22" rx="6" fill={on ? '#ffa020' : '#5a3a10'} />
      </g>;
    })()}
    {m === 'semak' && <Lampu x={160} y={1460} s={1} />}
  </>);

  if (m === 'gelap_kabut') return svg(<>
    <rect width="1080" height="1920" fill="#060607" />
    <Kabut y={500} f={f} o={0.5} />
    <Kabut y={1400} f={f + 60} o={0.4} />
  </>);

  if (m === 'pohon_bawah' || m === 'akar') return svg(<>
    <Langit f={f} />
    {m === 'pohon_bawah' ? <>
      <Tebing d="M-40 1920 L-40 0 H400 Q300 600 360 1200 Q400 1600 300 1920 Z" f={f} seed={13} />
      {/* batang besar miring menjorok */}
      <path d="M260 1920 Q300 1300 520 900 Q700 600 1100 420 L1120 640 Q820 760 700 1000 Q560 1300 560 1920 Z" fill="#4a3624" stroke={INK} strokeWidth="12" />
      <path d="M340 1800 Q380 1300 560 1000 M480 1900 Q500 1400 640 1060" stroke="#0e0a06" strokeWidth="14" fill="none" />
      <path d="M700 700 Q800 400 1000 260 M900 560 Q1000 520 1120 560" stroke="#4a3624" strokeWidth="40" fill="none" strokeLinecap="round" />
      <ellipse cx="900" cy="300" rx="320" ry="200" fill="#1e3020" stroke={INK} strokeWidth="8" />
      <path d="M0 1920 L540 1600 H1080 V1920 Z" fill={ASPAL} opacity="0.8" />
    </> : <>
      <Tebing d="M-40 -40 H1120 V900 Q540 800 -40 900 Z" f={f} seed={14} />
      <rect y="880" width="1080" height="1040" fill="#0a0a0c" />
      <rect x="380" y="0" width="320" height="1200" fill="#3a2a1c" stroke={INK} strokeWidth="12" />
      <path d="M380 1000 Q200 1200 60 1600 M700 1000 Q880 1200 1020 1600" stroke="#1e1610" strokeWidth="70" fill="none" strokeLinecap="round" />
    </>}
    <Kabut y={1500} f={f} o={0.4} />
  </>);

  if (m === 'klakson') return svg(<>
    <rect width="1080" height="1920" fill="#0a0a0b" />
    <path d="M540 0 L100 1920 H980 Z" fill={KABUT} opacity="0.12" />
    <ellipse cx="540" cy="900" rx="500" ry="500" fill={KABUT} opacity="0.1" />
    {/* bracket + klakson bulat berdebu */}
    <rect x="510" y="300" width="60" height="420" fill="#2a2a2e" stroke={INK} strokeWidth="8" />
    <circle cx="540" cy="900" r="300" fill="#2a2a2e" stroke={INK} strokeWidth="14" />
    <circle cx="540" cy="900" r="250" fill="#3a3a3e" stroke={INK} strokeWidth="8" />
    {Array.from({length: 12}, (_, i) => <circle key={i} cx="540" cy="900" r={60 + i * 15} fill="none" stroke="#2e2e32" strokeWidth="5" />)}
    <circle cx="540" cy="900" r="60" fill="#1e1e22" stroke={INK} strokeWidth="8" />
    {Array.from({length: 60}, (_, i) => <circle key={'d' + i} cx={540 + Math.cos(i * 2.4) * ((i * 37) % 240)} cy={900 + Math.sin(i * 2.4) * ((i * 37) % 240)} r={3 + (i % 4) * 2} fill="#8a8470" opacity="0.5" />)}
    <path d="M330 760 Q420 650 560 640" stroke="#e8e0c0" strokeWidth="14" fill="none" opacity="0.25" />
    <rect x="200" y="1260" width="160" height="60" rx="10" fill="#c23a2a" stroke={INK} strokeWidth="6" opacity="0.6" />
  </>);

  return svg(<rect width="1080" height="1920" fill="#000" />);
};
export default Cadas;
