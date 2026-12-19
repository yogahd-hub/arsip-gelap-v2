import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#1a1412';

// Pejalan kaki laki-laki berjaket gelap dan celana panjang, berhenti di tepi pagar jembatan, badan condong,
// kepala menunduk menatap ke bawah sungai. pose: default | tangan (close-up tangan mencengkeram pagar besi berkarat).
const Pejalan: React.FC<AssetProps> = ({frame: f, pose}) => {
  if (pose === 'tangan') {
    const tr = Math.sin(f * 1.1) * 1.5;
    return (
      <svg width={700} height={700} viewBox="0 0 700 700">
        <g transform={`translate(${tr} 0)`}>
          {/* lengan jaket dari bawah */}
          <path d="M290 700 L320 400 H500 L520 700 Z" fill="#26303e" stroke={INK} strokeWidth="10" />
          <path d="M320 400 H500" stroke="#1a2030" strokeWidth="18" />
          {/* punggung tangan di atas pagar (pagar di y≈270–330) */}
          <rect x="270" y="210" width="230" height="200" rx="60" fill="#c89670" stroke={INK} strokeWidth="9" />
          {[305, 355, 405, 455].map((x) => <circle key={x} cx={x} cy="225" r="27" fill="#c89670" stroke={INK} strokeWidth="8" />)}
          {/* ujung jari mencengkeram di depan besi */}
          {[300, 350, 400, 450].map((x) => (
            <g key={x}>
              <rect x={x - 20} y="290" width="40" height="78" rx="18" fill="#bf8c66" stroke={INK} strokeWidth="8" />
              <path d={`M${x - 10} 352 h20`} stroke="#8a5a40" strokeWidth="5" />
            </g>
          ))}
          {/* ibu jari melingkar */}
          <path d="M275 300 Q230 300 236 350 Q250 380 290 360" fill="#c89670" stroke={INK} strokeWidth="8" />
          <path d="M330 270 q10 -14 20 0 M380 270 q10 -14 20 0 M430 270 q10 -14 20 0" stroke="#8a5a40" strokeWidth="5" fill="none" />
        </g>
      </svg>
    );
  }
  const lean = Math.sin(f / 40) * 2;
  return (
    <svg width={420} height={900} viewBox="0 0 420 900">
      <g transform={`rotate(${8 + lean} 200 880)`}>
        <rect x="140" y="560" width="54" height="330" rx="18" fill="#22262e" stroke={INK} strokeWidth="8" />
        <rect x="200" y="560" width="54" height="330" rx="18" fill="#2a2e36" stroke={INK} strokeWidth="8" />
        <path d="M130 300 Q130 250 200 240 Q280 250 280 310 L270 590 H130 Z" fill="#26303e" stroke={INK} strokeWidth="9" />
        <path d="M270 330 Q340 420 360 470" stroke="#26303e" strokeWidth="46" strokeLinecap="round" fill="none" />
        <circle cx="362" cy="476" r="22" fill="#c89670" stroke={INK} strokeWidth="6" />
        <g transform="rotate(28 210 230)">
          <rect x="190" y="200" width="40" height="44" fill="#b8865e" />
          <ellipse cx="215" cy="170" rx="58" ry="64" fill="#c89670" stroke={INK} strokeWidth="8" />
          <path d="M158 160 Q160 100 215 100 Q272 104 272 160 Q250 130 215 130 Q180 132 158 160 Z" fill="#1a1414" />
          <path d="M228 182 Q240 188 252 182" stroke={INK} strokeWidth="6" fill="none" />
        </g>
      </g>
    </svg>
  );
};
export default Pejalan;
