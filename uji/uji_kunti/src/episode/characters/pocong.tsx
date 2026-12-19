import React from 'react';
import type {AssetProps} from '../../engine/types';

// Pocong: terbungkus kain kafan putih kusam bernoda tanah, ikatan tali di atas kepala (kain mengerucut ke atas),
// di leher dan di kaki (kain mengembang di bawah). Wajah pucat abu kebiruan, rongga mata hitam dalam dengan
// titik pupil putih, kapas di lubang hidung, mulut sedikit terbuka.
// pose: berdiri (default, utuh) | wajah (close-up, bawah SVG = bahu)
const INK = '#0c0a0d';
const KAFAN = '#d9d5c6', KAFAN_SH = '#aaa595', NODA = '#7a6648', SKIN = '#9aa6ad', SKIN_SH = '#6f7b84';

const Face: React.FC<{frame: number; s: number}> = ({frame, s}) => {
  const blink = frame % 150 > 146;
  const twitch = Math.sin(frame / 2) > 0.97 ? 3 : 0;
  return (
    <g>
      <ellipse cx={0} cy={0} rx={92 * s} ry={118 * s} fill={SKIN} stroke={INK} strokeWidth={7 * s} />
      <path d={`M${-80 * s} ${30 * s} Q${-60 * s} ${90 * s} ${-25 * s} ${108 * s}`} stroke={SKIN_SH} strokeWidth={12 * s} fill="none" strokeLinecap="round" />
      <path d={`M${80 * s} ${30 * s} Q${60 * s} ${90 * s} ${25 * s} ${108 * s}`} stroke={SKIN_SH} strokeWidth={12 * s} fill="none" strokeLinecap="round" />
      {[-1, 1].map((d) => (
        <g key={d}>
          <path d={`M${d * 6 * s} ${-30 * s} Q${d * 40 * s} ${-58 * s} ${d * 74 * s} ${-30 * s} Q${d * 70 * s} ${8 * s} ${d * 38 * s} ${10 * s} Q${d * 8 * s} ${4 * s} ${d * 6 * s} ${-30 * s} Z`} fill="#241a22" />
          <ellipse cx={d * 40 * s} cy={-20 * s} rx={21 * s} ry={blink ? 1.5 : 12 * s} fill="#020103" />
          {!blink && <circle cx={d * 40 * s + twitch + d * 4 * s} cy={-21 * s} r={3.4 * s} fill="#f4f1e6" />}
          <path d={`M${d * 14 * s} ${16 * s} Q${d * 40 * s} ${30 * s} ${d * 70 * s} ${12 * s}`} stroke="#4e5862" strokeWidth={5 * s} fill="none" strokeLinecap="round" />
          <path d={`M${d * 10 * s} ${-52 * s} L${d * 72 * s} ${-44 * s}`} stroke="#5c6670" strokeWidth={7 * s} strokeLinecap="round" />
        </g>
      ))}
      {/* hidung + kapas */}
      <path d={`M${-4 * s} ${-2 * s} L${-12 * s} ${34 * s} L${10 * s} ${36 * s}`} stroke={SKIN_SH} strokeWidth={5 * s} fill="none" strokeLinejoin="round" />
      <circle cx={-10 * s} cy={42 * s} r={9 * s} fill="#fbfaf4" stroke={INK} strokeWidth={3 * s} />
      <circle cx={10 * s} cy={42 * s} r={9 * s} fill="#fbfaf4" stroke={INK} strokeWidth={3 * s} />
      {/* mulut terbuka sedikit, bibir kebiruan */}
      <ellipse cx={0} cy={78 * s} rx={26 * s} ry={14 * s} fill="#1a0c12" stroke="#4c5566" strokeWidth={5 * s} />
    </g>
  );
};

const Pocong: React.FC<AssetProps> = ({frame, pose = 'berdiri'}) => {
  if (pose === 'wajah') {
    const s = 2.6;
    return (
      <svg width={1000} height={1150} viewBox="0 0 1000 1150" style={{overflow: 'visible'}}>
        {/* kerucut kain + ikatan di atas kepala */}
        <path d="M410 140 Q500 -80 590 140 Z" fill={KAFAN} stroke={INK} strokeWidth="10" strokeLinejoin="round" />
        <path d="M482 45 Q455 -10 468 -80 M518 45 Q548 -10 538 -85" stroke={KAFAN} strokeWidth="26" strokeLinecap="round" fill="none" />
        {/* tudung kafan membingkai wajah */}
        <path d="M110 1150 Q90 520 220 260 Q330 110 500 110 Q670 110 780 260 Q910 520 890 1150 Z" fill={KAFAN} stroke={INK} strokeWidth="12" />
        <path d="M200 700 Q240 900 230 1150 M800 700 Q760 900 770 1150 M330 230 Q260 300 230 420" stroke={KAFAN_SH} strokeWidth="18" fill="none" strokeLinecap="round" />
        <path d="M170 900 q40 -30 70 10 q-30 40 -70 -10 Z M760 520 q35 -10 40 30 q-30 15 -40 -30 Z" fill={NODA} opacity="0.55" />
        {/* lubang wajah */}
        <ellipse cx={500} cy={568} rx={248} ry={318} fill="#3a3f45" stroke={INK} strokeWidth="10" />
        <g transform="translate(500 575)"><Face frame={frame} s={s} /></g>
        {/* ikatan leher */}
        <path d="M250 990 Q500 1050 750 990" stroke="#bdb6a2" strokeWidth="40" fill="none" strokeLinecap="round" />
        <path d="M250 990 Q500 1050 750 990" stroke={INK} strokeWidth="6" fill="none" />
      </svg>
    );
  }

  // berdiri: tubuh lonjong terbungkus, sedikit miring bergoyang
  const sway = Math.sin(frame / 30 * 1.5) * 2;
  return (
    <svg width={400} height={1060} viewBox="0 0 400 1060" style={{overflow: 'visible'}}>
      <g transform={`rotate(${sway} 200 1060)`}>
        {/* ikatan atas: kain mengerucut + ujung tali */}
        <path d="M160 120 Q200 -10 240 120 Z" fill={KAFAN} stroke={INK} strokeWidth="9" strokeLinejoin="round" />
        <path d="M185 30 Q165 0 175 -25 M215 30 Q235 0 228 -28" stroke={KAFAN} strokeWidth="13" strokeLinecap="round" fill="none" />
        {/* badan */}
        <path d="M110 300 Q90 140 200 110 Q310 140 290 300 Q330 620 300 900 L100 900 Q70 620 110 300 Z" fill={KAFAN} stroke={INK} strokeWidth="10" />
        <path d="M150 360 Q140 600 150 880 M250 360 Q262 600 250 880" stroke={KAFAN_SH} strokeWidth="10" fill="none" />
        <path d="M120 700 q30 -20 50 10 q-25 30 -50 -10 Z M240 520 q25 -5 30 25 q-25 10 -30 -25 Z" fill={NODA} opacity="0.6" />
        {/* lubang wajah */}
        <ellipse cx={200} cy={215} rx={66} ry={82} fill="#3a3f45" stroke={INK} strokeWidth="7" />
        <g transform="translate(200 222)"><Face frame={frame} s={0.58} /></g>
        {/* ikatan leher */}
        <path d="M120 315 Q200 340 280 315" stroke="#bdb6a2" strokeWidth="18" fill="none" strokeLinecap="round" />
        {/* ikatan kaki + kain mengembang */}
        <path d="M100 900 L300 900 Q290 940 270 960 Q330 1000 330 1060 L70 1060 Q70 1000 130 960 Q110 940 100 900 Z" fill={KAFAN} stroke={INK} strokeWidth="10" strokeLinejoin="round" />
        <path d="M118 935 Q200 960 282 935" stroke="#bdb6a2" strokeWidth="16" fill="none" strokeLinecap="round" />
        <path d="M80 1060 q10 -40 30 -60 M320 1060 q-10 -40 -30 -60" stroke={KAFAN_SH} strokeWidth="8" fill="none" />
      </g>
    </svg>
  );
};
export default Pocong;
