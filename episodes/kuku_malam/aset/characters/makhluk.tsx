import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#0b0a0c';
const PALE = '#8f948f', PALE_D = '#6f746f';

// Makhluk kurus pucat keabu-abuan, rambut hitam panjang kusut, jari panjang berkuku hitam, wajah tak jelas.
// pose: jongkok (berjongkok membungkuk menghadap tanah, punggung ke kamera, tangan meraba tanah)
//       kepala_naik (kepala & bahu perlahan naik dari sisi kasur, rambut menutupi wajah, satu mata mengintip)
const Makhluk: React.FC<AssetProps> = ({frame, durationInFrames, pose = 'jongkok'}) => {
  if (pose === 'kepala_naik') {
    const p = Math.min(1, Math.max(0, frame / (durationInFrames * 0.7)));
    const rise = (1 - p * p * (3 - 2 * p)) * 260;
    const sway = Math.sin(frame / 13) * 3;
    return (
      <svg width={320} height={460} viewBox="0 0 320 460" style={{overflow: 'visible'}}>
        <g transform={`translate(${sway} ${rise})`}>
          <path d="M40 460 Q60 330 160 320 Q260 330 280 460 Z" fill={PALE_D} stroke={INK} strokeWidth="9" />
          <ellipse cx="160" cy="200" rx="92" ry="118" fill={PALE} stroke={INK} strokeWidth="9" />
          {/* rambut menutupi wajah */}
          <path d="M60 170 Q60 60 160 70 Q260 60 262 170 L270 360 Q240 330 225 370 Q205 330 190 380 Q170 340 150 385 Q130 335 110 375 Q90 330 60 360 Z" fill="#070708" stroke={INK} strokeWidth="8" strokeLinejoin="round" />
          <path d="M120 140 Q115 250 125 340 M175 140 Q180 260 172 360 M220 150 Q228 250 225 330" stroke="#1d1d22" strokeWidth="5" fill="none" />
          {/* satu mata mengintip di sela rambut */}
          <ellipse cx="150" cy="215" rx="14" ry="9" fill="#e8e6da" opacity={0.6 + 0.4 * p} />
          <circle cx="152" cy="215" r="4" fill="#050505" />
        </g>
      </svg>
    );
  }
  // Tampak samping menghadap kiri: lutut terangkat ke dada, punggung melengkung tinggi, kepala menunduk
  // nyaris menyentuh tanah, rambut menjuntai, lengan kurus panjang meraba-raba tanah di depan.
  const breath = Math.sin(frame / 10) * 4;
  const reach = Math.sin(frame / 5) * 10;
  const arm = (d: string) => (<g><path d={d} stroke={INK} strokeWidth="30" fill="none" strokeLinecap="round" strokeLinejoin="round" />
    <path d={d} stroke={PALE} strokeWidth="17" fill="none" strokeLinecap="round" strokeLinejoin="round" /></g>);
  return (
    <svg width={520} height={520} viewBox="0 0 520 520" style={{overflow: 'visible'}}>
      <ellipse cx="270" cy="510" rx="210" ry="14" fill="#000" opacity="0.55" />
      {/* lengan belakang */}
      {arm(`M300 ${250 + breath} Q250 380 ${150 + reach * 0.6} 500`)}
      {/* kaki: lutut tinggi, telapak di tanah */}
      <path d="M330 470 L300 330 Q330 300 370 320 L420 500 H330 Z" fill={PALE_D} stroke={INK} strokeWidth="9" strokeLinejoin="round" />
      <path d="M300 500 H440 Q450 480 420 470 H320 Z" fill={PALE_D} stroke={INK} strokeWidth="8" strokeLinejoin="round" />
      {/* tepi cahaya bulan agar siluet terbaca di gelap */}
      <path d={`M430 440 Q470 ${230 + breath} 330 ${170 + breath} Q230 ${150 + breath} 180 ${250 + breath}`} fill="none" stroke="#a9b8d8" strokeWidth="26" opacity="0.45" strokeLinecap="round" />
      <ellipse cx="170" cy={270 + breath} rx="74" ry="70" fill="none" stroke="#a9b8d8" strokeWidth="14" opacity="0.4" />
      {/* punggung melengkung (tulang belakang menonjol) */}
      <path d={`M430 440 Q470 ${230 + breath} 330 ${170 + breath} Q230 ${150 + breath} 180 ${250 + breath} Q260 ${300 + breath} 330 340 Q380 380 430 440 Z`} fill={PALE} stroke={INK} strokeWidth="9" strokeLinejoin="round" />
      {[0, 1, 2, 3, 4].map((k) => (
        <circle key={k} cx={420 - k * 30 + (k > 2 ? 10 : 0)} cy={300 - k * 26 + breath + (k > 2 ? 20 : 0)} r="7" fill={PALE_D} stroke={INK} strokeWidth="3" />
      ))}
      {/* kepala menunduk di depan, rambut menjuntai ke tanah */}
      <ellipse cx="170" cy={270 + breath} rx="62" ry="58" fill={PALE} stroke={INK} strokeWidth="8" />
      <path d={`M112 ${262 + breath} Q170 ${196 + breath} 228 ${258 + breath} Q200 ${238 + breath} 170 ${240 + breath} Q138 ${242 + breath} 112 ${262 + breath} Z`} fill="#0a0a0c" />
      <path d={`M120 ${280 + breath} Q110 400 118 480 M150 ${300 + breath} Q150 410 160 492 M185 ${305 + breath} Q196 400 200 470 M215 ${290 + breath} Q236 380 240 440`} stroke="#0a0a0c" strokeWidth="22" fill="none" strokeLinecap="round" />
      {/* lengan depan meraba tanah, jari panjang berkuku hitam */}
      {arm(`M260 ${240 + breath} Q170 360 ${70 + reach} 470`)}
      {[[-26, 22], [-8, 30], [12, 28]].map(([dx, dy], k) => (
        <path key={k} d={`M${70 + reach} 470 l${dx} ${dy}`} stroke="#0a0a0c" strokeWidth="9" strokeLinecap="round" />
      ))}
    </svg>
  );
};
export default Makhluk;
