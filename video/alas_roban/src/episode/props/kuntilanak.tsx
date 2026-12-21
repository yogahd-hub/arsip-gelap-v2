import React from 'react';
import type {AssetProps} from '../../engine/types';

// Kuntilanak Alas Roban: gaun putih panjang kusam bernoda tanah, rambut hitam panjang menutup sebagian wajah, wajah pucat kehijauan,
// mata merah menyala samar, kuku hitam panjang. Tanpa latar sendiri. pose: berdiri (default, 460x1300, anchor bawah) | wajah (close-up 1080x1400)
const INK = '#050505', GAUN = '#d8d6c8', GAUN_D = '#9e9a88', KULIT = '#cfd4c4', KULIT_D = '#98a090', RAMBUT = '#0a0a0a', HL = '#4a4a50', MERAH = '#ff2a1a';

const Kuntilanak: React.FC<AssetProps> = ({frame: f, pose}) => {
  const sway = Math.sin(f / 22) * 6;
  const glow = 0.75 + 0.25 * Math.sin(f / 7);
  if (pose === 'wajah') return (
    <svg width={1080} height={1400} viewBox="0 0 1080 1400">
      {/* rambut belakang */}
      <path d={`M150 1400 Q100 700 260 300 Q540 40 820 300 Q980 700 930 1400 Z`} fill={RAMBUT} stroke={HL} strokeWidth="8" />
      {/* wajah */}
      <path d="M330 420 Q540 250 750 420 Q800 720 700 960 Q540 1080 380 960 Q280 720 330 420 Z" fill={KULIT} stroke={INK} strokeWidth="10" />
      <path d="M380 960 Q540 1080 700 960 Q640 1010 540 1020 Q440 1010 380 960 Z" fill={KULIT_D} />
      {/* rongga mata gelap + mata merah */}
      <ellipse cx="450" cy="660" rx="80" ry="54" fill="#2a2e28" /><ellipse cx="630" cy="660" rx="80" ry="54" fill="#2a2e28" />
      <g opacity={glow}>
        <circle cx="450" cy="662" r="60" fill={MERAH} opacity="0.3" /><circle cx="630" cy="662" r="60" fill={MERAH} opacity="0.3" />
        <circle cx="450" cy="662" r="22" fill={MERAH} /><circle cx="630" cy="662" r="22" fill={MERAH} />
        <circle cx="450" cy="662" r="8" fill="#200" /><circle cx="630" cy="662" r="8" fill="#200" />
      </g>
      <path d="M540 720 L520 820 L560 820" stroke={KULIT_D} strokeWidth="8" fill="none" />
      <path d="M440 900 Q540 870 640 900 Q600 950 540 955 Q480 950 440 900 Z" fill="#1a0808" stroke={INK} strokeWidth="6" />
      {/* helai rambut depan menutup sebagian wajah */}
      {[0, 1, 2, 3, 4].map((i) => <path key={i} d={`M${300 + i * 40} 340 Q${330 + i * 40 + sway} 800 ${310 + i * 45} 1300`} stroke={RAMBUT} strokeWidth={28 - i * 2} fill="none" strokeLinecap="round" />)}
      {[0, 1].map((i) => <path key={'r' + i} d={`M${720 + i * 50} 340 Q${700 + i * 50 + sway} 760 ${740 + i * 50} 1300`} stroke={RAMBUT} strokeWidth="26" fill="none" strokeLinecap="round" />)}
      {/* tangan kurus + kuku hitam panjang menempel di kaca (bawah depan) */}
      <path d="M100 1400 Q140 1220 230 1160 L330 1170 Q370 1260 330 1400 Z" fill={KULIT} stroke={INK} strokeWidth="8" />
      {[0, 1, 2, 3].map((i) => <g key={'j' + i}>
        <path d={`M${200 + i * 40} 1180 Q${180 + i * 52} 1100 ${170 + i * 58} 1010`} stroke={KULIT} strokeWidth="20" strokeLinecap="round" />
        <path d={`M${170 + i * 58} 1015 Q${160 + i * 62} 920 ${172 + i * 64} 800`} stroke={KULIT_D} strokeWidth="21" strokeLinecap="round" />
        <path d={`M${170 + i * 58} 1015 Q${160 + i * 62} 920 ${172 + i * 64} 800`} stroke="#0a0606" strokeWidth="13" strokeLinecap="round" />
      </g>)}
    </svg>
  );
  return (
    <svg width={460} height={1300} viewBox="0 0 460 1300">
      <g transform={`rotate(${sway * 0.2} 230 1300)`}>
        {/* rambut belakang panjang sampai pinggang */}
        <path d="M120 140 Q80 500 110 760 L350 760 Q380 500 340 140 Z" fill={RAMBUT} stroke={HL} strokeWidth="6" />
        {/* gaun panjang menyentuh aspal, ujung koyak */}
        <path d="M150 300 Q120 700 70 1290 L110 1270 L150 1295 L200 1268 L250 1296 L300 1268 L350 1294 L392 1272 Q340 700 310 300 Z" fill={GAUN} stroke={INK} strokeWidth="8" />
        <path d="M230 320 Q220 800 200 1270" stroke={GAUN_D} strokeWidth="10" fill="none" />
        <path d="M300 360 Q330 800 350 1270" stroke={GAUN_D} strokeWidth="8" fill="none" />
        {[0, 1, 2].map((i) => <ellipse key={i} cx={120 + i * 110} cy={1200 - (i % 2) * 40} rx="40" ry="22" fill="#6a5a40" opacity="0.5" />)}
        {/* lengan menjuntai, kuku hitam */}
        <path d="M150 320 Q100 520 110 700" stroke={GAUN} strokeWidth="46" fill="none" strokeLinecap="round" />
        <path d="M310 320 Q360 520 350 700" stroke={GAUN} strokeWidth="46" fill="none" strokeLinecap="round" />
        <path d="M150 320 Q100 520 110 700" stroke={INK} strokeWidth="5" fill="none" />
        <path d="M310 320 Q360 520 350 700" stroke={INK} strokeWidth="5" fill="none" />
        <ellipse cx="110" cy="720" rx="20" ry="30" fill={KULIT} stroke={INK} strokeWidth="4" />
        <ellipse cx="350" cy="720" rx="20" ry="30" fill={KULIT} stroke={INK} strokeWidth="4" />
        {[-10, 0, 10].map((d) => <path key={d} d={`M${110 + d} 745 L${108 + d * 1.4} 820`} stroke="#000" strokeWidth="6" strokeLinecap="round" />)}
        {[-10, 0, 10].map((d) => <path key={'b' + d} d={`M${350 + d} 745 L${352 + d * 1.4} 820`} stroke="#000" strokeWidth="6" strokeLinecap="round" />)}
        {/* kepala tertunduk */}
        <ellipse cx="230" cy="190" rx="78" ry="96" fill={KULIT} stroke={INK} strokeWidth="7" />
        <g opacity={glow}>
          <circle cx="205" cy="200" r="20" fill={MERAH} opacity="0.35" /><circle cx="258" cy="200" r="20" fill={MERAH} opacity="0.35" />
          <circle cx="205" cy="200" r="8" fill={MERAH} /><circle cx="258" cy="200" r="8" fill={MERAH} />
        </g>
        {/* rambut depan menutup sebagian wajah */}
        <path d="M150 120 Q230 70 310 120 Q300 140 290 340 L270 340 Q270 220 250 150 Q215 170 190 340 L150 340 Q140 200 150 120 Z" fill={RAMBUT} stroke={HL} strokeWidth="5" />
        {[0, 1, 2].map((i) => <path key={i} d={`M${165 + i * 18} 140 Q${170 + i * 18 + sway * 0.5} 400 ${160 + i * 20} 640`} stroke={RAMBUT} strokeWidth="18" fill="none" strokeLinecap="round" />)}
      </g>
    </svg>
  );
};
export default Kuntilanak;
