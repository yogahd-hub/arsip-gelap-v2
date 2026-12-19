import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#1a1412';
const BATA = '#7a2e22', KABUT = '#e8c060';

// Sungai di bawah Jembatan Sulfat: air hitam, tepi tanah, rumpun bambu tinggi, dinding beton berlumut, cahaya kuning.
// pose: tepi_bambu | air (dari balik daun bambu) | dinding (ECU beton retak berlumut) | tepi_lampu (lampu berkedip di atas) | gelap | deras
const Bambu: React.FC<{x: number; h: number; sw: number}> = ({x, h, sw}) => (
  <g>
    {[0, 26, -24, 50].map((dx, i) => (
      <g key={i}>
        <path d={`M${x + dx} 1500 Q${x + dx + sw} ${1500 - h / 2} ${x + dx + sw * 2 + (i - 1.5) * 40} ${1500 - h}`} stroke="#4e6a2e" strokeWidth="18" fill="none" />
        {[0.3, 0.55, 0.8].map((k) => <line key={k} x1={x + dx - 9 + sw * k * 2} y1={1500 - h * k} x2={x + dx + 9 + sw * k * 2} y2={1500 - h * k} stroke="#24361a" strokeWidth="5" />)}
      </g>
    ))}
    {Array.from({length: 9}, (_, i) => (
      <path key={i} d={`M${x + sw * 2 + (i - 4) * 30} ${1500 - h + i * 40} q-80 30 -130 80 q70 -10 130 -80`} fill="#3a5226" stroke={INK} strokeWidth="3" />
    ))}
  </g>
);

const Sungai: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const m = pose ?? 'tepi_bambu';
  const T = f / Math.max(1, D);
  const sw = Math.sin(f / 30) * 10;
  const ripples = (y0: number, n: number, sp = 2) => Array.from({length: n}, (_, i) => (
    <path key={i} d={`M${((f * sp + i * 173) % 1300) - 260} ${y0 + i * 70} h${120 + (i % 3) * 60}`} stroke={KABUT} strokeWidth="5" opacity="0.22" strokeLinecap="round" />
  ));
  if (m === 'dinding') {
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <rect width="1080" height="1920" fill="#4a4640" />
        {[[200, 300, 220], [700, 700, 260], [300, 1100, 200], [850, 250, 150]].map(([x, y, r], i) => <ellipse key={i} cx={x} cy={y} rx={r} ry={r * 0.6} fill="#3a5a26" opacity="0.75" />)}
        <path d="M480 0 L520 300 L470 520 L560 760 L500 1000 L580 1250 L540 1500" stroke={INK} strokeWidth="14" fill="none" strokeLinejoin="round" />
        <path d="M520 300 L700 380 M560 760 L360 860 M580 1250 L780 1320" stroke={INK} strokeWidth="8" fill="none" />
        {[300, 620, 900].map((x, i) => <path key={x} d={`M${x} 0 Q${x + 10} 400 ${x - 10} 800`} stroke="#2a2824" strokeWidth="24" opacity="0.5" />)}
        <rect y="1500" width="1080" height="420" fill="#06080c" />
        {ripples(1560, 5, 3)}
        <rect width="1080" height="1920" fill="#000" opacity="0.3" />
      </svg>
    );
  }
  if (m === 'deras') {
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <rect width="1080" height="1920" fill="#06070b" />
        <rect y="0" width="1080" height="560" fill="#2a2724" />
        <rect y="520" width="1080" height="60" fill={BATA} stroke={INK} strokeWidth="9" />
        <rect x="420" y="560" width="240" height="1000" fill="#3a3632" stroke={INK} strokeWidth="10" />
        <path d="M420 900 Q440 1100 420 1500" stroke="#3a5a26" strokeWidth="20" opacity="0.6" />
        <rect y="1250" width="1080" height="670" fill="#0a0e16" />
        {ripples(1290, 9, 9)}
        {/* buih menghantam pilar */}
        {Array.from({length: 10}, (_, i) => <circle key={i} cx={400 + (i % 5) * 70 + Math.sin(f / 3 + i) * 10} cy={1250 + Math.floor(i / 5) * 40 + Math.cos(f / 4 + i) * 8} r={20 + (i % 3) * 8} fill="#d8dde0" opacity="0.5" />)}
        <ellipse cx="540" cy="1260" rx="360" ry="30" fill={KABUT} opacity="0.12" />
      </svg>
    );
  }
  const flick = m === 'tepi_lampu' ? (Math.floor(f / 4) % 7 === 0 || Math.floor(f / 4) % 11 === 0 ? 0.15 : 1) : 1;
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <rect width="1080" height="1920" fill="#040509" />
      {/* bawah jembatan di atas */}
      <rect y="0" width="1080" height="380" fill="#1e1c1a" />
      <rect y="350" width="1080" height="50" fill={BATA} stroke={INK} strokeWidth="9" opacity="0.8" />
      {m === 'tepi_lampu' && (
        <g opacity={flick}>
          <ellipse cx="760" cy="420" rx="260" ry="200" fill={KABUT} opacity="0.25" />
          <path d="M700 440 L420 1500 H1080 L820 440 Z" fill={KABUT} opacity="0.12" />
        </g>
      )}
      {m === 'tepi_lampu' && <g><rect x="752" y="200" width="16" height="200" fill="#2e2a2a" /><rect x="725" y="385" width="70" height="26" rx="6" fill={flick > 0.5 ? '#ffd76a' : '#3a3020'} stroke={INK} strokeWidth="6" /></g>}
      {/* tepi tanah */}
      <path d="M0 1500 Q300 1440 600 1480 Q850 1520 1080 1470 V1560 H0 Z" fill="#2a2016" stroke={INK} strokeWidth="8" />
      {/* air */}
      <rect y="1550" width="1080" height="370" fill="#05070c" />
      {ripples(1590, 5)}
      {m !== 'gelap' && <><Bambu x={120} h={1100} sw={sw} /><Bambu x={960} h={1000} sw={-sw} /></>}
      {m === 'air' && (
        <g>
          {/* daun bambu di depan kamera */}
          <rect width="1080" height="1920" fill="#000" opacity="0.35" />
          {Array.from({length: 7}, (_, i) => (
            <path key={i} transform={`rotate(${-30 + i * 12 + sw * 0.4} ${i * 160} ${i % 2 ? 0 : 1920})`} d={`M${i * 160} ${i % 2 ? 0 : 1920} q260 ${i % 2 ? 300 : -300} 520 ${i % 2 ? 360 : -360} q-260 ${i % 2 ? -10 : 10} -520 ${i % 2 ? -360 : 360}`} fill="#24381a" stroke={INK} strokeWidth="5" />
          ))}
          <ellipse cx="540" cy="1100" rx="320" ry="60" fill={KABUT} opacity={0.2 + 0.05 * Math.sin(f / 7)} />
          {Array.from({length: 6}, (_, i) => <path key={i} d={`M${((f * 2 + i * 190) % 1300) - 200} ${1040 + i * 26} h140`} stroke={KABUT} strokeWidth="6" opacity="0.35" />)}
        </g>
      )}
      {m === 'gelap' && <rect width="1080" height="1920" fill="#000" opacity="0.4" />}
      <ellipse cx={540 + Math.sin(f / 40) * 50} cy="1480" rx="700" ry="80" fill={KABUT} opacity={0.12 + 0.04 * T} />
    </svg>
  );
};
export default Sungai;
