import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#060606';
const GAUN = '#d6d2c4', GAUN_D = '#9a9482', KULIT = '#cfcabc', RAMBUT = '#050404', HL = '#6a5e50';

// Kuntilanak di dalam lift tua: gaun putih panjang kusam bernoda cokelat, rambut hitam lebat terurai sampai pinggang
// menutupi separuh wajah, kulit pucat kekuningan, mata merah menyala, kuku hitam panjang. Berdiri kaku menghadap kamera.
// pose: berdiri (default) | wajah (close-up wajah tanpa tangan) | tangan (dua tangan berkuku hitam mencengkeram teralis)
const Tangan: React.FC<{x: number; y: number; flip?: boolean}> = ({x, y, flip}) => (
  <g transform={`translate(${x} ${y}) scale(${flip ? -1 : 1} 1)`}>
    <path d="M-30 260 Q-40 120 -10 40 L60 40 Q80 140 60 260 Z" fill={KULIT} stroke={INK} strokeWidth="7" />
    {[0, 1, 2, 3].map((i) => <g key={i}>
      <path d={`M-14 ${40 + i * 0} Q${-60 - i * 6} ${-10 + i * 30} -40 ${10 + i * 34}`} fill="none" stroke={KULIT} strokeWidth="20" strokeLinecap="round" />
      <path d={`M-40 ${10 + i * 34} L${-110 - i * 6} ${40 + i * 40}`} stroke="#050505" strokeWidth="11" strokeLinecap="round" />
    </g>)}
  </g>
);
const Kuntilanak: React.FC<AssetProps> = ({frame: f, pose}) => {
  const glow = 0.65 + 0.35 * Math.sin(f / 6);
  const sw = Math.sin(f / 30) * 5;
  if (pose === 'tangan') return (
    <svg width={1080} height={700} viewBox="0 0 1080 700">
      <Tangan x={250} y={300} /><Tangan x={830} y={330} flip />
    </svg>
  );
  if (pose === 'wajah') return (
    <svg width={1080} height={1500} viewBox="0 0 1080 1500">
      <defs><radialGradient id="kl-e" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stopColor="#ff2a1a" /><stop offset="1" stopColor="#ff2a1a" stopOpacity="0" /></radialGradient></defs>
      <path d="M140 1500 Q70 800 230 360 Q370 110 540 110 Q710 110 850 360 Q1010 800 940 1500 Z" fill={RAMBUT} stroke={HL} strokeWidth="8" />
      {[200, 270, 340, 740, 810, 880].map((x, i) => <path key={x} d={`M${x < 540 ? x + 70 : x - 70} 340 Q${x + sw} 900 ${x + (i % 2 ? 24 : -24)} 1500`} stroke={HL} strokeWidth="6" fill="none" opacity="0.8" />)}
      <path d="M340 640 Q340 360 540 340 Q740 360 740 640 Q740 950 540 1050 Q340 950 340 640 Z" fill={KULIT} stroke={INK} strokeWidth="10" />
      <path d="M370 760 Q400 910 480 990 M710 760 Q680 910 600 990" stroke="#948e7e" strokeWidth="16" fill="none" opacity="0.7" />
      <ellipse cx="460" cy="660" rx="74" ry="50" fill="#2a2420" /><ellipse cx="625" cy="660" rx="74" ry="50" fill="#2a2420" />
      <circle cx="460" cy="664" r="66" fill="url(#kl-e)" opacity={glow} /><circle cx="625" cy="664" r="66" fill="url(#kl-e)" opacity={glow} />
      <circle cx="460" cy="664" r="18" fill="#ff3a22" /><circle cx="625" cy="664" r="18" fill="#ff3a22" />
      <circle cx="460" cy="664" r="6" fill="#100" /><circle cx="625" cy="664" r="6" fill="#100" />
      <path d="M543 700 L527 790 Q543 800 559 790" stroke={INK} strokeWidth="8" fill="none" />
      <path d="M488 890 Q543 870 598 890 Q574 936 543 940 Q512 936 488 890 Z" fill="#1e080c" stroke={INK} strokeWidth="7" />
      {/* rambut menutup separuh wajah kanan */}
      <path d="M560 130 Q690 280 720 520 Q740 760 690 1060 Q800 960 830 740 Q850 420 700 200 Z" fill={RAMBUT} stroke={HL} strokeWidth="6" />
      <path d="M520 140 Q430 260 400 420 Q430 330 520 290 Z" fill={RAMBUT} />
      <path d="M300 1500 Q370 1180 540 1150 Q720 1160 790 1500 Z" fill={GAUN_D} stroke={INK} strokeWidth="10" />
    </svg>
  );
  return (
    <svg width={480} height={1220} viewBox="0 0 480 1220">
      <defs><radialGradient id="kl-e2" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stopColor="#ff2a1a" /><stop offset="1" stopColor="#ff2a1a" stopOpacity="0" /></radialGradient></defs>
      <ellipse cx="240" cy="1208" rx="150" ry="12" fill="#000" opacity="0.5" />
      <path d="M130 190 Q76 580 112 900 L368 900 Q404 580 350 190 Z" fill={RAMBUT} stroke={HL} strokeWidth="5" />
      <path d="M160 320 Q110 700 80 1205 Q130 1190 170 1208 Q210 1188 250 1210 Q300 1188 340 1208 Q380 1192 400 1205 Q370 700 320 320 Q240 290 160 320 Z" fill={GAUN} stroke={INK} strokeWidth="9" />
      <path d="M200 380 Q180 780 170 1200 M290 380 Q310 780 320 1200" stroke={GAUN_D} strokeWidth="12" fill="none" />
      {[[220, 640], [300, 900], [160, 1040], [280, 500]].map(([x, y], i) => <ellipse key={i} cx={x} cy={y} rx="34" ry="18" fill="#7a6a48" opacity="0.55" />)}
      <path d="M162 350 Q122 520 132 720" stroke={GAUN} strokeWidth="44" fill="none" strokeLinecap="round" />
      <path d="M318 350 Q358 520 348 720" stroke={GAUN} strokeWidth="44" fill="none" strokeLinecap="round" />
      {[118, 130, 142, 154].map((x, i) => <path key={x} d={`M${x} 730 l${-3 + i * 2} ${62 + (i % 2) * 14}`} stroke="#050505" strokeWidth="7" strokeLinecap="round" />)}
      {[326, 338, 350, 362].map((x, i) => <path key={x} d={`M${x} 730 l${-3 + i * 2} ${62 + (i % 2) * 14}`} stroke="#050505" strokeWidth="7" strokeLinecap="round" />)}
      <ellipse cx="240" cy="220" rx="76" ry="94" fill={KULIT} stroke={INK} strokeWidth="9" />
      <ellipse cx="212" cy="226" rx="19" ry="12" fill="#2a2420" /><ellipse cx="270" cy="226" rx="19" ry="12" fill="#2a2420" />
      <circle cx="212" cy="227" r="28" fill="url(#kl-e2)" opacity={glow} /><circle cx="270" cy="227" r="28" fill="url(#kl-e2)" opacity={glow} />
      <circle cx="212" cy="227" r="6" fill="#ff3a22" /><circle cx="270" cy="227" r="6" fill="#ff3a22" />
      <path d="M224 280 Q240 274 256 280" stroke="#1e080c" strokeWidth="7" fill="none" />
      <path d="M240 128 Q300 170 312 270 Q318 360 300 460 Q350 360 340 230 Q320 140 240 128 Z" fill={RAMBUT} stroke={HL} strokeWidth="4" />
      <path d="M240 128 Q180 150 168 230 Q190 170 240 160 Z" fill={RAMBUT} />
      <path d="M164 170 Q128 420 170 660 M316 170 Q352 420 310 660" stroke={RAMBUT} strokeWidth="26" fill="none" />
    </svg>
  );
};
export default Kuntilanak;
