import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#1a1412';

const mix = (a: string, b: string, t: number) => {
  const p = (h: string) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
  const A = p(a), B = p(b);
  return '#' + A.map((v, i) => Math.round(v + (B[i] - v) * t).toString(16).padStart(2, '0')).join('');
};

// Taman kota tua: pepohonan besar rindang, lampu taman kuning, jalan setapak menuju pelataran bundar tempat patung
// (patung = prop terpisah di x540 y1420). pose: 'malam' | 'siang_ke_malam' (sore teduh + bangku → gelap kosong)
// | 'dudukan' (persimpangan aspal di depan, bayangan dahan bergoyang) | 'sorot' (sorot lampu mobil menyapu, bayangan patung bergeser).
const Pohon: React.FC<{x: number; y: number; s: number; c: string; d: string; sw: number}> = ({x, y, s, c, d, sw}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <path d="M-30 0 Q-20 -150 -26 -300 H26 Q20 -150 30 0 Z" fill="#2a1d16" stroke={INK} strokeWidth="9" />
    <g transform={`translate(${sw} 0)`}>
      <circle cx="-110" cy="-360" r="130" fill={d} stroke={INK} strokeWidth="9" />
      <circle cx="110" cy="-370" r="135" fill={d} stroke={INK} strokeWidth="9" />
      <circle cx="0" cy="-470" r="160" fill={c} stroke={INK} strokeWidth="9" />
      <circle cx="-50" cy="-370" r="110" fill={c} />
      <circle cx="60" cy="-360" r="110" fill={c} />
    </g>
  </g>
);

const TamanMaluku: React.FC<AssetProps> = ({frame, durationInFrames, pose}) => {
  const mode = pose ?? 'malam';
  const T = frame / Math.max(1, durationInFrames);
  const t = mode === 'siang_ke_malam' ? Math.max(0, Math.min(1, (T - 0.35) * 3)) : 1;
  const sky1 = mix('#f2a24c', '#05070f', t), sky2 = mix('#ffd98a', '#141a30', t);
  const leaf = mix('#5c8a3e', '#1b3022', t), leafD = mix('#44702e', '#10211a', t);
  const grass = mix('#7aa64a', '#17281c', t), path = mix('#c9b48a', '#34302e', t);
  const on = t > 0.5 ? 1 : 0;
  const sw = Math.sin(frame / 28) * 6;
  const dark = mode === 'dudukan';
  const sweep = mode === 'sorot' ? ((frame % 150) / 150) : -1;
  const sx = -300 + sweep * 1700;
  const ang = sweep >= 0 ? (540 - sx) * 0.9 : 0;
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <defs>
        <linearGradient id="tm-sky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={sky1} />
          <stop offset="1" stopColor={sky2} />
        </linearGradient>
        <radialGradient id="tm-pool" cx="0.5" cy="0.5" r="0.5">
          <stop offset="0" stopColor="#ffcf5a" stopOpacity="0.5" />
          <stop offset="1" stopColor="#ffcf5a" stopOpacity="0" />
        </radialGradient>
        <radialGradient id="tm-beam" cx="0.5" cy="0.5" r="0.5">
          <stop offset="0" stopColor="#fff4d0" stopOpacity="0.55" />
          <stop offset="1" stopColor="#fff4d0" stopOpacity="0" />
        </radialGradient>
      </defs>
      <rect width="1080" height="1920" fill="url(#tm-sky)" />
      {/* gedung tua di kejauhan */}
      <path d="M0 820 V600 H180 V520 H300 V820 Z M760 820 V560 H860 V480 L920 440 L980 480 V560 H1080 V820 Z" fill={mix('#9a8a78', '#0e0e16', t)} stroke={INK} strokeWidth="8" />
      {/* tajuk pohon belakang */}
      <path d="M0 860 Q120 640 260 760 Q400 600 540 730 Q680 600 820 760 Q960 640 1080 780 V1000 H0 Z" fill={leafD} stroke={INK} strokeWidth="9" />
      <rect y="980" width="1080" height="940" fill={grass} />
      {/* jalan setapak + pelataran */}
      <path d="M380 1920 L480 1460 H600 L700 1920 Z" fill={path} stroke={INK} strokeWidth="8" />
      <ellipse cx="540" cy="1420" rx="300" ry="80" fill={path} stroke={INK} strokeWidth="8" />
      {/* bangku taman (sore) */}
      {t < 0.6 && (
        <g opacity={1 - t * 1.6}>
          {[[200, 1500], [880, 1500]].map(([x, y], i) => (
            <g key={i} transform={`translate(${x} ${y})`}>
              <rect x="-90" y="-60" width="180" height="22" fill="#8a5a30" stroke={INK} strokeWidth="6" />
              <rect x="-90" y="-100" width="180" height="20" fill="#8a5a30" stroke={INK} strokeWidth="6" />
              <rect x="-80" y="-40" width="12" height="40" fill="#333" /><rect x="68" y="-40" width="12" height="40" fill="#333" />
              <circle cx={i ? -30 : 30} cy="-120" r="22" fill="#f0c090" stroke={INK} strokeWidth="5" />
              <rect x={i ? -52 : 8} y="-98" width="44" height="40" rx="10" fill={i ? '#3a6ab0' : '#c04a3a'} stroke={INK} strokeWidth="5" />
            </g>
          ))}
        </g>
      )}
      {/* bayangan panjang patung (sorot) */}
      {sweep >= 0 && (
        <path d={`M510 1420 L${540 + ang - 40} ${1420 + 260} L${540 + ang + 40} ${1420 + 260} L570 1420 Z`} fill="#000" opacity="0.6" />
      )}
      {/* pohon besar */}
      <Pohon x={120} y={1300} s={1.3} c={leaf} d={leafD} sw={sw} />
      <Pohon x={960} y={1300} s={1.3} c={leaf} d={leafD} sw={-sw} />
      {/* lampu taman */}
      {[[290, 1380], [790, 1380]].map(([x, y], i) => (
        <g key={i}>
          <ellipse cx={x} cy={y + 10} rx="150" ry="40" fill="url(#tm-pool)" opacity={on} />
          <rect x={x - 7} y={y - 300} width="14" height="300" fill="#2c2c34" stroke={INK} strokeWidth="5" />
          <circle cx={x} cy={y - 315} r="70" fill="#ffc94a" opacity={0.2 * on} />
          <rect x={x - 22} y={y - 345} width="44" height="48" rx="8" fill={on ? '#ffd76a' : '#9a9070'} stroke={INK} strokeWidth="6" />
        </g>
      ))}
      {/* pagar besi depan */}
      <g opacity={dark ? 0 : 1}>
        {Array.from({length: 23}, (_, i) => <line key={i} x1={i * 48} y1="1600" x2={i * 48} y2="1700" stroke="#16161a" strokeWidth="8" />)}
        <line x1="0" y1="1620" x2="1080" y2="1620" stroke="#16161a" strokeWidth="8" />
      </g>
      {/* persimpangan aspal + bayangan dahan */}
      {dark && (
        <g>
          <path d="M0 1560 H1080 V1920 H0 Z" fill="#202027" stroke={INK} strokeWidth="8" />
          <path d="M0 1740 H1080" stroke="#d6cb8e" strokeWidth="10" strokeDasharray="70 60" opacity="0.5" />
          {[[200, 1650, 0], [700, 1700, 2], [420, 1830, 4], [920, 1840, 1]].map(([x, y, ph], i) => (
            <ellipse key={i} cx={x + Math.sin(frame / 22 + ph) * 40} cy={y} rx="190" ry="40" fill="#000" opacity="0.6" />
          ))}
          <rect width="1080" height="1920" fill="#000" opacity="0.25" />
        </g>
      )}
      {/* sorot lampu mobil menyapu */}
      {sweep >= 0 && <ellipse cx={sx} cy="1300" rx="420" ry="420" fill="url(#tm-beam)" />}
    </svg>
  );
};
export default TamanMaluku;
