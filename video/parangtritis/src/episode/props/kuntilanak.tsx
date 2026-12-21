import React from 'react';
import type {AssetProps} from '../../engine/types';

// Kuntilanak Parangtritis (BERGERAK). Gaun putih panjang kusam, rambut hitam panjang, wajah pucat kebiruan, mata merah, kuku hitam panjang.
// berdiri (800x1500): gaun & rambut berkibar kencang ke KIRI (melawan angin laut yang ke kanan), kepala pelan menoleh, melayang sedikit.
// wajah (1080x1920): wajah mendekat, rambut tercambuk angin, mata makin menyala, satu tangan berkuku hitam terangkat di depan dada.
const INK = '#040608', GAUN = '#dce2e6', GAUN_D = '#9aa6b0', KULIT = '#cad4dc', KULIT_D = '#8c98a6', RAMBUT = '#07080a', HL = '#4a5468', MERAH = '#ff2a1a';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };

const Kuntilanak: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = f / Math.max(1, D);
  const g = (i: number, sp = 3) => Math.sin(f / sp + i * 0.8);
  if (pose === 'wajah') {
    const s = 1 + ease(T) * 0.16; const glow = 0.55 + ease(T * 1.4) * 0.45 + 0.1 * Math.sin(f / 4);
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <g transform={`translate(540 950) scale(${s}) translate(-540 -950)`}>
          {[0, 1, 2, 3, 4, 5, 6].map((i) => <path key={'h' + i} d={`M${520 + i * 20} ${480 + i * 40} Q${300 + g(i, 4) * 40} ${560 + i * 60} ${40 - i * 20 + g(i, 3) * 60} ${600 + i * 120 + g(i, 5) * 40}`} stroke={RAMBUT} strokeWidth={60 - i * 4} fill="none" strokeLinecap="round" />)}
          <path d="M260 1920 Q200 900 340 500 Q540 300 740 500 Q880 900 820 1920 Z" fill={RAMBUT} stroke={HL} strokeWidth="8" />
          <path d="M370 590 Q540 450 710 590 Q760 860 670 1080 Q540 1190 410 1080 Q320 860 370 590 Z" fill={KULIT} stroke={INK} strokeWidth="10" />
          <ellipse cx="470" cy="810" rx="72" ry="48" fill="#141c28" /><ellipse cx="610" cy="810" rx="72" ry="48" fill="#141c28" />
          <g opacity={glow}>
            <circle cx="470" cy="812" r="62" fill={MERAH} opacity="0.3" /><circle cx="610" cy="812" r="62" fill={MERAH} opacity="0.3" />
            <circle cx={470 + 8} cy="812" r="22" fill={MERAH} /><circle cx={610 + 8} cy="812" r="22" fill={MERAH} />
            <circle cx={470 + 10} cy="812" r="8" fill="#200" /><circle cx={610 + 10} cy="812" r="8" fill="#200" />
          </g>
          <path d="M540 860 L522 950 L558 950" stroke={KULIT_D} strokeWidth="8" fill="none" />
          <path d="M470 1020 Q540 1000 610 1020 Q585 1050 540 1054 Q495 1050 470 1020 Z" fill="#100606" stroke={INK} strokeWidth="6" />
          {[0, 1, 2, 3].map((i) => <path key={i} d={`M${350 + i * 34} 520 Q${330 + i * 30 + g(i) * 20} 900 ${300 + i * 30 + g(i, 4) * 40} 1500`} stroke={RAMBUT} strokeWidth={26 - i * 2} fill="none" strokeLinecap="round" />)}
        </g>
        <g transform={`translate(0 ${Math.sin(f / 10) * 10})`}>
          <path d="M840 1920 Q800 1500 760 1320 L880 1300 Q940 1500 960 1920 Z" fill={KULIT} stroke={INK} strokeWidth="8" />
          {[0, 1, 2, 3].map((i) => { const bx = 780 + i * 30, by = 1320, tx = 690 + i * 70, ty = 1140 - Math.abs(i - 1.5) * 40; const nx = tx + (tx - bx) * 0.7, ny = ty - 150; return <g key={'j' + i}>
            <path d={`M${bx} ${by} Q${(bx + tx) / 2 - 10} ${(by + ty) / 2} ${tx} ${ty}`} stroke={KULIT} strokeWidth="24" strokeLinecap="round" fill="none" />
            <circle cx={(bx + tx) / 2} cy={(by + ty) / 2} r="13" fill={KULIT_D} />
            <path d={`M${tx} ${ty} Q${tx + (nx - tx) * 0.4} ${ty - 90} ${nx} ${ny}`} stroke="#c8d4dc" strokeWidth="22" strokeLinecap="round" fill="none" />
            <path d={`M${tx} ${ty} Q${tx + (nx - tx) * 0.4} ${ty - 90} ${nx} ${ny}`} stroke="#060404" strokeWidth="13" strokeLinecap="round" fill="none" />
          </g>; })}
        </g>
      </svg>
    );
  }
  const float = Math.sin(f / 20) * 10; const s = 1 + ease((T - 0.3) / 0.6) * 0.1; const look = 10 * ease((T - 0.2) / 0.5);
  return (
    <svg width={800} height={1500} viewBox="0 0 800 1500">
      <g transform={`translate(0 ${float}) translate(440 1500) scale(${s}) translate(-440 -1500)`}>
        {/* rambut tercambuk ke kiri */}
        {[0, 1, 2, 3, 4].map((i) => <path key={'h' + i} d={`M${420 + i * 10} ${340 + i * 30} Q${260 + g(i) * 30} ${360 + i * 40} ${60 + g(i, 4) * 40 - i * 10} ${420 + i * 70 + g(i, 2) * 30}`} stroke={RAMBUT} strokeWidth={36 - i * 4} fill="none" strokeLinecap="round" />)}
        {/* gaun berkibar ke kiri */}
        <path d={`M380 500 Q340 900 ${260 + g(1) * 20} 1480 L${180 + g(2) * 40} ${1440 + g(3) * 20} L${110 + g(3) * 50} ${1400 + g(4) * 30} L${40 + g(4) * 60} ${1330 + g(5) * 40} Q${200 + g(5) * 30} ${1000 + g(1) * 30} 300 ${700 + g(2) * 20} Q330 600 340 500 Z`} fill={GAUN_D} opacity="0.85" />
        <path d={`M360 500 Q330 900 300 1490 L360 1470 L420 1495 L480 1470 L520 1490 Q500 900 500 500 Z`} fill={GAUN} stroke={INK} strokeWidth="8" />
        <path d={`M360 520 Q${250 + g(0) * 30} 760 ${140 + g(1) * 50} 1000 L${200 + g(2) * 40} 1050 Q${300 + g(3) * 20} 820 380 620 Z`} fill={GAUN} stroke={INK} strokeWidth="6" />
        <path d="M430 520 Q420 1000 410 1470" stroke={GAUN_D} strokeWidth="10" fill="none" />
        {/* lengan menjuntai, kuku hitam */}
        <path d="M500 520 Q540 720 530 900" stroke={GAUN} strokeWidth="46" fill="none" strokeLinecap="round" />
        <path d="M500 520 Q540 720 530 900" stroke={INK} strokeWidth="5" fill="none" />
        <ellipse cx="530" cy="920" rx="20" ry="30" fill={KULIT} stroke={INK} strokeWidth="4" />
        {[-10, 0, 10].map((d) => <path key={d} d={`M${530 + d} 945 L${528 + d * 1.4} 1030`} stroke="#000" strokeWidth="6" strokeLinecap="round" />)}
        <g transform={`rotate(${look} 430 480)`}>
          <ellipse cx="430" cy="390" rx="78" ry="96" fill={KULIT} stroke={INK} strokeWidth="7" />
          <g opacity={0.75 + 0.25 * Math.sin(f / 5)}>
            <circle cx="410" cy="400" r="20" fill={MERAH} opacity="0.35" /><circle cx="462" cy="400" r="20" fill={MERAH} opacity="0.35" />
            <circle cx="410" cy="400" r="8" fill={MERAH} /><circle cx="462" cy="400" r="8" fill={MERAH} />
          </g>
          <path d="M350 320 Q430 270 510 320 Q500 340 490 520 L470 520 Q470 420 450 350 Q415 370 390 520 L350 520 Q340 400 350 320 Z" fill={RAMBUT} stroke={HL} strokeWidth="5" />
        </g>
      </g>
    </svg>
  );
};
export default Kuntilanak;
