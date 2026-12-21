import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#040404';
const BULU = '#1a1410', BULU_L = '#4a3a2c', KULIT = '#2a2018', CAKAR = '#d8ccb0';

// Genderuwo: makhluk raksasa berbulu lebat cokelat kehitaman, kepala besar dengan dahi menonjol, mata merah menyala,
// mulut lebar bertaring, tangan besar bercakar panjang kekuningan.
// pose: setengah (default, setengah badan atas) | cakar (tangan mencengkeram batu; batu di latar) | jari (jari bercakar muncul di tepi atas pagar)
const Bulu: React.FC<{n: number; x0: number; y0: number; w: number; h: number; f: number}> = ({n, x0, y0, w, h, f}) => (
  <g>{Array.from({length: n}, (_, i) => { const x = x0 + ((i * 89) % w), y = y0 + ((i * 61) % h); return <path key={i} d={`M${x} ${y} q${8 + Math.sin(f / 14 + i) * 5} 24 ${-6 + (i % 3) * 5} 52`} stroke={i % 2 ? BULU_L : '#0c0806'} strokeWidth="6" fill="none" strokeLinecap="round" />; })}</g>
);
const Jari: React.FC<{x: number; y: number; f: number; len?: number}> = ({x, y, f, len = 1}) => (
  <g>
    <path d={`M${x} ${y} q-10 ${70 * len} 6 ${120 * len}`} stroke={KULIT} strokeWidth="44" fill="none" strokeLinecap="round" />
    <Bulu n={6} x0={x - 20} y0={y - 10} w={40} h={80 * len} f={f} />
    <path d={`M${x + 6} ${y + 120 * len} q4 ${50} -16 ${100}`} stroke={CAKAR} strokeWidth="14" fill="none" strokeLinecap="round" />
  </g>
);
const Genderuwo: React.FC<AssetProps> = ({frame: f, pose}) => {
  const glow = 0.7 + 0.3 * Math.sin(f / 6);
  const br = Math.sin(f / 20) * 6;
  if (pose === 'jari') {
    const rise = Math.max(0, 90 - f * 2);
    return (
      <svg width={1080} height={700} viewBox="0 0 1080 700">
        <g transform={`translate(0 ${rise})`}>
          {/* punggung tangan di balik pagar */}
          <path d="M300 160 Q330 40 520 30 Q720 40 760 160 Z" fill={BULU} stroke={INK} strokeWidth="10" />
          <Bulu n={30} x0={320} y0={40} w={430} h={110} f={f} />
          {[360, 460, 560, 660].map((x) => <Jari key={x} x={x} y={130} f={f} len={0.9} />)}
        </g>
      </svg>
    );
  }
  if (pose === 'cakar') {
    return (
      <svg width={1080} height={900} viewBox="0 0 1080 900">
        {/* lengan dari kanan atas */}
        <path d="M1120 -40 Q900 120 720 260" stroke={BULU} strokeWidth="200" fill="none" strokeLinecap="round" />
        <Bulu n={50} x0={700} y0={-20} w={400} h={320} f={f} />
        {/* telapak di atas batu, jari mencengkeram ke bawah sisi batu */}
        <path d="M480 240 Q560 160 760 200 Q800 300 720 360 Q580 380 480 340 Z" fill={KULIT} stroke={INK} strokeWidth="10" />
        <Bulu n={18} x0={500} y0={190} w={260} h={140} f={f} />
        {[440, 520, 600, 680].map((x, i) => <g key={x}>
          <path d={`M${x + 20} 300 Q${x - 10} 360 ${x} ${440 + (i % 2) * 20}`} stroke={KULIT} strokeWidth="44" fill="none" strokeLinecap="round" />
          <path d={`M${x} ${440 + (i % 2) * 20} q-6 60 -30 110`} stroke={CAKAR} strokeWidth="15" fill="none" strokeLinecap="round" />
        </g>)}
        <path d="M480 330 Q400 340 380 400" stroke={KULIT} strokeWidth="46" fill="none" strokeLinecap="round" />
        <path d="M380 400 q-20 40 -50 70" stroke={CAKAR} strokeWidth="15" fill="none" strokeLinecap="round" />
      </svg>
    );
  }
  return (
    <svg width={900} height={1300} viewBox="0 0 900 1300">
      <defs><radialGradient id="gd-e" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stopColor="#ff2a1a" /><stop offset="1" stopColor="#ff2a1a" stopOpacity="0" /></radialGradient></defs>
      <g transform={`translate(0 ${br})`}>
        {/* bahu & dada raksasa */}
        <path d="M40 1300 Q20 760 200 600 Q450 500 700 600 Q880 760 860 1300 Z" fill={BULU} stroke={INK} strokeWidth="12" />
        <Bulu n={120} x0={60} y0={600} w={780} h={680} f={f} />
        {/* lengan panjang */}
        <path d="M160 700 Q60 950 80 1300" stroke={BULU} strokeWidth="150" fill="none" strokeLinecap="round" />
        <path d="M740 700 Q840 950 820 1300" stroke={BULU} strokeWidth="150" fill="none" strokeLinecap="round" />
        {/* kepala */}
        <path d="M250 480 Q230 210 450 180 Q670 210 650 480 Q640 640 450 670 Q260 640 250 480 Z" fill={KULIT} stroke={INK} strokeWidth="12" />
        <path d="M220 380 Q240 150 450 130 Q660 150 680 380 Q620 260 450 250 Q280 260 220 380 Z" fill={BULU} />
        <Bulu n={30} x0={230} y0={130} w={440} h={200} f={f} />
        <path d="M290 390 Q360 340 430 392 M470 392 Q540 340 610 390" stroke="#060404" strokeWidth="30" fill="none" strokeLinecap="round" />
        <circle cx="365" cy="430" r="60" fill="url(#gd-e)" opacity={glow} /><circle cx="535" cy="430" r="60" fill="url(#gd-e)" opacity={glow} />
        <ellipse cx="365" cy="430" rx="26" ry="16" fill="#ff3a22" /><ellipse cx="535" cy="430" rx="26" ry="16" fill="#ff3a22" />
        <path d="M420 500 Q450 530 480 500" stroke="#060404" strokeWidth="10" fill="none" />
        <path d="M330 570 Q450 610 570 570 Q540 630 450 634 Q360 630 330 570 Z" fill="#080202" stroke={INK} strokeWidth="8" />
        <path d="M365 580 L380 620 L395 584 M505 584 L520 620 L535 580" fill={CAKAR} stroke={INK} strokeWidth="3" />
      </g>
    </svg>
  );
};
export default Genderuwo;
