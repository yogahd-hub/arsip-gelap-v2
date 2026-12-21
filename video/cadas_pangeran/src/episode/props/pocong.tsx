import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#050505';
const KAFAN = '#dad4c2', KAFAN_D = '#a09884', WAJAH = '#8e8e8a';

// Pocong di tepi jurang berkabut: kafan putih kusam bernoda tanah merah, tiga ikatan (kepala berjumbai tinggi, leher, kaki),
// wajah abu pucat sedikit memar, rongga mata hitam besar, mulut terbuka sedikit. pose: berdiri (default) | wajah
const Pocong: React.FC<AssetProps> = ({frame: f, pose}) => {
  const sway = Math.sin(f / 35) * 2;
  if (pose === 'wajah') return (
    <svg width={1080} height={1500} viewBox="0 0 1080 1500">
      <path d="M170 1500 Q130 760 250 420 Q350 190 540 180 Q730 190 830 420 Q950 760 910 1500 Z" fill={KAFAN} stroke={INK} strokeWidth="12" />
      {[[300, 800], [780, 1000], [480, 1320], [720, 560]].map(([x, y], i) => <ellipse key={i} cx={x} cy={y} rx="64" ry="30" fill="#8a5a3a" opacity="0.45" />)}
      <path d="M270 560 Q310 960 290 1500 M810 560 Q770 960 790 1500" stroke={KAFAN_D} strokeWidth="20" fill="none" />
      <path d="M375 610 Q375 380 540 368 Q705 380 705 610 Q705 860 540 920 Q375 860 375 610 Z" fill={KAFAN_D} />
      <path d="M400 615 Q400 405 540 396 Q680 405 680 615 Q680 840 540 892 Q400 840 400 615 Z" fill={WAJAH} stroke={INK} strokeWidth="9" />
      <ellipse cx="478" cy="606" rx="64" ry="80" fill="#020202" /><ellipse cx="602" cy="606" rx="64" ry="80" fill="#020202" />
      <ellipse cx="478" cy="690" rx="50" ry="16" fill="#5a4a5a" opacity="0.6" /><ellipse cx="602" cy="690" rx="50" ry="16" fill="#5a4a5a" opacity="0.6" />
      <circle cx="486" cy="612" r="6" fill="#d0d4d0" opacity={0.5 + 0.4 * Math.sin(f / 5)} /><circle cx="594" cy="612" r="6" fill="#d0d4d0" opacity={0.5 + 0.4 * Math.sin(f / 5)} />
      <path d="M540 660 L524 740 H556 Z" fill="#3a3836" />
      <ellipse cx="540" cy="810" rx="46" ry="30" fill="#0c0808" stroke={INK} strokeWidth="6" />
      <g transform="translate(540 160) scale(2.2)">
        <path d="M-36 40 Q-48 -30 -8 -70 Q0 -96 8 -70 Q48 -30 36 40 Z" fill={KAFAN} stroke={INK} strokeWidth="6" />
        <rect x="-46" y="28" width="92" height="24" rx="11" fill={KAFAN_D} stroke={INK} strokeWidth="5" />
      </g>
      <rect x="320" y="1000" width="440" height="58" rx="24" fill={KAFAN_D} stroke={INK} strokeWidth="10" />
      <path d="M520 1040 l-40 110 M560 1040 l40 120" stroke={KAFAN_D} strokeWidth="26" strokeLinecap="round" />
    </svg>
  );
  return (
    <svg width={400} height={1240} viewBox="0 0 400 1240">
      <ellipse cx="200" cy="1225" rx="120" ry="12" fill="#000" opacity="0.5" />
      <g transform={`rotate(${sway} 200 1200)`}>
        <path d="M112 240 Q82 320 92 720 Q92 1030 122 1200 H278 Q308 1030 308 720 Q318 320 288 240 Q200 180 112 240 Z" fill={KAFAN} stroke={INK} strokeWidth="9" />
        <path d="M142 310 Q132 720 152 1190 M258 310 Q268 720 248 1190" stroke={KAFAN_D} strokeWidth="12" fill="none" />
        {[[170, 620], [250, 880], [160, 1040], [230, 460]].map(([x, y], i) => <ellipse key={i} cx={x} cy={y} rx="30" ry="16" fill="#8a5a3a" opacity="0.45" />)}
        <path d="M142 220 Q142 120 200 115 Q258 120 258 220 Q258 296 200 312 Q142 296 142 220 Z" fill={WAJAH} stroke={INK} strokeWidth="8" />
        <ellipse cx="178" cy="214" rx="19" ry="25" fill="#020202" /><ellipse cx="222" cy="214" rx="19" ry="25" fill="#020202" />
        <ellipse cx="200" cy="276" rx="12" ry="9" fill="#0c0808" />
        <path d="M122 210 Q122 86 200 76 Q278 86 278 210 Q268 128 200 120 Q132 128 122 210 Z" fill={KAFAN} stroke={INK} strokeWidth="6" />
        <g transform="translate(200 52)"><path d="M-28 34 Q-38 -24 -6 -58 Q0 -80 6 -58 Q38 -24 28 34 Z" fill={KAFAN} stroke={INK} strokeWidth="6" /><rect x="-36" y="22" width="72" height="22" rx="10" fill={KAFAN_D} stroke={INK} strokeWidth="5" /></g>
        {[340, 1130].map((y) => <g key={y}><rect x="105" y={y - 12} width="190" height="24" rx="10" fill={KAFAN_D} stroke={INK} strokeWidth="6" /><path d={`M190 ${y} l-18 40 M210 ${y} l16 44`} stroke={KAFAN_D} strokeWidth="11" strokeLinecap="round" /></g>)}
      </g>
    </svg>
  );
};
export default Pocong;
