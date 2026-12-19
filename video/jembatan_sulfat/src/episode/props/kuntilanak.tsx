import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#0c0a0a';
const GAUN = '#d8d2c0', GAUN_D = '#9e9684', KULIT = '#c9c6bc', RAMBUT = '#050405';

// Kuntilanak: hantu perempuan bergaun putih panjang kusam bernoda, rambut hitam sangat panjang terurai menutup
// sebagian wajah pucat, mata merah menyala, kuku hitam panjang. Melayang kaku tanpa terlihat kaki.
// pose: berdiri (default) | balik_pagar (setengah badan di tepi air, terhalang jeruji besi) | wajah (close-up) | ujung_gaun (ujung gaun di balik tiang)
const Kuntilanak: React.FC<AssetProps> = ({frame: f, pose}) => {
  const p = pose ?? 'berdiri';
  const glow = 0.7 + 0.3 * Math.sin(f / 6);
  const sway = Math.sin(f / 35) * 6;
  if (p === 'wajah') {
    return (
      <svg width={1080} height={1300} viewBox="0 0 1080 1300">
        <defs>
          <radialGradient id="kt-eye" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stopColor="#ff2a1a" /><stop offset="1" stopColor="#ff2a1a" stopOpacity="0" /></radialGradient>
        </defs>
        {/* rambut belakang */}
        <path d="M120 1300 Q60 700 200 300 Q330 40 540 40 Q750 40 880 300 Q1020 700 960 1300 Z" fill={RAMBUT} stroke="#3a3640" strokeWidth="8" />
        {[180, 240, 300, 780, 840, 900].map((x, i) => <path key={x} d={`M${x + (x < 540 ? 60 : -60)} 200 Q${x + sway} 700 ${x + (i % 2 ? 20 : -20)} 1300`} stroke="#2c2a32" strokeWidth="7" fill="none" />)}
        {/* wajah */}
        <path d="M300 520 Q300 230 540 210 Q780 230 780 520 Q780 860 540 980 Q300 860 300 520 Z" fill={KULIT} stroke={INK} strokeWidth="10" />
        <path d="M330 620 Q360 800 470 900 M750 620 Q720 800 610 900" stroke="#9a978e" strokeWidth="16" fill="none" opacity="0.7" />
        {/* rongga & mata merah */}
        <ellipse cx="440" cy="540" rx="80" ry="55" fill="#3a3236" />
        <ellipse cx="640" cy="540" rx="80" ry="55" fill="#3a3236" />
        <circle cx="440" cy="545" r="70" fill="url(#kt-eye)" opacity={glow} />
        <circle cx="640" cy="545" r="70" fill="url(#kt-eye)" opacity={glow} />
        <circle cx="440" cy="545" r="20" fill="#ff3a22" /><circle cx="640" cy="545" r="20" fill="#ff3a22" />
        <circle cx="440" cy="545" r="7" fill="#1a0000" /><circle cx="640" cy="545" r="7" fill="#1a0000" />
        {/* hidung & mulut sedikit terbuka */}
        <path d="M540 580 L520 690 Q540 700 560 690" stroke={INK} strokeWidth="8" fill="none" />
        <path d="M470 790 Q540 760 610 790 Q580 850 540 852 Q500 850 470 790 Z" fill="#2a0c10" stroke={INK} strokeWidth="7" />
        {/* helai rambut menutup sebagian wajah */}
        <path d="M540 60 Q420 200 380 420 Q350 650 400 980 Q300 900 260 700 Q230 400 360 150 Z" fill={RAMBUT} stroke="#3a3640" strokeWidth="6" />
        <path d="M560 60 Q700 260 720 470 Q730 560 700 640 Q770 520 760 360 Q720 160 560 60 Z" fill={RAMBUT} stroke="#3a3640" strokeWidth="6" />
        {/* gaun di leher */}
        <path d="M200 1300 Q260 1060 540 1040 Q820 1060 880 1300 Z" fill={GAUN_D} stroke={INK} strokeWidth="10" />
        {/* tangan dengan kuku hitam panjang */}
        <g transform="translate(830 1010) rotate(-12)">
          <path d="M-60 300 Q-70 120 -40 40 L60 40 Q80 150 70 300 Z" fill={KULIT} stroke={INK} strokeWidth="8" />
          {[-34, -10, 14, 38].map((x, i) => (
            <g key={i}>
              <path d={`M${x} 44 L${x - 4 + i} ${-80 - (i === 1 || i === 2 ? 30 : 0)}`} stroke={KULIT} strokeWidth="20" strokeLinecap="round" />
              <path d={`M${x - 4 + i} ${-80 - (i === 1 || i === 2 ? 30 : 0)} L${x - 2 + i * 2} ${-170 - (i === 1 || i === 2 ? 30 : 0)}`} stroke="#0a0a0a" strokeWidth="12" strokeLinecap="round" />
            </g>
          ))}
        </g>
      </svg>
    );
  }
  if (p === 'ujung_gaun') {
    return (
      <svg width={500} height={1100} viewBox="0 0 500 1100">
        <g transform={`translate(${sway * 2} 0)`}>
          <path d="M90 0 Q140 500 120 980 Q200 1040 300 990 Q350 1030 420 990 Q380 500 330 0 Z" fill={GAUN} stroke={INK} strokeWidth="9" opacity="0.92" />
          <path d="M150 300 Q170 700 160 980 M260 200 Q280 600 270 990" stroke={GAUN_D} strokeWidth="14" fill="none" />
          {[[200, 600], [300, 850], [160, 900]].map(([x, y], i) => <ellipse key={i} cx={x} cy={y} rx="30" ry="18" fill="#8a7a5a" opacity="0.6" />)}
          <path d="M120 980 L140 1060 M220 1010 L230 1080 M330 1000 L320 1070" stroke={GAUN_D} strokeWidth="10" strokeLinecap="round" />
        </g>
        {/* tiang beton menutup sebagian */}
        <rect x="0" y="0" width="100" height="1100" fill="#3e3a36" stroke={INK} strokeWidth="10" />
        <rect width="500" height="1100" fill="#000" opacity="0.25" />
      </svg>
    );
  }
  const half = p === 'balik_pagar';
  return (
    <svg width={460} height={1200} viewBox="0 0 460 1200">
      <defs><radialGradient id="kt-eye2" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stopColor="#ff2a1a" /><stop offset="1" stopColor="#ff2a1a" stopOpacity="0" /></radialGradient></defs>
      <g transform={`translate(0 ${Math.sin(f / 20) * 6})`}>
        {/* rambut panjang belakang */}
        <path d="M120 200 Q70 600 110 1000 L350 1000 Q390 600 340 200 Z" fill={RAMBUT} />
        {/* gaun */}
        <path d="M150 330 Q100 700 70 1180 H390 Q360 700 310 330 Q230 300 150 330 Z" fill={GAUN} stroke={INK} strokeWidth="9" />
        <path d="M180 400 Q160 800 150 1180 M280 400 Q300 800 310 1180" stroke={GAUN_D} strokeWidth="14" fill="none" />
        {[[200, 700], [300, 950], [140, 1050]].map(([x, y], i) => <ellipse key={i} cx={x} cy={y} rx="34" ry="20" fill="#8a7a5a" opacity="0.55" />)}
        {/* lengan menjuntai + kuku */}
        <path d="M150 360 Q110 520 120 700" stroke={GAUN} strokeWidth="44" fill="none" strokeLinecap="round" />
        <path d="M310 360 Q350 520 340 700" stroke={GAUN} strokeWidth="44" fill="none" strokeLinecap="round" />
        <path d="M110 700 l-6 60 M122 704 l0 66 M134 700 l6 58 M330 700 l-6 60 M342 704 l0 66 M354 700 l6 58" stroke="#0a0a0a" strokeWidth="7" strokeLinecap="round" />
        {/* kepala pucat menunduk */}
        <ellipse cx="230" cy="230" rx="78" ry="96" fill={KULIT} stroke={INK} strokeWidth="9" />
        <ellipse cx="200" cy="235" rx="20" ry="13" fill="#2a2226" /><ellipse cx="262" cy="235" rx="20" ry="13" fill="#2a2226" />
        <circle cx="200" cy="236" r="26" fill="url(#kt-eye2)" opacity={glow} /><circle cx="262" cy="236" r="26" fill="url(#kt-eye2)" opacity={glow} />
        <circle cx="200" cy="236" r="6" fill="#ff3a22" /><circle cx="262" cy="236" r="6" fill="#ff3a22" />
        <path d="M212 290 Q230 282 250 290" stroke="#2a0c10" strokeWidth="7" fill="none" />
        {/* rambut menutup sebagian wajah */}
        <path d="M150 220 Q160 110 230 120 Q300 110 310 220 Q290 160 245 160 Q235 260 220 420 Q200 300 190 170 Q165 190 150 260 Z" fill={RAMBUT} />
        <path d="M150 180 Q120 400 160 640 M310 180 Q340 400 300 640" stroke={RAMBUT} strokeWidth="26" fill="none" />
      </g>
      {half && (
        <g>
          {/* air menutup bawah */}
          <rect x="0" y="760" width="460" height="440" fill="#05070c" />
          <path d="M20 770 h140 M240 790 h180" stroke="#e8c060" strokeWidth="5" opacity="0.3" />
          {/* jeruji pagar di depan */}
          {[30, 130, 230, 330, 430].map((x) => <rect key={x} x={x - 14} y="0" width="28" height="1200" fill="#4a1a14" stroke={INK} strokeWidth="6" />)}
          <rect x="0" y="120" width="460" height="30" fill="#7a2e22" stroke={INK} strokeWidth="6" />
        </g>
      )}
    </svg>
  );
};
export default Kuntilanak;
