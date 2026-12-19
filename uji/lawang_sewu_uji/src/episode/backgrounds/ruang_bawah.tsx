import React from 'react';
import type {AssetProps} from '../../engine/types';

// Ruang bawah tanah Lawang Sewu: lorong beton berkubah rendah, pilar berlumut hijau pucat, genangan air tipis,
// cahaya biru dingin. Banyak varian shot (pose) dari ruang yang sama:
// teralis_tangga · tangga_turun · air · celah_pintu · lampu · embun · lorong · riak · pilar · gelap
// drainase · pipa · bayang_pintu · gembok · celah_mata · jejak · pintu_tutup
const INK = '#05080c';
const CON = '#4a5358', CON_D = '#2c3438', CON_L = '#6a757a', MOSS = '#6f8f6a', MOSS_D = '#3d5a40', WATER = '#0c1a24', BLUE = '#6fa8dc', RUST = '#6b3a22';

// lorong berkubah simetris menuju titik hilang (vx, vy), dipakai beberapa varian
const Tunnel: React.FC<{vx?: number; vy?: number; frame: number; lamp?: number}> = ({vx = 540, vy = 900, frame, lamp = 0}) => {
  const rings = [0, 1, 2, 3, 4, 5, 6];
  return (
    <g>
      <rect width="1080" height="1920" fill="#06090d" />
      {rings.map((i) => {
        const k = Math.pow(0.68, i); const w = 1000 * k; const h = 1500 * k; const x = vx - w / 2; const y = vy - h * 0.62;
        return (
          <g key={i}>
            <path d={`M${x} ${y + h} V${y + w / 2} A${w / 2} ${w / 2 * 0.8} 0 0 1 ${x + w} ${y + w / 2} V${y + h}`} fill="none" stroke={i % 2 ? CON_D : CON} strokeWidth={70 * k + 4} />
            <rect x={x - 30 * k} y={y + w / 2} width={60 * k + 6} height={h - w / 2} fill={CON} stroke={INK} strokeWidth={6 * k + 2} />
            <rect x={x + w - 30 * k} y={y + w / 2} width={60 * k + 6} height={h - w / 2} fill={CON_D} stroke={INK} strokeWidth={6 * k + 2} />
            <path d={`M${x - 30 * k} ${y + h - 300 * k} q${40 * k} ${-60 * k} ${60 * k} ${-200 * k}`} stroke={MOSS} strokeWidth={24 * k + 2} fill="none" opacity="0.6" />
          </g>
        );
      })}
      {/* genangan air memantulkan */}
      <path d={`M0 1920 L${vx - 40} ${vy + 320} L${vx + 40} ${vy + 320} L1080 1920 Z`} fill={WATER} />
      {Array.from({length: 6}, (_, i) => <line key={i} x1={vx - 300 + i * 120 + Math.sin(frame / 20 + i) * 10} y1={1300 + i * 90} x2={vx - 200 + i * 120} y2={1300 + i * 90} stroke={BLUE} strokeWidth="3" opacity="0.25" />)}
      {lamp > 0 && <circle cx={vx} cy={vy - 200} r={140} fill="#f2c45a" opacity={0.12 * lamp} />}
    </g>
  );
};

const Bars: React.FC<{gap?: number; y0?: number; y1?: number; thick?: number}> = ({gap = 130, y0 = -20, y1 = 1940, thick = 34}) => (
  <g>
    {Array.from({length: Math.ceil(1080 / gap) + 1}, (_, i) => (
      <g key={i}>
        <rect x={i * gap - thick / 2} y={y0} width={thick} height={y1 - y0} fill="#2e2219" stroke={INK} strokeWidth="8" />
        <path d={`M${i * gap - 6} ${300 + (i % 3) * 200} q10 40 0 90`} stroke={RUST} strokeWidth="9" fill="none" />
      </g>
    ))}
    <rect x="-20" y="380" width="1120" height="40" fill="#2e2219" stroke={INK} strokeWidth="8" />
    <rect x="-20" y="1500" width="1120" height="40" fill="#2e2219" stroke={INK} strokeWidth="8" />
  </g>
);

const RuangBawah: React.FC<AssetProps> = ({frame, pose = 'lorong', durationInFrames}) => {
  const t = frame / 30;
  const flick = Math.sin(t * 17) > 0.8 ? 0.25 : Math.sin(t * 3) > -0.9 ? 1 : 0.5;
  const S = (c: React.ReactNode) => <svg width={1080} height={1920} viewBox="0 0 1080 1920">{c}</svg>;

  switch (pose) {
    case 'teralis_tangga':
      return S(<>
        <rect width="1080" height="1920" fill="#0a0f14" />
        {Array.from({length: 10}, (_, i) => { const y = 700 + i * 120; const half = 200 + i * 40;
          return <rect key={i} x={540 - half} y={y} width={half * 2} height="40" fill={i < 3 ? '#151b20' : CON_D} stroke={INK} strokeWidth="6" />; })}
        <path d="M340 700 Q540 560 740 700 L740 580 L340 580 Z" fill="#020406" />
        <path d="M100 1920 L340 700 L740 700 L980 1920 Z" fill="#000" opacity="0.35" />
        <Bars gap={150} thick={40} />
      </>);
    case 'tangga_turun':
      return S(<>
        <rect width="1080" height="1920" fill="#05080b" />
        <path d="M0 0 L380 700 L380 1100 L0 1920 Z" fill={CON_D} stroke={INK} strokeWidth="10" />
        <path d="M1080 0 L700 700 L700 1100 L1080 1920 Z" fill="#232a2e" stroke={INK} strokeWidth="10" />
        {Array.from({length: 8}, (_, i) => { const k = 1 - i / 8; const y = 1920 - i * 110 - 60; const half = 150 + 380 * k;
          return <g key={i}><rect x={540 - half} y={y} width={half * 2} height={70 * k + 14} fill={i % 2 ? '#3e474c' : '#465055'} stroke={INK} strokeWidth="6" />
            <path d={`M${540 - half + 40} ${y + 8} q60 10 120 0`} stroke={MOSS} strokeWidth="6" opacity="0.5" fill="none" /></g>; })}
        <rect x="380" y="700" width="320" height="400" fill={WATER} />
        {Array.from({length: 4}, (_, i) => <line key={i} x1={420 + i * 60} y1={820 + i * 70} x2={480 + i * 60} y2={820 + i * 70} stroke={BLUE} strokeWidth="3" opacity="0.35" />)}
        <path d="M380 700 L120 1920 L960 1920 L700 700 Z" fill={BLUE} opacity="0.05" />
      </>);
    case 'air':
      return S(<>
        <rect width="1080" height="1920" fill="#040a10" />
        {/* pantulan langit-langit beton (lengkung terbalik) bergoyang di air */}
        {[0, 1, 2, 3].map((i) => (
          <path key={i} d={`M${100 + i * 30} ${600 + i * 300} Q540 ${900 + i * 300 + Math.sin(t * 1.2 + i) * 20} ${980 - i * 30} ${600 + i * 300}`} stroke={CON} strokeWidth={50 - i * 8} fill="none" opacity={0.4 - i * 0.06} />
        ))}
        {Array.from({length: 30}, (_, i) => <line key={i} x1={(i * 97) % 1080} y1={200 + i * 58} x2={(i * 97) % 1080 + 60 + Math.sin(t + i) * 20} y2={200 + i * 58} stroke={BLUE} strokeWidth="3" opacity="0.3" />)}
        <circle cx={540 + Math.sin(t * 0.5) * 30} cy={700} r={60} fill="#cfe2f2" opacity="0.08" />
      </>);
    case 'celah_pintu':
      return S(<>
        <Tunnel frame={frame} />
        {/* daun pintu besi kiri & kanan, celah sempit di tengah */}
        <rect x="-20" y="-20" width="470" height="1960" fill="#20262b" stroke={INK} strokeWidth="14" />
        <rect x="630" y="-20" width="470" height="1960" fill="#1b2025" stroke={INK} strokeWidth="14" />
        {[200, 700, 1200, 1700].map((y) => <g key={y}><circle cx="400" cy={y} r="14" fill={CON_L} /><circle cx="680" cy={y} r="14" fill={CON_L} /></g>)}
        <path d="M120 300 q20 200 -10 400 M900 900 q-30 200 10 380" stroke={RUST} strokeWidth="16" fill="none" opacity="0.7" />
      </>);
    case 'lampu':
      return S(<>
        <Tunnel frame={frame} lamp={flick} />
        <line x1="540" y1="0" x2="540" y2="560" stroke="#111" strokeWidth="6" />
        <path d="M490 560 L590 560 L560 610 L520 610 Z" fill="#2b2b2b" stroke={INK} strokeWidth="5" />
        <circle cx="540" cy="620" r="22" fill="#ffd36a" opacity={flick} />
        <path d="M540 620 L300 1500 L780 1500 Z" fill="#f2c45a" opacity={0.13 * flick} />
        <ellipse cx="540" cy="1520" rx="260" ry="50" fill="#f2c45a" opacity={0.18 * flick} />
      </>);
    case 'embun':
      return S(<>
        <rect width="1080" height="1920" fill={CON_D} />
        {Array.from({length: 14}, (_, r) => <line key={r} x1="0" y1={r * 140} x2="1080" y2={r * 140 + 30} stroke="#252c30" strokeWidth="6" />)}
        <path d="M300 0 L360 300 L320 520 L420 800 L380 1100 L470 1400 L430 1920" stroke={INK} strokeWidth="14" fill="none" strokeLinejoin="round" />
        <path d="M360 300 l120 60 M420 800 l-140 80 M470 1400 l130 40" stroke={INK} strokeWidth="8" />
        <path d="M600 1500 q200 -120 480 -60 V1920 H600 Z" fill={MOSS_D} />
        {Array.from({length: 46}, (_, i) => {
          const x = (i * 211) % 1080; const y = (i * 137) % 1700 + 60; const drip = ((frame * 0.6 + i * 40) % 200) * (i % 5 === 0 ? 1 : 0);
          return <g key={i}><ellipse cx={x} cy={y + drip} rx={7 + (i % 3) * 3} ry={9 + (i % 3) * 3} fill="#bcd6e8" opacity="0.5" />
            <ellipse cx={x - 2} cy={y + drip - 3} rx="2" ry="3" fill="#fff" opacity="0.7" /></g>;
        })}
      </>);
    case 'riak':
      return S(<>
        <rect width="1080" height="1920" fill="#03070c" />
        {[0, 1, 2, 3, 4].map((i) => {
          const r = ((frame * 4 + i * 90) % 450);
          return <ellipse key={i} cx="540" cy="1000" rx={r * 1.6} ry={r * 0.55} fill="none" stroke={BLUE} strokeWidth="5" opacity={Math.max(0, 0.5 - r / 900)} />;
        })}
        <path d="M0 400 Q540 520 1080 400" stroke={CON} strokeWidth="40" fill="none" opacity="0.25" />
      </>);
    case 'pilar':
      return S(<>
        <Tunnel vx={680} frame={frame} />
        <rect x="560" y="700" width="460" height="900" fill={CON_D} opacity="0.9" />
        <path d="M560 1500 h460" stroke={INK} strokeWidth="6" />
      </>);
    case 'gelap':
      return S(<>
        <defs><radialGradient id="rbg" cx="0.5" cy="0.42" r="0.6"><stop offset="0" stopColor="#1e3a3a" /><stop offset="1" stopColor="#020406" /></radialGradient></defs>
        <rect width="1080" height="1920" fill="url(#rbg)" />
        <path d="M0 0 h1080 v260 Q540 360 0 260 Z" fill="#0c1418" opacity="0.8" />
      </>);
    case 'drainase':
      return S(<>
        <rect width="1080" height="1920" fill="#0b1015" />
        <path d="M0 300 Q540 120 1080 300 V1300 H0 Z" fill={CON} stroke={INK} strokeWidth="12" />
        <path d="M120 1300 L960 1300 L1080 1920 L0 1920 Z" fill="#30383c" />
        {/* saluran air di tengah lantai */}
        <path d="M440 1300 L640 1300 L760 1920 L320 1920 Z" fill={WATER} stroke={INK} strokeWidth="8" />
        {Array.from({length: 5}, (_, i) => <line key={i} x1={430 + i * 30} y1={1400 + i * 100} x2={500 + i * 30} y2={1400 + i * 100} stroke={BLUE} strokeWidth="3" opacity="0.35" />)}
        {[200, 540, 880].map((x) => <path key={x} d={`M${x - 120} 1300 V520 A120 120 0 0 1 ${x + 120} 520 V1300`} fill="#121a20" stroke={INK} strokeWidth="10" />)}
        {/* lampu kerja redup tergantung */}
        <line x1="540" y1="160" x2="540" y2="380" stroke="#111" strokeWidth="5" />
        <circle cx="540" cy="400" r="20" fill="#f2d48a" opacity={0.9 * flick} />
        <circle cx="540" cy="400" r="320" fill="#f2c45a" opacity={0.08 * flick} />
      </>);
    case 'pipa':
      return S(<>
        <rect width="1080" height="1920" fill="#5a3a30" />
        {Array.from({length: 40}, (_, r) => Array.from({length: 6}, (_, c) => (
          <rect key={`${r}-${c}`} x={c * 200 - (r % 2 ? 100 : 0)} y={r * 50} width="192" height="44" fill={(r + c) % 4 ? '#5e3e32' : '#4c3128'} stroke="#2a1a14" strokeWidth="5" />
        )))}
        <rect x="560" y="320" width="360" height="260" fill="#14191d" stroke={INK} strokeWidth="12" />
        {Array.from({length: 6}, (_, i) => <line key={i} x1="560" y1={350 + i * 40} x2="920" y2={350 + i * 40} stroke="#3a4147" strokeWidth="10" />)}
        <path d="M-20 820 H700 Q780 820 780 900 V1920" stroke={INK} strokeWidth="96" fill="none" />
        <path d="M-20 820 H700 Q780 820 780 900 V1920" stroke="#4e4a44" strokeWidth="76" fill="none" />
        <path d="M-20 1100 H360 Q420 1100 420 1160 V1920" stroke={INK} strokeWidth="66" fill="none" />
        <path d="M-20 1100 H360 Q420 1100 420 1160 V1920" stroke="#5a5048" strokeWidth="48" fill="none" />
        {[200, 500, 780].map((x) => <rect key={x} x={x - 14} y="790" width="28" height="60" fill="#3a3732" stroke={INK} strokeWidth="5" />)}
        <path d="M100 830 q40 20 80 0 M600 1110 q-30 30 -60 0" stroke={RUST} strokeWidth="14" fill="none" />
        <path d="M0 1500 q300 -100 600 0 q300 80 480 0 V1920 H0 Z" fill={MOSS_D} opacity="0.85" />
      </>);
    case 'bayang_pintu':
      return S(<>
        <rect width="1080" height="1920" fill="#262d32" />
        {Array.from({length: 9}, (_, i) => <g key={i}><rect x="0" y={i * 220} width="1080" height="200" fill={i % 2 ? '#353d42' : '#3c4449'} /><line x1="0" y1={i * 220 + 200} x2="1080" y2={i * 220 + 200} stroke={INK} strokeWidth="10" /></g>)}
        {/* bayangan teralis pintu memanjang diagonal di anak tangga */}
        <g transform="skewX(-25)">
          {Array.from({length: 9}, (_, i) => <rect key={i} x={300 + i * 110} y="0" width="34" height="1920" fill="#0a0d10" opacity="0.75" />)}
          <rect x="250" y="520" width="1100" height="36" fill="#0a0d10" opacity="0.75" />
          <rect x="250" y="1300" width="1100" height="36" fill="#0a0d10" opacity="0.75" />
        </g>
        <path d="M0 0 L1080 0 L1080 600 Z" fill="#c9a86a" opacity="0.07" />
      </>);
    case 'gembok':
      return S(<>
        <rect width="1080" height="1920" fill="#0d1216" />
        <Bars gap={260} thick={60} />
        {/* rantai melintang */}
        {Array.from({length: 9}, (_, i) => <ellipse key={i} cx={60 + i * 120} cy={820 + Math.sin(i) * 10} rx="70" ry="34" fill="none" stroke={RUST} strokeWidth="22" transform={`rotate(${i % 2 ? 0 : 90} ${60 + i * 120} 820)`} />)}
        {/* gembok besar */}
        <g transform={`rotate(${Math.sin(t * 1.5) * 3} 540 840)`}>
          <path d="M440 900 V780 A100 100 0 0 1 640 780 V900" stroke="#5a5a5a" strokeWidth="44" fill="none" />
          <path d="M440 900 V780 A100 100 0 0 1 640 780 V900" stroke={INK} strokeWidth="8" fill="none" />
          <rect x="370" y="880" width="340" height="300" rx="40" fill="#4a3a2a" stroke={INK} strokeWidth="12" />
          <rect x="390" y="900" width="300" height="60" rx="20" fill="#5e4a34" />
          <circle cx="540" cy="1020" r="26" fill={INK} /><rect x="530" y="1030" width="20" height="70" fill={INK} />
          <path d="M400 1100 q60 20 120 -10" stroke={RUST} strokeWidth="14" fill="none" />
        </g>
      </>);
    case 'celah_mata': {
      const glow = 0.6 + 0.4 * Math.sin(t * 5);
      const blink = frame % 70 > 66;
      return S(<>
        <rect width="1080" height="1920" fill="#010204" />
        <defs><radialGradient id="rbm" cx="0.5" cy="0.46" r="0.3"><stop offset="0" stopColor="#0e1a20" /><stop offset="1" stopColor="#010204" /></radialGradient></defs>
        <rect x="380" y="0" width="320" height="1920" fill="url(#rbm)" />
        {!blink && [490, 590].map((x) => <g key={x}><ellipse cx={x} cy="880" rx="34" ry="16" fill="#ff2a1a" opacity={0.25 * glow} /><ellipse cx={x} cy="880" rx="14" ry="7" fill="#ff3a22" opacity={glow} /></g>)}
        <rect x="-20" y="-20" width="420" height="1960" fill="#1b2025" stroke={INK} strokeWidth="14" />
        <rect x="680" y="-20" width="420" height="1960" fill="#161a1f" stroke={INK} strokeWidth="14" />
        {[420, 540, 660].map((x) => <rect key={x} x={x - 14} y="-20" width="28" height="1960" fill="#2e2219" stroke={INK} strokeWidth="6" />)}
      </>);
    }
    case 'jejak': {
      const d = durationInFrames ?? 120;
      const shown = Math.min(4, Math.floor((frame / d) * 6));
      return S(<>
        <rect width="1080" height="1920" fill="#2d3438" />
        {[0, 1, 2].map((i) => <g key={i}><rect x="0" y={300 + i * 520} width="1080" height="480" fill={i % 2 ? '#353d42' : '#3c4449'} /><rect x="0" y={780 + i * 520} width="1080" height="40" fill="#1c2124" /></g>)}
        {Array.from({length: shown}, (_, i) => {
          const x = i % 2 ? 620 : 420; const y = 1500 - i * 300;
          return <g key={i} opacity={Math.min(1, (frame / d) * 6 - i)}>
            <ellipse cx={x} cy={y} rx="70" ry="120" fill="#1a2830" opacity="0.8" />
            {[0, 1, 2, 3, 4].map((k) => <circle key={k} cx={x - 46 + k * 23} cy={y - 140 - (k === 0 ? 0 : k * 2)} r={16 - k * 2} fill="#1a2830" opacity="0.8" />)}
            <ellipse cx={x + 12} cy={y - 30} rx="14" ry="30" fill="#9cc6ea" opacity="0.25" />
          </g>;
        })}
        <path d="M0 0 L1080 0 L1080 400 Q540 200 0 400 Z" fill="#6fa8dc" opacity="0.12" />
      </>);
    }
    case 'pintu_tutup':
      return S(<>
        <Tunnel frame={frame} />
        <rect x="140" y="300" width="800" height="1400" fill="#1d2328" stroke={INK} strokeWidth="18" />
        {Array.from({length: 7}, (_, i) => <rect key={i} x={190 + i * 115} y="320" width="30" height="1360" fill="#2e2219" stroke={INK} strokeWidth="6" />)}
        <rect x="140" y="760" width="800" height="40" fill="#2e2219" stroke={INK} strokeWidth="8" />
        <rect x="140" y="1240" width="800" height="40" fill="#2e2219" stroke={INK} strokeWidth="8" />
        <g transform={`rotate(${Math.sin(t * 6) * 14 * Math.exp(-t * 0.8)} 540 780)`}>
          {Array.from({length: 7}, (_, i) => <ellipse key={i} cx="540" cy={800 + i * 56} rx="26" ry="34" fill="none" stroke={RUST} strokeWidth="14" />)}
        </g>
        <rect x="0" y="1700" width="1080" height="220" fill={WATER} />
      </>);
    default:
      return S(<Tunnel frame={frame} />);
  }
};
export default RuangBawah;
