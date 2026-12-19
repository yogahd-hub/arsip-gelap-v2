import React from 'react';
import type {AssetProps} from '../../engine/types';

// Low angle dari bawah pohon besar: batang menjulang dari bawah, dahan besar melintang di y≈700,
// bulan hijau pucat di belakang, daun gelap bergoyang di tepi atas.
const INK = '#070b09';
const PohonBawah: React.FC<AssetProps> = ({frame}) => {
  const t = frame / 30;
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <defs>
        <radialGradient id="pbsky" cx="0.55" cy="0.32" r="0.8">
          <stop offset="0" stopColor="#3f6b52" /><stop offset="0.35" stopColor="#173226" /><stop offset="1" stopColor="#040806" />
        </radialGradient>
      </defs>
      <rect width="1080" height="1920" fill="url(#pbsky)" />
      <circle cx="600" cy="560" r="150" fill="#dff3c6" opacity="0.92" />
      <circle cx="600" cy="560" r="230" fill="#bfe8a8" opacity="0.12" />
      {/* batang besar dari bawah, mengecil ke atas (perspektif mendongak) */}
      <path d="M180 1920 Q300 1300 420 760 L560 760 Q600 1300 820 1920 Z" fill="#1a120d" stroke={INK} strokeWidth="12" />
      <path d="M320 1800 Q380 1300 455 800 M640 1820 Q560 1300 520 800" stroke="#0f0a07" strokeWidth="14" fill="none" />
      <path d="M270 1600 q40 -60 20 -140 M700 1500 q-30 -80 10 -150" stroke="#2a1d15" strokeWidth="10" fill="none" />
      {/* dahan besar melintang tempat duduk */}
      <path d="M-40 760 Q300 690 520 720 Q800 750 1120 640 L1120 720 Q800 820 520 790 Q300 770 -40 850 Z" fill="#20160f" stroke={INK} strokeWidth="12" />
      <path d="M760 735 Q880 620 960 560 M180 760 Q120 640 60 600" stroke="#20160f" strokeWidth="34" fill="none" strokeLinecap="round" />
      {/* akar gantung tipis */}
      {[120, 860, 980].map((x, i) => (
        <path key={i} d={`M${x} ${730 - i * 20} q${Math.sin(t + i) * 20} 300 ${Math.sin(t * 0.8 + i) * 30} 620`} stroke="#140e0a" strokeWidth="7" fill="none" />
      ))}
      {/* tajuk daun di atas & tepi, bergoyang */}
      {[[-60, 150, 300], [260, 60, 260], [560, 20, 240], [860, 110, 300], [1080, 330, 260], [-40, 430, 220]].map(([x, y, r], i) => (
        <circle key={i} cx={x + Math.sin(t * 0.9 + i) * 10} cy={y} r={r} fill={i % 2 ? '#07100b' : '#0a1610'} />
      ))}
      <path d="M0 1700 Q540 1640 1080 1700 V1920 H0 Z" fill="#050806" opacity="0.7" />
    </svg>
  );
};
export default PohonBawah;
