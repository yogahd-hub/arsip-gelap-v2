import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#060808';
const GAUN = '#d8d4c4', GAUN_D = '#9c9888', KULIT = '#c8ccc4', RAMBUT = '#050505', HL = '#3a4440';

// Kuntilanak: hantu perempuan bergaun putih panjang kusam bernoda, rambut hitam sangat panjang terurai menutup
// sebagian wajah pucat, mata merah menyala, kuku hitam panjang, berdiri kaku sedikit melayang. Tanpa latar sendiri.
// pose: berdiri (default, seluruh badan) | wajah (close-up wajah + tangan berkuku hitam di depan)
const Kuntilanak: React.FC<AssetProps> = ({frame: f, pose}) => {
  const glow = 0.65 + 0.35 * Math.sin(f / 6);
  const sw = Math.sin(f / 30) * 6;
  if (pose === 'wajah') {
    return (
      <svg width={1080} height={1400} viewBox="0 0 1080 1400">
        <defs><radialGradient id="kn-eye" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stopColor="#ff2a1a" /><stop offset="1" stopColor="#ff2a1a" stopOpacity="0" /></radialGradient></defs>
        <path d="M100 1400 Q40 760 190 340 Q320 70 540 64 Q760 70 890 340 Q1040 760 980 1400 Z" fill={RAMBUT} stroke={HL} strokeWidth="8" />
        {[160, 230, 300, 780, 850, 920].map((x, i) => <path key={x} d={`M${x < 540 ? x + 70 : x - 70} 260 Q${x + sw} 800 ${x + (i % 2 ? 24 : -24)} 1400`} stroke={HL} strokeWidth="6" fill="none" opacity="0.8" />)}
        <path d="M310 560 Q310 270 540 250 Q770 270 770 560 Q770 880 540 990 Q310 880 310 560 Z" fill={KULIT} stroke={INK} strokeWidth="10" />
        <path d="M340 660 Q370 830 470 920 M740 660 Q710 830 610 920" stroke="#8e948c" strokeWidth="16" fill="none" opacity="0.7" />
        <ellipse cx="445" cy="575" rx="82" ry="56" fill="#2c2628" /><ellipse cx="635" cy="575" rx="82" ry="56" fill="#2c2628" />
        <circle cx="445" cy="580" r="72" fill="url(#kn-eye)" opacity={glow} /><circle cx="635" cy="580" r="72" fill="url(#kn-eye)" opacity={glow} />
        <circle cx="445" cy="580" r="20" fill="#ff3a22" /><circle cx="635" cy="580" r="20" fill="#ff3a22" />
        <circle cx="445" cy="580" r="7" fill="#100" /><circle cx="635" cy="580" r="7" fill="#100" />
        <path d="M540 615 L522 715 Q540 726 558 715" stroke={INK} strokeWidth="8" fill="none" />
        <path d="M472 815 Q540 785 608 815 Q578 875 540 878 Q502 875 472 815 Z" fill="#240a0e" stroke={INK} strokeWidth="7" />
        {/* helai rambut menutup sebagian wajah */}
        <path d="M540 90 Q410 240 375 460 Q345 690 398 990 Q300 910 262 710 Q232 420 362 180 Z" fill={RAMBUT} stroke={HL} strokeWidth="6" />
        <path d="M560 90 Q700 290 722 500 Q730 590 702 670 Q772 550 762 390 Q722 190 560 90 Z" fill={RAMBUT} stroke={HL} strokeWidth="6" />
        {/* tangan dengan kuku hitam panjang di depan wajah bawah */}
        <g transform="translate(700 1060) rotate(-18)">
          <path d="M-70 340 Q-80 140 -50 50 L70 50 Q90 170 80 340 Z" fill={KULIT} stroke={INK} strokeWidth="8" />
          {[-40, -14, 12, 38].map((x, i) => {
            const l = i === 1 || i === 2 ? 40 : 0;
            return <g key={i}>
              <path d={`M${x} 54 L${x - 3 + i} ${-90 - l}`} stroke={KULIT} strokeWidth="22" strokeLinecap="round" />
              <path d={`M${x - 3 + i} ${-90 - l} L${x + i * 3} ${-200 - l}`} stroke="#060606" strokeWidth="13" strokeLinecap="round" />
            </g>;
          })}
        </g>
        <path d="M180 1400 Q250 1120 540 1100 Q700 1104 760 1150 L700 1400 Z" fill={GAUN_D} stroke={INK} strokeWidth="10" />
      </svg>
    );
  }
  return (
    <svg width={460} height={1260} viewBox="0 0 460 1260">
      <defs><radialGradient id="kn-eye2" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stopColor="#ff2a1a" /><stop offset="1" stopColor="#ff2a1a" stopOpacity="0" /></radialGradient></defs>
      <ellipse cx="230" cy="1245" rx="150" ry="14" fill="#000" opacity="0.45" />
      <g transform={`translate(0 ${Math.sin(f / 20) * 6 - 20})`}>
        <path d="M118 200 Q66 620 104 1040 L356 1040 Q394 620 342 200 Z" fill={RAMBUT} stroke={HL} strokeWidth="5" />
        <path d="M148 330 Q96 720 62 1230 Q120 1210 160 1236 Q200 1210 240 1238 Q290 1210 330 1236 Q370 1214 398 1230 Q364 720 312 330 Q230 300 148 330 Z" fill={GAUN} stroke={INK} strokeWidth="9" />
        <path d="M180 400 Q160 820 150 1224 M280 400 Q302 820 312 1224 M230 420 V1230" stroke={GAUN_D} strokeWidth="12" fill="none" />
        {[[200, 720], [300, 980], [140, 1100], [260, 560]].map(([x, y], i) => <ellipse key={i} cx={x} cy={y} rx="32" ry="18" fill="#8a7e60" opacity="0.55" />)}
        <path d="M150 360 Q108 520 118 720" stroke={GAUN} strokeWidth="46" fill="none" strokeLinecap="round" />
        <path d="M310 360 Q352 520 342 720" stroke={GAUN} strokeWidth="46" fill="none" strokeLinecap="round" />
        <path d="M150 360 Q108 520 118 720 M310 360 Q352 520 342 720" stroke={INK} strokeWidth="56" fill="none" strokeLinecap="round" opacity="0.15" />
        {[104, 116, 128, 140].map((x, i) => <path key={x} d={`M${x} 728 l${-4 + i * 3} ${60 + (i % 2) * 14}`} stroke="#050505" strokeWidth="7" strokeLinecap="round" />)}
        {[322, 334, 346, 358].map((x, i) => <path key={x} d={`M${x} 728 l${-4 + i * 3} ${60 + (i % 2) * 14}`} stroke="#050505" strokeWidth="7" strokeLinecap="round" />)}
        <ellipse cx="230" cy="230" rx="78" ry="96" fill={KULIT} stroke={INK} strokeWidth="9" />
        <ellipse cx="200" cy="236" rx="20" ry="13" fill="#2a2226" /><ellipse cx="262" cy="236" rx="20" ry="13" fill="#2a2226" />
        <circle cx="200" cy="237" r="28" fill="url(#kn-eye2)" opacity={glow} /><circle cx="262" cy="237" r="28" fill="url(#kn-eye2)" opacity={glow} />
        <circle cx="200" cy="237" r="6" fill="#ff3a22" /><circle cx="262" cy="237" r="6" fill="#ff3a22" />
        <path d="M210 292 Q230 284 250 292" stroke="#240a0e" strokeWidth="7" fill="none" />
        <path d="M150 220 Q160 108 230 118 Q300 108 310 220 Q290 158 246 158 Q236 262 220 430 Q200 302 190 168 Q166 190 150 262 Z" fill={RAMBUT} stroke={HL} strokeWidth="4" />
        <path d="M150 180 Q118 420 160 660 M310 180 Q344 420 300 660" stroke={RAMBUT} strokeWidth="26" fill="none" />
      </g>
    </svg>
  );
};
export default Kuntilanak;
