import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#0c0a0a';
const KAFAN = '#d6d0bc', KAFAN_D = '#9a9280', WAJAH = '#8e8c88';

// Pocong: jasad terbungkus kain kafan putih kusam bernoda, tiga ikatan (atas kepala dengan jumbai, leher, kaki),
// wajah pucat abu-abu dengan rongga mata hitam pekat, berdiri kaku.
// pose: berdiri | balik_tiang (setengah tertutup tiang beton) | wajah (close-up) | ikatan (hanya ikatan atas kepala di balik pagar)
const Ikat: React.FC<{y: number; w: number; cx: number}> = ({y, w, cx}) => (
  <g>
    <rect x={cx - w / 2} y={y - 12} width={w} height="24" rx="10" fill={KAFAN_D} stroke={INK} strokeWidth="7" />
    <path d={`M${cx - 10} ${y} l-20 40 M${cx + 10} ${y} l18 44`} stroke={KAFAN_D} strokeWidth="12" strokeLinecap="round" />
  </g>
);
const Jumbai: React.FC<{cx: number; y: number; s?: number}> = ({cx, y, s = 1}) => (
  <g transform={`translate(${cx} ${y}) scale(${s})`}>
    <path d="M-40 40 Q-50 -20 -10 -60 Q0 -90 10 -60 Q50 -20 40 40 Z" fill={KAFAN} stroke={INK} strokeWidth="8" />
    <rect x="-48" y="28" width="96" height="28" rx="12" fill={KAFAN_D} stroke={INK} strokeWidth="7" />
  </g>
);

const Pocong: React.FC<AssetProps> = ({frame: f, pose}) => {
  const p = pose ?? 'berdiri';
  const bob = Math.sin(f / 18) * 5;
  if (p === 'wajah') {
    return (
      <svg width={1080} height={1400} viewBox="0 0 1080 1400">
        <path d="M200 1400 Q150 700 260 380 Q360 150 540 140 Q720 150 820 380 Q930 700 880 1400 Z" fill={KAFAN} stroke={INK} strokeWidth="12" />
        {[[300, 700], [760, 900], [420, 1200]].map(([x, y], i) => <ellipse key={i} cx={x} cy={y} rx="60" ry="30" fill="#8a7a5a" opacity="0.5" />)}
        <path d="M260 500 Q300 900 280 1400 M820 500 Q780 900 800 1400" stroke={KAFAN_D} strokeWidth="20" fill="none" />
        {/* lubang wajah */}
        <path d="M360 560 Q360 330 540 320 Q720 330 720 560 Q720 820 540 880 Q360 820 360 560 Z" fill={KAFAN_D} />
        <path d="M385 565 Q385 360 540 350 Q695 360 695 565 Q695 800 540 852 Q385 800 385 565 Z" fill={WAJAH} stroke={INK} strokeWidth="9" />
        <ellipse cx="470" cy="560" rx="58" ry="70" fill="#050506" />
        <ellipse cx="610" cy="560" rx="58" ry="70" fill="#050506" />
        <circle cx="478" cy="566" r="6" fill="#cfd6d0" opacity={0.6 + 0.3 * Math.sin(f / 5)} /><circle cx="602" cy="566" r="6" fill="#cfd6d0" opacity={0.6 + 0.3 * Math.sin(f / 5)} />
        <path d="M540 610 L525 690 H555 Z" fill="#3a3836" />
        <path d="M480 760 Q540 740 600 760 Q570 800 540 802 Q510 800 480 760 Z" fill="#1a1414" />
        <path d="M410 470 Q470 430 510 470 M570 470 Q610 430 670 470" stroke="#5a5856" strokeWidth="10" fill="none" />
        {/* ikatan kepala & leher */}
        <Jumbai cx={540} y={120} s={2} />
        <rect x="300" y="960" width="480" height="60" rx="24" fill={KAFAN_D} stroke={INK} strokeWidth="10" />
        <path d="M520 1000 l-40 110 M560 1000 l40 120" stroke={KAFAN_D} strokeWidth="26" strokeLinecap="round" />
        <rect width="1080" height="1400" fill="#c8b060" opacity="0.06" />
      </svg>
    );
  }
  if (p === 'ikatan') {
    return (
      <svg width={700} height={560} viewBox="0 0 700 560">
        <g transform={`translate(0 ${Math.max(0, 60 - f * 1.5)})`} opacity="0.85">
          <path d="M220 560 Q220 330 350 300 Q480 330 480 560 Z" fill={KAFAN} stroke={INK} strokeWidth="9" />
          <Jumbai cx={350} y={260} s={1.6} />
        </g>
        {/* jeruji pagar di depan */}
        {[70, 210, 350, 490, 630].map((x) => <rect key={x} x={x - 16} y="0" width="32" height="560" fill="#4a1a14" stroke={INK} strokeWidth="7" />)}
        <rect x="0" y="380" width="700" height="34" fill="#7a2e22" stroke={INK} strokeWidth="7" />
      </svg>
    );
  }
  const behind = p === 'balik_tiang';
  return (
    <svg width={400} height={1200} viewBox="0 0 400 1200">
      <g transform={`translate(0 ${bob})`}>
        <path d="M120 230 Q90 300 100 700 Q100 1000 130 1150 H290 Q320 1000 320 700 Q330 300 300 230 Q210 170 120 230 Z" fill={KAFAN} stroke={INK} strokeWidth="9" />
        <path d="M150 300 Q140 700 160 1140 M270 300 Q280 700 260 1140" stroke={KAFAN_D} strokeWidth="12" fill="none" />
        {[[180, 600], [260, 850], [170, 1000]].map(([x, y], i) => <ellipse key={i} cx={x} cy={y} rx="30" ry="16" fill="#8a7a5a" opacity="0.5" />)}
        <path d="M150 210 Q150 110 210 105 Q270 110 270 210 Q270 290 210 305 Q150 290 150 210 Z" fill={WAJAH} stroke={INK} strokeWidth="8" />
        <ellipse cx="188" cy="205" rx="18" ry="24" fill="#050506" /><ellipse cx="232" cy="205" rx="18" ry="24" fill="#050506" />
        <path d="M195 265 Q210 258 225 265" stroke="#1a1414" strokeWidth="6" fill="none" />
        <path d="M130 200 Q130 80 210 70 Q290 80 290 200 Q280 120 210 112 Q140 120 130 200 Z" fill={KAFAN} stroke={INK} strokeWidth="6" />
        <Jumbai cx={210} y={50} />
        <Ikat y={330} w={190} cx={210} />
        <Ikat y={1080} w={170} cx={210} />
      </g>
      {behind && <rect x="0" y="0" width="110" height="1200" fill="#3e3a36" stroke={INK} strokeWidth="10" />}
    </svg>
  );
};
export default Pocong;
