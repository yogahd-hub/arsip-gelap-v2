import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#050707';
const GAUN = '#dcd8ca', GAUN_D = '#a09a88', KULIT = '#ccd0c8', RAMBUT = '#040505', HL = '#2e3a40';

// Kuntilanak: perempuan bergaun putih panjang kusam bernoda lumut, rambut hitam lurus sangat panjang belah tengah
// menutupi sebagian wajah, kulit pucat kebiruan, mata merah menyala, kuku hitam panjang. Melayang: ujung gaun memudar transparan.
// pose: melayang (default, setengah badan melayang) | wajah (close-up wajah + tangan berkuku hitam)
const Kuntilanak: React.FC<AssetProps> = ({frame: f, pose}) => {
  const glow = 0.65 + 0.35 * Math.sin(f / 6);
  const sw = Math.sin(f / 28) * 6;
  if (pose === 'wajah') {
    return (
      <svg width={1080} height={1400} viewBox="0 0 1080 1400">
        <defs><radialGradient id="kt-e" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stopColor="#ff2a1a" /><stop offset="1" stopColor="#ff2a1a" stopOpacity="0" /></radialGradient></defs>
        <g transform="rotate(-6 540 700)">
          <path d="M120 1400 Q60 700 220 320 Q360 90 540 90 Q720 90 860 320 Q1020 700 960 1400 Z" fill={RAMBUT} stroke={HL} strokeWidth="8" />
          {[180, 250, 320, 760, 830, 900].map((x, i) => <path key={x} d={`M${x < 540 ? x + 80 : x - 80} 300 Q${x + sw} 850 ${x + (i % 2 ? 26 : -26)} 1400`} stroke={HL} strokeWidth="6" fill="none" opacity="0.8" />)}
          <path d="M330 580 Q330 300 540 285 Q750 300 750 580 Q750 900 540 1000 Q330 900 330 580 Z" fill={KULIT} stroke={INK} strokeWidth="10" />
          <path d="M360 700 Q390 860 480 940 M720 700 Q690 860 600 940" stroke="#8c9690" strokeWidth="16" fill="none" opacity="0.7" />
          <ellipse cx="455" cy="600" rx="76" ry="50" fill="#26222a" /><ellipse cx="625" cy="600" rx="76" ry="50" fill="#26222a" />
          <circle cx="455" cy="604" r="68" fill="url(#kt-e)" opacity={glow} /><circle cx="625" cy="604" r="68" fill="url(#kt-e)" opacity={glow} />
          <circle cx="455" cy="604" r="18" fill="#ff3a22" /><circle cx="625" cy="604" r="18" fill="#ff3a22" />
          <circle cx="455" cy="604" r="6" fill="#100" /><circle cx="625" cy="604" r="6" fill="#100" />
          <path d="M540 640 L524 730 Q540 740 556 730" stroke={INK} strokeWidth="8" fill="none" />
          <path d="M480 832 Q540 812 600 832 Q574 884 540 888 Q506 884 480 832 Z" fill="#1e080c" stroke={INK} strokeWidth="7" />
          {/* belahan rambut tengah menutup sebagian wajah */}
          <path d="M540 110 Q470 260 440 470 Q420 660 470 1000 Q360 930 330 720 Q300 430 420 200 Z" fill={RAMBUT} stroke={HL} strokeWidth="6" />
          <path d="M560 110 Q640 260 660 420 Q672 500 650 560 Q720 470 712 340 Q680 190 560 110 Z" fill={RAMBUT} stroke={HL} strokeWidth="6" />
        </g>
        <g transform="translate(300 1080) rotate(14)">
          <path d="M-70 340 Q-80 140 -50 50 L70 50 Q90 170 80 340 Z" fill={KULIT} stroke={INK} strokeWidth="8" />
          {[-40, -14, 12, 38].map((x, i) => { const l = i === 1 || i === 2 ? 40 : 0; return <g key={i}><path d={`M${x} 54 L${x + 3 - i} ${-90 - l}`} stroke={KULIT} strokeWidth="22" strokeLinecap="round" /><path d={`M${x + 3 - i} ${-90 - l} L${x - i * 3} ${-205 - l}`} stroke="#050505" strokeWidth="13" strokeLinecap="round" /></g>; })}
        </g>
        <path d="M360 1400 Q420 1140 600 1120 Q820 1130 900 1400 Z" fill={GAUN_D} stroke={INK} strokeWidth="10" />
      </svg>
    );
  }
  return (
    <svg width={480} height={940} viewBox="0 0 480 940">
      <defs>
        <radialGradient id="kt-e2" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stopColor="#ff2a1a" /><stop offset="1" stopColor="#ff2a1a" stopOpacity="0" /></radialGradient>
        <linearGradient id="kt-fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0.55" stopColor={GAUN} stopOpacity="1" /><stop offset="1" stopColor={GAUN} stopOpacity="0" /></linearGradient>
      </defs>
      <g transform={`translate(0 ${Math.sin(f / 18) * 12})`}>
        <path d="M130 170 Q80 520 120 820 L360 820 Q400 520 350 170 Z" fill={RAMBUT} stroke={HL} strokeWidth="5" />
        <path d="M160 300 Q110 600 90 940 H390 Q370 600 320 300 Q240 270 160 300 Z" fill="url(#kt-fade)" stroke={INK} strokeWidth="8" strokeOpacity="0.6" />
        <path d="M200 360 Q180 640 170 900 M280 360 Q300 640 310 900" stroke={GAUN_D} strokeWidth="12" fill="none" opacity="0.7" />
        {[[210, 560], [290, 700], [190, 760]].map(([x, y], i) => <ellipse key={i} cx={x} cy={y} rx="30" ry="16" fill="#6a7a4a" opacity="0.5" />)}
        <path d="M165 330 Q110 460 100 600" stroke={GAUN} strokeWidth="42" fill="none" strokeLinecap="round" />
        <path d="M315 330 Q370 460 380 600" stroke={GAUN} strokeWidth="42" fill="none" strokeLinecap="round" />
        {[88, 100, 112, 124].map((x, i) => <path key={x} d={`M${x} 606 l${-3 + i * 2} ${62 + (i % 2) * 14}`} stroke="#040404" strokeWidth="7" strokeLinecap="round" />)}
        {[356, 368, 380, 392].map((x, i) => <path key={x} d={`M${x} 606 l${-3 + i * 2} ${62 + (i % 2) * 14}`} stroke="#040404" strokeWidth="7" strokeLinecap="round" />)}
        <g transform="rotate(-8 240 200)">
          <ellipse cx="240" cy="200" rx="76" ry="94" fill={KULIT} stroke={INK} strokeWidth="9" />
          <ellipse cx="212" cy="206" rx="19" ry="12" fill="#262226" /><ellipse cx="270" cy="206" rx="19" ry="12" fill="#262226" />
          <circle cx="212" cy="207" r="28" fill="url(#kt-e2)" opacity={glow} /><circle cx="270" cy="207" r="28" fill="url(#kt-e2)" opacity={glow} />
          <circle cx="212" cy="207" r="6" fill="#ff3a22" /><circle cx="270" cy="207" r="6" fill="#ff3a22" />
          <path d="M224 258 Q240 266 256 258" stroke="#1e080c" strokeWidth="7" fill="none" />
          <path d="M240 108 Q196 160 190 260 Q188 330 206 420 Q160 330 164 200 Q176 110 240 108 Z" fill={RAMBUT} stroke={HL} strokeWidth="4" />
          <path d="M240 108 Q290 140 300 220 Q300 160 268 120 Z" fill={RAMBUT} />
        </g>
        <path d="M160 150 Q130 400 170 640 M320 150 Q352 400 312 640" stroke={RAMBUT} strokeWidth="24" fill="none" />
      </g>
    </svg>
  );
};
export default Kuntilanak;
