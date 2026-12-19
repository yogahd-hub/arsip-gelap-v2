import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#1a1412';
const BATA = '#7a2e22', BATA_D = '#4a1a14', KABUT = '#e8c060';

// Jembatan Sulfat: jembatan besi tua bercat merah bata di atas sungai gelap, kabut kuning, lampu jalan kuning.
// pose: wide | bawah | pagar | plang | atas_senja | trotoar | pagar_lebar | pov | tiang | kabut_gelap | celah | kabut_atas | embun | lampu | sandal | pagar_bawah
const Fog: React.FC<{y: number; o?: number; f: number}> = ({y, o = 0.3, f}) => (
  <g opacity={o}>
    <ellipse cx={540 + Math.sin(f / 40) * 60} cy={y} rx="700" ry="90" fill={KABUT} opacity="0.35" />
    <ellipse cx={400 - Math.sin(f / 33) * 50} cy={y + 120} rx="620" ry="70" fill={KABUT} opacity="0.28" />
  </g>
);
const Lampu: React.FC<{x: number; y: number; s?: number; on?: number}> = ({x, y, s = 1, on = 1}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <circle cx="-70" cy="-520" r="170" fill={KABUT} opacity={0.22 * on} />
    <rect x="-9" y="-520" width="18" height="520" fill="#2e2a2a" stroke={INK} strokeWidth="6" />
    <path d="M0 -515 Q-40 -560 -80 -525" stroke="#2e2a2a" strokeWidth="14" fill="none" strokeLinecap="round" />
    <path d="M-104 -530 H-58 L-64 -506 H-96 Z" fill={on > 0.5 ? '#ffd76a' : '#4a4030'} stroke={INK} strokeWidth="6" />
  </g>
);
// pagar besi berkarat dilihat dari samping (rangka X)
const Pagar: React.FC<{y: number; h: number; s?: number; dx?: number}> = ({y, h, s = 1, dx = 0}) => (
  <g transform={`translate(${dx} 0)`}>
    <rect x="-40" y={y - h} width="1160" height={22 * s} fill={BATA} stroke={INK} strokeWidth={8 * s} />
    <rect x="-40" y={y - 22 * s} width="1160" height={22 * s} fill={BATA} stroke={INK} strokeWidth={8 * s} />
    {Array.from({length: 12}, (_, i) => (
      <g key={i}>
        <line x1={i * 100} y1={y - h} x2={i * 100 + 100} y2={y} stroke={BATA_D} strokeWidth={12 * s} />
        <line x1={i * 100 + 100} y1={y - h} x2={i * 100} y2={y} stroke={BATA_D} strokeWidth={12 * s} />
        <rect x={i * 100 - 9 * s} y={y - h} width={18 * s} height={h} fill={BATA} stroke={INK} strokeWidth={6 * s} />
      </g>
    ))}
  </g>
);

const Jembatan: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const m = pose ?? 'wide';
  const T = f / Math.max(1, D);
  const sky = <><defs><linearGradient id="jb-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#05050a" /><stop offset="1" stopColor="#2a2014" /></linearGradient></defs><rect width="1080" height="1920" fill="url(#jb-sky)" /></>;
  if (m === 'wide' || m === 'kabut_atas') {
    const top = m === 'kabut_atas';
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        {sky}
        <path d="M0 900 Q200 780 400 860 Q620 760 820 850 Q960 790 1080 830 V1000 H0 Z" fill="#0c120c" stroke={INK} strokeWidth="8" />
        {/* sungai */}
        <rect y="1150" width="1080" height="770" fill="#07090e" />
        {[1250, 1400, 1560, 1720].map((y, i) => <path key={y} d={`M${(f * (2 + i)) % 200 - 200} ${y} h300 m100 0 h260 m120 0 h300`} stroke={KABUT} strokeWidth="5" opacity="0.18" />)}
        {/* pilar beton */}
        {[260, 820].map((x) => <rect key={x} x={x - 45} y="1010" width="90" height="400" fill="#3a3632" stroke={INK} strokeWidth="9" />)}
        {/* gelagar + rangka besi */}
        <rect x="-20" y="980" width="1120" height="50" fill="#4a4440" stroke={INK} strokeWidth="9" />
        <Pagar y={980} h={150} />
        <path d="M-20 830 Q540 650 1100 830" stroke={BATA} strokeWidth="26" fill="none" />
        <path d="M-20 830 Q540 650 1100 830" stroke={INK} strokeWidth="36" fill="none" opacity="0.3" />
        {Array.from({length: 10}, (_, i) => { const x = 60 + i * 107; const yy = 830 - 180 * (1 - Math.pow((x - 540) / 560, 2)); return <line key={i} x1={x} y1={yy} x2={x} y2="980" stroke={BATA_D} strokeWidth="12" />; })}
        <Lampu x={180} y={980} s={0.8} /><Lampu x={900} y={980} s={0.8} />
        <ellipse cx="540" cy="1340" rx="500" ry="70" fill={KABUT} opacity="0.08" />
        <Fog y={top ? 900 : 1100} o={top ? 0.9 : 0.45} f={f} />
        {top && <Fog y={1200} o={0.8} f={f + 90} />}
      </svg>
    );
  }
  if (m === 'bawah' || m === 'celah') {
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <rect width="1080" height="1920" fill="#0b0b0e" />
        {/* langit-langit beton dari bawah, balok melintang */}
        <path d="M0 0 H1080 V700 L540 900 L0 700 Z" fill="#2e2b28" />
        {[0, 1, 2, 3, 4].map((i) => <path key={i} d={`M${-100 + i * 320} 0 L${540 + (i - 2) * 60} 880`} stroke="#1a1816" strokeWidth={m === 'celah' ? 70 : 40} />)}
        {[200, 420, 600].map((y) => <path key={y} d={`M0 ${y} Q540 ${y + 120} 1080 ${y}`} stroke="#45403a" strokeWidth="22" fill="none" />)}
        {/* noda lembap */}
        {[[220, 300], [760, 420], [500, 160]].map(([x, y], i) => <ellipse key={i} cx={x} cy={y} rx="90" ry="40" fill="#3e4a32" opacity="0.6" />)}
        {/* tetesan */}
        {[300, 620, 840].map((x, i) => <circle key={x} cx={x} cy={600 + ((f * 4 + i * 90) % 500)} r="6" fill="#9ab0c0" opacity="0.6" />)}
        {/* pilar kiri-kanan + air */}
        <rect x="0" y="700" width="200" height="1220" fill="#24211e" stroke={INK} strokeWidth="9" />
        <rect x="880" y="700" width="200" height="1220" fill="#24211e" stroke={INK} strokeWidth="9" />
        <rect x="200" y="1300" width="680" height="620" fill="#05070b" />
        <ellipse cx="540" cy="1360" rx="300" ry="30" fill={KABUT} opacity="0.12" />
        {m === 'celah' && <rect x="420" y="760" width="240" height="560" fill="#000" opacity="0.85" />}
        <rect width="1080" height="1920" fill="#000" opacity="0.15" />
      </svg>
    );
  }
  if (m === 'pagar' || m === 'pagar_lebar' || m === 'embun' || m === 'pagar_bawah') {
    const big = m !== 'pagar_lebar';
    const shake = m === 'pagar' ? Math.sin(f * 1.3) * 3 : 0;
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        {sky}
        <rect y="1000" width="1080" height="920" fill="#07090e" />
        <Fog y={900} o={0.5} f={f} />
        {!big && <><Lampu x={900} y={1300} s={1} /><rect y="1300" width="1080" height="620" fill="#2a2730" stroke={INK} strokeWidth="8" /></>}
        <g transform={`translate(0 ${shake})`}>
          {big ? (
            <g>
              {/* pagar besar close-up */}
              <rect x="-40" y="700" width="1160" height="60" fill={BATA} stroke={INK} strokeWidth="12" />
              <rect x="-40" y="1380" width="1160" height="60" fill={BATA} stroke={INK} strokeWidth="12" />
              <line x1="-40" y1="760" x2="560" y2="1380" stroke={BATA_D} strokeWidth="34" />
              <line x1="560" y1="760" x2="-40" y2="1380" stroke={BATA_D} strokeWidth="34" />
              <line x1="560" y1="760" x2="1160" y2="1380" stroke={BATA_D} strokeWidth="34" />
              <line x1="1160" y1="760" x2="560" y2="1380" stroke={BATA_D} strokeWidth="34" />
              <rect x="530" y="700" width="60" height="740" fill={BATA} stroke={INK} strokeWidth="12" />
              {/* karat */}
              {[[120, 730], [700, 720], [560, 1000], [900, 1400], [300, 1410]].map(([x, y], i) => <ellipse key={i} cx={x} cy={y} rx="40" ry="16" fill="#a0521a" opacity="0.8" />)}
              {[[590, 1440], [80, 1440]].map(([x, y], i) => <path key={i} d={`M${x} ${y} v${40 + i * 20}`} stroke="#a0521a" strokeWidth="8" />)}
            </g>
          ) : <Pagar y={1300} h={260} />}
        </g>
        {m === 'embun' && [180, 420, 760, 980].map((x, i) => {
          const y = 1440 + ((f * 3 + i * 50) % 300);
          return <g key={x}><ellipse cx={x} cy="1444" rx="10" ry="14" fill="#cfe0f0" opacity="0.9" /><ellipse cx={x} cy={y} rx="8" ry="12" fill="#cfe0f0" opacity="0.7" /></g>;
        })}
        {m === 'embun' && <rect y="1700" width="1080" height="220" fill="#16151a" />}
        {m === 'pagar_bawah' && <rect width="1080" height="1920" fill="#000" opacity="0.35" />}
      </svg>
    );
  }
  if (m === 'plang') {
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <defs><linearGradient id="jb-sore" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#a8622e" /><stop offset="1" stopColor="#e0a85a" /></linearGradient></defs>
        <rect width="1080" height="1920" fill="url(#jb-sore)" />
        <circle cx="820" cy="560" r="110" fill="#ffd890" opacity="0.6" />
        <path d="M0 1100 Q300 1000 600 1060 Q850 990 1080 1050 V1300 H0 Z" fill="#5a4a2a" />
        <path d="M0 1500 L1080 1360 V1920 H0 Z" fill="#4a4448" stroke={INK} strokeWidth="9" />
        <path d="M0 1620 L1080 1470" stroke="#e8dca0" strokeWidth="10" strokeDasharray="70 60" opacity="0.6" />
        {/* plang */}
        <rect x="455" y="760" width="26" height="760" fill="#5a5a60" stroke={INK} strokeWidth="7" />
        <rect x="595" y="760" width="26" height="760" fill="#5a5a60" stroke={INK} strokeWidth="7" />
        <rect x="290" y="620" width="500" height="230" rx="10" fill="#2a5a3a" stroke={INK} strokeWidth="11" />
        <rect x="310" y="640" width="460" height="190" rx="6" fill="none" stroke="#e8e0c8" strokeWidth="5" />
        <text x="540" y="725" textAnchor="middle" fontFamily="Arial, sans-serif" fontWeight="900" fontSize="64" fill="#f0e8d0">JEMBATAN</text>
        <text x="540" y="805" textAnchor="middle" fontFamily="Arial, sans-serif" fontWeight="900" fontSize="64" fill="#f0e8d0">SULFAT</text>
        {[[330, 650], [720, 810], [600, 700]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r="14" fill="#8a4a1a" opacity="0.7" />)}
        <rect width="1080" height="1920" fill="#1a0a04" opacity="0.25" />
      </svg>
    );
  }
  if (m === 'atas_senja') {
    const t = Math.min(1, T * 1.4);
    const lerp = (a: number, b: number) => Math.round(a + (b - a) * t);
    const water = `rgb(${lerp(70, 6)},${lerp(60, 8)},${lerp(50, 14)})`;
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <rect width="1080" height="1920" fill={water} />
        <rect x="0" y="0" width="200" height="1920" fill={`rgb(${lerp(70, 10)},${lerp(80, 16)},${lerp(40, 12)})`} />
        <rect x="880" y="0" width="200" height="1920" fill={`rgb(${lerp(70, 10)},${lerp(80, 16)},${lerp(40, 12)})`} />
        {/* jembatan lurus dari atas */}
        <rect x="390" y="0" width="300" height="1920" fill={`rgb(${lerp(90, 30)},${lerp(86, 28)},${lerp(90, 34)})`} stroke={INK} strokeWidth="9" />
        <rect x="370" y="0" width="22" height="1920" fill={BATA} stroke={INK} strokeWidth="6" />
        <rect x="688" y="0" width="22" height="1920" fill={BATA} stroke={INK} strokeWidth="6" />
        <line x1="540" y1="0" x2="540" y2="1920" stroke="#e8dca0" strokeWidth="8" strokeDasharray="60 60" opacity="0.5" />
        {[300, 900, 1500].map((y) => <g key={y}><circle cx="380" cy={y} r={60} fill={KABUT} opacity={0.25 * t} /><circle cx="380" cy={y} r="12" fill={t > 0.5 ? '#ffd76a' : '#666'} /></g>)}
        {t < 0.6 && <rect x="430" y={1700 - f * 6} width="70" height="120" rx="14" fill="#c23a2a" stroke={INK} strokeWidth="5" opacity={1 - t * 1.6} />}
      </svg>
    );
  }
  if (m === 'trotoar' || m === 'sandal') {
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <rect width="1080" height="1920" fill="#2a2730" />
        {Array.from({length: 16}, (_, r) => <line key={r} x1="0" y1={r * 130} x2="1080" y2={r * 130} stroke="#1e1c24" strokeWidth="6" />)}
        <ellipse cx="300" cy="500" rx="300" ry="220" fill={KABUT} opacity="0.2" />
        {/* bayangan tiang lampu memanjang */}
        <path d="M290 500 L1080 1700 L1080 1760 L270 520 Z" fill="#000" opacity="0.7" />
        <circle cx="290" cy="500" r="34" fill="#3a3632" stroke={INK} strokeWidth="7" />
        {/* pagar di kanan dari atas */}
        <rect x="960" y="0" width="40" height="1920" fill={BATA} stroke={INK} strokeWidth="8" />
        <rect x="1000" y="0" width="80" height="1920" fill="#06070b" />
        {m === 'sandal' && (
          <g transform="translate(820 1180) rotate(-20)">
            <path d="M-50 -110 Q0 -140 50 -110 Q70 40 40 110 Q0 130 -40 110 Q-70 40 -50 -110 Z" fill="#2f6ab0" stroke={INK} strokeWidth="8" />
            <path d="M0 -60 L-40 0 M0 -60 L40 0" stroke="#e8e0d0" strokeWidth="10" strokeLinecap="round" />
          </g>
        )}
        <Fog y={900} o={0.35} f={f} />
      </svg>
    );
  }
  if (m === 'pov' || m === 'tiang' || m === 'kabut_gelap' || m === 'lampu') {
    const blink = m === 'lampu' ? (T < 0.5 ? (Math.floor(f / 6) % 4 === 1 ? 0.1 : 1) : Math.max(0.15, 1 - (T - 0.5) * 2)) : 1;
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        {sky}
        {m !== 'kabut_gelap' && <>
          {/* trotoar menjauh */}
          <path d="M120 1920 L500 1000 H620 L1000 1920 Z" fill="#2c2a32" stroke={INK} strokeWidth="9" />
          {/* pagar kanan perspektif */}
          <path d="M620 1000 L1080 1420 V1500 L620 1030 Z" fill={BATA} stroke={INK} strokeWidth="6" />
          {Array.from({length: 10}, (_, i) => { const k = i / 9; return <line key={i} x1={620 + 460 * k} y1={1000 + 420 * k} x2={620 + 460 * k} y2={1030 + 470 * k} stroke={BATA_D} strokeWidth={4 + 14 * k} />; })}
          <path d="M500 1000 L0 1420 V1500 L500 1030 Z" fill={BATA} stroke={INK} strokeWidth="6" />
          <Lampu x={m === 'lampu' ? 640 : 660} y={1010} s={m === 'lampu' ? 1.3 : 0.6} on={blink} />
          {m === 'tiang' && <rect x="300" y="380" width="200" height="1300" fill="#3e3a36" stroke={INK} strokeWidth="10" />}
        </>}
        {m === 'lampu' && <rect width="1080" height="1920" fill="#000" opacity={0.6 * (1 - blink)} />}
        <Fog y={1000} o={m === 'kabut_gelap' ? 1 : 0.7} f={f} />
        <Fog y={1300} o={m === 'kabut_gelap' ? 0.8 : 0.5} f={f + 60} />
      </svg>
    );
  }
  return <svg width={1080} height={1920}><rect width="1080" height="1920" fill="#000" /></svg>;
};
export default Jembatan;
