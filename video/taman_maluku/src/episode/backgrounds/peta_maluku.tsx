import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#1a1412';

// Peta arsip kuno sepia gelap: jalan-jalan kota bergaris, blok taman hijau di tengah dilingkari merah
// (label TAMAN MALUKU), gedung-gedung tua kolonial (atap pelana, menara kecil) digambar di sekeliling.
const Gedung: React.FC<{x: number; y: number; s?: number; tower?: boolean}> = ({x, y, s = 1, tower}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <rect x="-60" y="-70" width="120" height="70" fill="#a8895a" stroke="#2a1a0c" strokeWidth="4" />
    <path d="M-70 -68 L0 -110 L70 -68 Z" fill="#6a4a2a" stroke="#2a1a0c" strokeWidth="4" strokeLinejoin="round" />
    {tower && <path d="M-15 -105 V-160 L0 -180 L15 -160 V-105" fill="#6a4a2a" stroke="#2a1a0c" strokeWidth="4" />}
    {[-40, -10, 20].map((wx) => <rect key={wx} x={wx} y="-55" width="18" height="24" fill="#2a1a0c" />)}
  </g>
);

const PetaMaluku: React.FC<AssetProps> = ({frame, durationInFrames}) => {
  const d = Math.min(1, frame / Math.max(1, durationInFrames * 0.5));
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <rect width="1080" height="1920" fill="#120c07" />
      <path d="M60 300 L1020 280 L1030 1660 L50 1680 Z" fill="#8a6c44" stroke={INK} strokeWidth="10" />
      <path d="M60 300 L1020 280 L1030 1660 L50 1680 Z" fill="#2a1808" opacity="0.35" />
      {/* jalan */}
      {[600, 820, 1180, 1400].map((y) => <rect key={y} x="55" y={y} width="970" height="34" fill="#c8ac7a" opacity="0.7" />)}
      {[260, 400, 680, 820].map((x) => <rect key={x} x={x} y="290" width="34" height="1380" fill="#c8ac7a" opacity="0.7" />)}
      {/* blok taman */}
      <rect x="434" y="854" width="246" height="326" fill="#5a6a3a" stroke="#2a1a0c" strokeWidth="6" />
      {Array.from({length: 12}, (_, i) => <circle key={i} cx={460 + (i % 4) * 62} cy={890 + Math.floor(i / 4) * 105} r="20" fill="#3a4a22" stroke="#2a1a0c" strokeWidth="3" />)}
      <circle cx="557" cy="1017" r="10" fill="#2a1a0c" />
      {/* gedung tua */}
      <Gedung x={160} y={580} tower /><Gedung x={540} y={580} s={1.1} /><Gedung x={930} y={580} tower />
      <Gedung x={160} y={1160} /><Gedung x={930} y={1160} s={1.1} tower />
      <Gedung x={160} y={1380} s={0.9} /><Gedung x={540} y={1380} /><Gedung x={930} y={1380} s={0.9} />
      {/* lingkaran merah */}
      <ellipse cx="557" cy="1017" rx="230" ry="260" fill="none" stroke="#a52012" strokeWidth="10"
        strokeDasharray="1550" strokeDashoffset={1550 * (1 - d)} />
      <rect x="380" y="1450" width="354" height="80" fill="#e2cfa0" stroke={INK} strokeWidth="6" opacity={d} />
      <text x="557" y="1505" textAnchor="middle" fontFamily="Georgia, serif" fontWeight="700" fontSize="44" fill="#2a1a0c" letterSpacing="4" opacity={d}>TAMAN MALUKU</text>
      <circle cx="250" cy="420" r="80" fill="#3a2410" opacity="0.25" />
    </svg>
  );
};
export default PetaMaluku;
