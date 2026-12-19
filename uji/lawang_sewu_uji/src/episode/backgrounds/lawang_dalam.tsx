import React from 'react';
import type {AssetProps} from '../../engine/types';

// Dalam gedung Lawang Sewu. pose:
//  bata_1904 (MEDIUM: dinding bata tua berlumut, pelat besi bertuliskan 1904)
//  lorong_atas (DARI ATAS: lorong lantai dua panjang kosong, deret lengkung di sisi, lantai tegel)
//  lorong_dasar (WIDE: lorong lantai dasar dengan kaca patri besar berwarna di ujung)
const INK = '#070a0f';
const LawangDalam: React.FC<AssetProps> = ({frame, pose = 'bata_1904'}) => {
  const t = frame / 30;
  if (pose === 'lorong_atas') {
    // kamera tinggi menunduk: lantai tegel memenuhi layar, lorong memanjang ke atas layar
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <rect width="1080" height="1920" fill="#1b2128" />
        <path d="M240 0 L840 0 L1080 1920 L0 1920 Z" fill="#3a3f42" />
        {Array.from({length: 24}, (_, i) => {
          const y = Math.pow(i / 23, 1.6) * 1920; const half = 300 + (y / 1920) * 240;
          return <line key={i} x1={540 - half} y1={y} x2={540 + half} y2={y} stroke="#2b2f31" strokeWidth={2 + (y / 1920) * 6} />;
        })}
        {Array.from({length: 9}, (_, i) => <line key={i} x1={240 + i * 75} y1={0} x2={i * 135} y2={1920} stroke="#2b2f31" strokeWidth="4" />)}
        {/* tegel kotak-kotak hitam (pola Belanda) */}
        {Array.from({length: 12}, (_, i) => {
          const y = 200 + i * 140; const half = 300 + (y / 1920) * 240; const s = 40 + y / 40;
          return <rect key={i} x={540 - s / 2 + (i % 2 ? half * 0.4 : -half * 0.4)} y={y} width={s} height={s * 0.6} fill="#1c1f21" opacity="0.7" />;
        })}
        {/* deret lengkung sisi kiri & kanan, terlihat dari atas sebagai bayangan */}
        {Array.from({length: 7}, (_, i) => (
          <g key={i}>
            <path d={`M${200 - i * 30} ${i * 280} q-120 60 -40 140`} stroke="#0c0f12" strokeWidth={30 + i * 4} fill="none" />
            <path d={`M${880 + i * 30} ${i * 280} q120 60 40 140`} stroke="#0c0f12" strokeWidth={30 + i * 4} fill="none" />
          </g>
        ))}
        <path d="M0 1920 L540 600 L1080 1920 Z" fill="#6fa8dc" opacity="0.06" />
      </svg>
    );
  }
  if (pose === 'lorong_dasar') {
    const vx = 540, vy = 820;
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <rect width="1080" height="1920" fill="#0a0e13" />
        <path d={`M0 0 L${vx - 200} ${vy - 360} L${vx - 200} ${vy + 260} L0 1920 Z`} fill="#3c444c" stroke={INK} strokeWidth="10" />
        <path d={`M1080 0 L${vx + 200} ${vy - 360} L${vx + 200} ${vy + 260} L1080 1920 Z`} fill="#343b42" stroke={INK} strokeWidth="10" />
        <path d={`M0 0 H1080 L${vx + 200} ${vy - 360} H${vx - 200} Z`} fill="#161b20" stroke={INK} strokeWidth="10" />
        <path d={`M0 1920 H1080 L${vx + 200} ${vy + 260} H${vx - 200} Z`} fill="#2a2f33" stroke={INK} strokeWidth="10" />
        {[0.25, 0.5, 0.75].map((k, i) => (
          <g key={i}>
            <path d={`M${(vx - 200) * k} ${(vy - 360) * k + 80} q${-30 * k} ${300 + 200 * k} 0 ${700 - 200 * k}`} stroke="#22282e" strokeWidth={20 - k * 10} fill="none" />
            <path d={`M${1080 - (1080 - vx - 200) * k} ${(vy - 360) * k + 80} q${30 * k} ${300 + 200 * k} 0 ${700 - 200 * k}`} stroke="#22282e" strokeWidth={20 - k * 10} fill="none" />
          </g>
        ))}
        {/* kaca patri besar di ujung lorong */}
        <rect x={vx - 200} y={vy - 360} width="400" height="620" fill="#0b1218" stroke={INK} strokeWidth="10" />
        <path d={`M${vx - 150} ${vy + 220} V${vy - 180} A150 150 0 0 1 ${vx + 150} ${vy - 180} V${vy + 220} Z`} fill="#1d3b4a" stroke={INK} strokeWidth="8" />
        {[['#2f6f8a', -100, -150], ['#6a8a3a', 0, -230], ['#8a3a3a', 100, -150], ['#2f5a8a', -90, 0], ['#8a7a2a', 0, -60], ['#3a7a5a', 90, 0], ['#5a3a8a', -60, 140], ['#2f6f8a', 60, 140]].map(([c, x, y], i) => (
          <rect key={i} x={vx + +x - 42} y={vy + +y - 50} width="84" height="100" fill={c as string} opacity={0.55 + 0.1 * Math.sin(t + i)} stroke={INK} strokeWidth="5" />
        ))}
        <path d={`M${vx - 150} ${vy + 220} L${vx - 420} 1920 L${vx + 420} 1920 L${vx + 150} ${vy + 220} Z`} fill="#4a8aa8" opacity="0.08" />
      </svg>
    );
  }
  // bata_1904
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <rect width="1080" height="1920" fill="#5a3a30" />
      {Array.from({length: 40}, (_, r) => Array.from({length: 6}, (_, c) => (
        <rect key={`${r}-${c}`} x={c * 200 - (r % 2 ? 100 : 0)} y={r * 50} width="192" height="44" fill={(r * 7 + c * 3) % 5 === 0 ? '#4a2e26' : '#6b4536'} stroke="#2a1a14" strokeWidth="5" />
      )))}
      {/* lumut hijau pucat menjalar */}
      <path d="M0 1200 Q200 1050 420 1180 Q600 1300 820 1150 Q960 1080 1080 1160 V1920 H0 Z" fill="#4f6b4a" opacity="0.85" />
      {Array.from({length: 14}, (_, i) => <circle key={i} cx={40 + i * 80} cy={1170 + Math.sin(i * 1.3) * 60} r={36 + (i % 3) * 10} fill={i % 2 ? '#6f8f6a' : '#5a7a55'} opacity="0.8" />)}
      <path d="M80 0 q40 300 -10 600 M990 0 q-50 260 20 520" stroke="#6f8f6a" strokeWidth="30" fill="none" opacity="0.6" />
      {/* pelat besi tahun */}
      <rect x="260" y="620" width="560" height="300" rx="14" fill="#2b2f33" stroke={INK} strokeWidth="12" />
      <rect x="285" y="645" width="510" height="250" rx="8" fill="none" stroke="#8a8f94" strokeWidth="4" />
      {[[290, 650], [770, 650], [290, 870], [770, 870]].map(([x, y], i) => <circle key={i} cx={x + 10} cy={y + 10} r="10" fill="#8a8f94" />)}
      <text x="540" y="830" textAnchor="middle" fontFamily="Georgia, serif" fontSize="170" fontWeight="700" fill="#c9c2a8" opacity="0.9">1904</text>
      <path d="M300 700 q30 60 10 140" stroke="#7a4a2a" strokeWidth="10" fill="none" opacity="0.7" />
    </svg>
  );
};
export default LawangDalam;
