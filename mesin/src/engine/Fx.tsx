import React from 'react';
import {random} from 'remotion';

// Efek bawaan. Yang "layar penuh" mengabaikan x,y; yang "titik" muncul di sekitar x,y.
type P = {name: string; f: number; fps: number; x: number; y: number; scale: number; seed: string};

const W = 1080, H = 1920;

export const Fx: React.FC<P> = ({name: ref, f, fps, x, y, scale, seed}) => {
  const t = f / fps;
  const R = (i: number, k: string) => random(`${seed}-${k}-${i}`);
  switch (ref) {
    case 'debu':
    case 'kunang':
    case 'bintang': {
      const n = ref === 'debu' ? 40 : ref === 'kunang' ? 26 : 60;
      return (
        <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
          {Array.from({length: n}, (_, i) => {
            const px = (R(i, 'x') * W + t * (ref === 'debu' ? 12 : 0) + Math.sin(t * 0.7 + i) * 30) % W;
            const py = ref === 'bintang' ? R(i, 'y') * H * 0.45 : (R(i, 'y') * H - t * (ref === 'debu' ? 18 : 10) + H) % H;
            const tw = 0.35 + 0.65 * Math.abs(Math.sin(t * (1 + R(i, 's') * 2) + i));
            const r = ref === 'debu' ? 2 + R(i, 'r') * 3 : ref === 'kunang' ? 4 + R(i, 'r') * 4 : 1.5 + R(i, 'r') * 2.5;
            const c = ref === 'kunang' ? '#f7f08a' : ref === 'bintang' ? '#ffffff' : '#fff6dd';
            return <circle key={i} cx={px} cy={py} r={r} fill={c} opacity={tw * (ref === 'debu' ? 0.55 : 0.9)}
              style={ref === 'kunang' ? {filter: 'drop-shadow(0 0 6px #f7f08a)'} : undefined} />;
          })}
        </svg>
      );
    }
    case 'hujan':
      return (
        <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
          {Array.from({length: 90}, (_, i) => {
            const px = R(i, 'x') * (W + 200) - 100;
            const py = (R(i, 'y') * H + t * 1900 * (0.8 + R(i, 's') * 0.4)) % (H + 120) - 60;
            return <line key={i} x1={px} y1={py} x2={px - 14} y2={py + 60} stroke="#cfe3ff" strokeWidth={3} opacity={0.45} strokeLinecap="round" />;
          })}
        </svg>
      );
    case 'kabut_bawah':
      // Kabut tipis hanya di sepertiga bawah, tidak menutupi tokoh.
      return (
        <div style={{position: 'absolute', left: -200, right: -200, top: H * 0.68, height: H * 0.2,
          background: 'radial-gradient(ellipse at center, rgba(230,230,255,0.28), rgba(230,230,255,0) 70%)',
          transform: `translateX(${Math.sin(t * 0.4) * 60}px)`}} />
      );
    case 'garis_kaget':
      return (
        <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
          {Array.from({length: 10}, (_, i) => {
            const a = (i / 10) * Math.PI * 2 + 0.3;
            const pulse = 1 + 0.12 * Math.sin(t * 18 + i);
            const r1 = 150 * scale * pulse, r2 = 230 * scale * pulse;
            return <line key={i} x1={x + Math.cos(a) * r1} y1={y + Math.sin(a) * r1} x2={x + Math.cos(a) * r2} y2={y + Math.sin(a) * r2}
              stroke="#141414" strokeWidth={10} strokeLinecap="round" />;
          })}
        </svg>
      );
    case 'keringat': {
      const fall = (t * 120) % 140;
      return (
        <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
          <path transform={`translate(${x} ${y + fall}) scale(${scale})`} d="M0 -34 C 14 -10 20 4 20 14 A20 20 0 0 1 -20 14 C -20 4 -14 -10 0 -34 Z"
            fill="#8fd3ff" stroke="#141414" strokeWidth={6} opacity={1 - fall / 160} />
        </svg>
      );
    }
    case 'tanda_tanya':
      return (
        <div style={{position: 'absolute', left: x, top: y, transform: `translate(-50%,-100%) translateY(${Math.sin(t * 3) * 16}px) rotate(${Math.sin(t * 2) * 6}deg) scale(${scale})`,
          fontFamily: 'Poppins', fontWeight: 800, fontSize: 260, color: '#fff', WebkitTextStroke: '14px #141414', paintOrder: 'stroke fill', lineHeight: 1}}>?</div>
      );
    case 'asap':
      return (
        <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
          {Array.from({length: 7}, (_, i) => {
            const ph = ((t * 0.5 + i / 7) % 1);
            return <circle key={i} cx={x + Math.sin(ph * 6 + i) * 30 * scale} cy={y - ph * 420 * scale} r={(30 + ph * 70) * scale}
              fill="#d9d4cc" stroke="#141414" strokeWidth={5} opacity={0.75 * (1 - ph)} />;
          })}
        </svg>
      );
    case 'percikan':
      return (
        <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
          {Array.from({length: 14}, (_, i) => {
            const ph = ((t * 1.6 + R(i, 'p')) % 1);
            const a = R(i, 'a') * Math.PI * 2, d = ph * 220 * scale;
            return <circle key={i} cx={x + Math.cos(a) * d} cy={y + Math.sin(a) * d + ph * ph * 120} r={6 * (1 - ph) + 2} fill="#ffd44d" opacity={1 - ph} />;
          })}
        </svg>
      );
    default:
      return null;
  }
};
