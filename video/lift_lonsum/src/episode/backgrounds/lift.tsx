import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#0c0c0e';
const KUNINGAN = '#b8923a', KUNINGAN_D = '#7a5e22', BESI = '#6a6e72', BESI_D = '#3e4246', KARAT = '#8a5a2a';

// Lift sangkar besi kuno Gedung Lonsum: pintu lipat teralis besi (kisi belah ketupat), sangkar besi, kabel baja,
// panel & jarum penunjuk lantai kuningan. pose: teralis_lift | sangkar | kabel | pintu_lipat | jarum | jarum_satu
// | celah_dalam | gelap_dalam | gembok | sangkar_turun | tombol

// teralis lipat (kisi X) di area x..x+w
export const Kisi: React.FC<{x: number; y: number; w: number; h: number; n: number; s?: number; c?: string}> = ({x, y, w, h, n, s = 1, c = BESI_D}) => {
  const step = w / n;
  return (
    <g>
      {Array.from({length: n + 1}, (_, i) => <rect key={i} x={x + i * step - 6 * s} y={y} width={12 * s} height={h} fill={c} stroke={INK} strokeWidth={3 * s} />)}
      {Array.from({length: n}, (_, i) => Array.from({length: Math.ceil(h / (step * 1.6))}, (_, j) => {
        const yy = y + j * step * 1.6;
        return <g key={`${i}-${j}`}><line x1={x + i * step} y1={yy} x2={x + (i + 1) * step} y2={yy + step * 1.6} stroke={c} strokeWidth={7 * s} /><line x1={x + (i + 1) * step} y1={yy} x2={x + i * step} y2={yy + step * 1.6} stroke={c} strokeWidth={7 * s} /></g>;
      }))}
      <rect x={x} y={y} width={w} height={16 * s} fill={c} stroke={INK} strokeWidth={3 * s} />
      <rect x={x} y={y + h - 16 * s} width={w} height={16 * s} fill={c} stroke={INK} strokeWidth={3 * s} />
    </g>
  );
};
// penunjuk lantai kuningan setengah lingkaran
const Dial: React.FC<{cx: number; cy: number; r: number; val: number}> = ({cx, cy, r, val}) => {
  const ang = (v: number) => Math.PI + (v - 1) / 4 * Math.PI; // 1 kiri .. 5 kanan
  return (
    <g>
      <path d={`M${cx - r - 30} ${cy + 40} V${cy} A${r + 30} ${r + 30} 0 0 1 ${cx + r + 30} ${cy} V${cy + 40} Z`} fill={KUNINGAN_D} stroke={INK} strokeWidth="10" />
      <path d={`M${cx - r} ${cy} A${r} ${r} 0 0 1 ${cx + r} ${cy} Z`} fill="#e8dcb8" stroke={INK} strokeWidth="8" />
      {[1, 2, 3, 4, 5].map((v) => { const a = ang(v); return <text key={v} x={cx + Math.cos(a) * r * 0.78} y={cy + Math.sin(a) * r * 0.78 + r * 0.07} textAnchor="middle" fontFamily="Georgia, serif" fontWeight="700" fontSize={r * 0.2} fill="#2a1e0e">{v}</text>; })}
      <line x1={cx} y1={cy} x2={cx + Math.cos(ang(val)) * r * 0.62} y2={cy + Math.sin(ang(val)) * r * 0.62} stroke="#2a1e0e" strokeWidth={r * 0.045} strokeLinecap="round" />
      <circle cx={cx} cy={cy} r={r * 0.07} fill={KUNINGAN} stroke={INK} strokeWidth="5" />
    </g>
  );
};
const Sangkar: React.FC<{x: number; y: number; w: number; h: number; lit?: number}> = ({x, y, w, h, lit = 0}) => (
  <g>
    <rect x={x} y={y} width={w} height={h} fill="#16140e" stroke={INK} strokeWidth="10" />
    {lit > 0 && <rect x={x} y={y} width={w} height={h} fill="#e8c060" opacity={0.15 * lit} />}
    {Array.from({length: 9}, (_, i) => <line key={i} x1={x + (i + 1) * w / 10} y1={y} x2={x + (i + 1) * w / 10} y2={y + h} stroke={BESI} strokeWidth="6" />)}
    <rect x={x - 20} y={y - 30} width={w + 40} height="40" fill={BESI} stroke={INK} strokeWidth="8" />
    <rect x={x - 20} y={y + h - 10} width={w + 40} height="40" fill={BESI} stroke={INK} strokeWidth="8" />
    <path d={`M${x + w / 2} ${y - 30} V${y - 400}`} stroke="#8a8e92" strokeWidth="10" />
  </g>
);

const Lift: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const m = pose ?? 'teralis_lift';
  const T = f / Math.max(1, D);
  const svg = (c: React.ReactNode) => <svg width={1080} height={1920} viewBox="0 0 1080 1920">{c}</svg>;
  const dinding = <><rect width="1080" height="1920" fill="#4a463e" />{Array.from({length: 12}, (_, i) => <line key={i} x1="0" y1={i * 170} x2="1080" y2={i * 170} stroke="#3a362e" strokeWidth="6" />)}</>;

  if (m === 'teralis_lift') return svg(<>
    {dinding}
    <rect x="160" y="420" width="760" height="1180" fill="#0c0b08" stroke={INK} strokeWidth="12" />
    <Kisi x={180} y={440} w={720} h={1140} n={6} c="#4a4038" />
    {[[260, 600], [700, 900], [420, 1300], [820, 1400], [300, 1100]].map(([x, y], i) => <ellipse key={i} cx={x} cy={y} rx="30" ry="14" fill={KARAT} opacity="0.85" />)}
    <Dial cx={540} cy={300} r={170} val={1 + Math.sin(f / 50) * 0.05} />
    <rect width="1080" height="1920" fill="#000" opacity="0.2" />
  </>);

  if (m === 'pintu_lipat' || m === 'gembok') {
    const gem = m === 'gembok';
    return svg(<>
      {dinding}
      <rect x="140" y="300" width="800" height="1400" fill="#0a0907" stroke={INK} strokeWidth="14" />
      <rect x="110" y="260" width="860" height="60" fill={KUNINGAN_D} stroke={INK} strokeWidth="10" />
      <Kisi x={160} y={320} w={370} h={1360} n={4} s={gem ? 1.4 : 1} />
      <Kisi x={550} y={320} w={370} h={1360} n={4} s={gem ? 1.4 : 1} />
      <rect x="530" y="320" width="20" height="1360" fill="#000" />
      {/* gagang kuningan */}
      <rect x="490" y="920" width="30" height="160" rx="12" fill={KUNINGAN} stroke={INK} strokeWidth="6" />
      <rect x="560" y="920" width="30" height="160" rx="12" fill={KUNINGAN} stroke={INK} strokeWidth="6" />
      {gem && <g transform={`rotate(${Math.sin(f / 20) * 4} 540 960)`}>
        {Array.from({length: 7}, (_, i) => <ellipse key={i} cx={505 + i * 12} cy={960 + Math.abs(i - 3) * 22} rx="16" ry="10" fill="none" stroke="#8a8e92" strokeWidth="6" />)}
        <rect x="500" y="1050" width="80" height="70" rx="10" fill={KUNINGAN} stroke={INK} strokeWidth="7" />
        <path d="M515 1052 V1025 A25 25 0 0 1 565 1025 V1052" stroke="#8a8e92" strokeWidth="11" fill="none" />
        <circle cx="540" cy="1085" r="8" fill="#2a1e0e" />
      </g>}
      {gem && <rect width="1080" height="1920" fill="#000" opacity="0.1" />}
      <rect width="1080" height="1920" fill="#000" opacity="0.2" />
    </>);
  }

  if (m === 'sangkar' || m === 'sangkar_turun') {
    const turun = m === 'sangkar_turun';
    const y = turun ? 500 + Math.min(1, T * 1.4) * 520 + (T > 0.7 ? Math.sin(f * 0.8) * 3 * (1 - T) : 0) : 1020;
    return svg(<>
      <rect width="1080" height="1920" fill="#08080a" />
      {/* poros lift */}
      <rect x="200" y="0" width="680" height="1920" fill="#141416" />
      {[0, 640, 1280].map((yy) => <rect key={yy} x="200" y={yy + 560} width="680" height="40" fill="#2a2a2e" />)}
      <Sangkar x={290} y={y} w={500} h={560} />
      {/* teralis lantai dasar di depan */}
      <Kisi x={180} y={980} w={720} h={700} n={6} c="#3a3430" />
      <rect x="0" y="1680" width="1080" height="240" fill="#1a1612" />
      <rect width="1080" height="1920" fill="#000" opacity="0.25" />
    </>);
  }

  if (m === 'kabel') {
    const vib = Math.sin(f * 1.4) * (2 + T * 4);
    return svg(<>
      <rect width="1080" height="1920" fill="#0c0c0e" />
      {/* katrol besar di atas */}
      <g transform={`rotate(${f * 0.8} 540 160)`}>
        <circle cx="540" cy="160" r="300" fill="#2a2a2e" stroke={INK} strokeWidth="14" />
        <circle cx="540" cy="160" r="240" fill="none" stroke="#4a4a50" strokeWidth="20" />
        {[0, 60, 120, 180, 240, 300].map((a) => <line key={a} x1="540" y1="160" x2={540 + Math.cos(a * Math.PI / 180) * 230} y2={160 + Math.sin(a * Math.PI / 180) * 230} stroke="#3a3a40" strokeWidth="26" />)}
        <circle cx="540" cy="160" r="50" fill={BESI} stroke={INK} strokeWidth="8" />
      </g>
      {/* kabel baja tebal */}
      {[380, 470, 560, 650].map((x, i) => <g key={x} transform={`translate(${vib * (i % 2 ? 1 : -1)} 0)`}>
        <rect x={x - 18} y="300" width="36" height="1620" fill="#5a5e62" stroke={INK} strokeWidth="6" />
        {Array.from({length: 40}, (_, j) => <line key={j} x1={x - 18} y1={300 + j * 42 + ((f * 3) % 42)} x2={x + 18} y2={326 + j * 42 + ((f * 3) % 42)} stroke="#3a3e42" strokeWidth="5" />)}
        <rect x={x - 6} y="300" width="8" height="1620" fill="#a8acb0" opacity="0.4" />
      </g>)}
      <ellipse cx="540" cy="700" rx="500" ry="400" fill="#e8c060" opacity="0.05" />
    </>);
  }

  if (m === 'jarum' || m === 'jarum_satu') {
    const val = m === 'jarum' ? 1 + Math.min(3, T * 3.6) : 1 + Math.sin(f * 0.9) * 0.06;
    return svg(<>
      {dinding}
      <rect x="140" y="560" width="800" height="560" rx="20" fill="#2a2620" stroke={INK} strokeWidth="12" />
      <Dial cx={540} cy={980} r={330} val={val} />
      <ellipse cx="540" cy="800" rx="500" ry="400" fill="#e8c060" opacity="0.08" />
      <path d="M300 760 Q420 680 560 690" stroke="#fff6d8" strokeWidth="12" fill="none" opacity="0.25" />
      <rect width="1080" height="1920" fill="#000" opacity="0.2" />
    </>);
  }

  if (m === 'celah_dalam' || m === 'gelap_dalam') {
    const gelap = m === 'gelap_dalam';
    const flick = 0.85 + 0.15 * Math.sin(f / 4) * (Math.floor(f / 30) % 5 === 0 ? 3 : 0.2);
    return svg(<>
      {/* bagian dalam sangkar lift */}
      <rect width="1080" height="1920" fill="#1e1a12" />
      <rect x="60" y="200" width="960" height="1400" fill="#3a2a1a" stroke={INK} strokeWidth="10" />
      {[300, 620, 940].map((y) => <rect key={y} x="90" y={y} width="900" height="280" fill="#4a3622" stroke={INK} strokeWidth="6" />)}
      <rect x="800" y="700" width="140" height="300" rx="10" fill={KUNINGAN_D} stroke={INK} strokeWidth="6" />
      {[0, 1, 2, 3, 4].map((i) => <circle key={i} cx="870" cy={740 + i * 52} r="18" fill={KUNINGAN} stroke={INK} strokeWidth="4" />)}
      <rect y="1600" width="1080" height="320" fill="#2a2016" />
      <circle cx="540" cy="230" r="40" fill="#ffd76a" opacity={gelap ? 0.2 : flick} />
      <ellipse cx="540" cy="700" rx="520" ry="700" fill="#e8c060" opacity={gelap ? 0.03 : 0.12 * flick} />
      <rect width="1080" height="1920" fill="#000" opacity={gelap ? 0.7 : 0.25} />
    </>);
  }

  if (m === 'tombol') {
    const on = Math.max(0, Math.min(1, (T - 0.3) * 5));
    return svg(<>
      <rect width="1080" height="1920" fill="#1a160e" />
      <rect x="200" y="260" width="680" height="1300" rx="30" fill={KUNINGAN_D} stroke={INK} strokeWidth="14" />
      <rect x="230" y="290" width="620" height="1240" rx="20" fill="none" stroke={KUNINGAN} strokeWidth="6" />
      {[5, 4, 3, 2, 1].map((n, i) => {
        const lit = n === 5 ? on : 0;
        return <g key={n}>
          <circle cx="540" cy={420 + i * 230} r="86" fill={KUNINGAN} stroke={INK} strokeWidth="9" />
          <circle cx="540" cy={420 + i * 230} r="64" fill={lit > 0 ? `rgb(${Math.round(120 + 135 * lit)},40,30)` : '#d8c890'} stroke={INK} strokeWidth="6" />
          {lit > 0 && <circle cx="540" cy={420 + i * 230} r="150" fill="#ff2a1a" opacity={0.3 * lit} />}
          <text x="540" y={420 + i * 230 + 24} textAnchor="middle" fontFamily="Georgia, serif" fontWeight="700" fontSize="70" fill={lit > 0.5 ? '#ffe0d0' : '#2a1e0e'}>{n}</text>
        </g>;
      })}
      {Array.from({length: 20}, (_, i) => <circle key={i} cx={230 + ((i * 131) % 620)} cy={300 + ((i * 197) % 1240)} r="5" fill="#5a4a2a" opacity="0.6" />)}
      <rect width="1080" height="1920" fill="#000" opacity="0.15" />
    </>);
  }
  return svg(<rect width="1080" height="1920" fill="#000" />);
};
export default Lift;
