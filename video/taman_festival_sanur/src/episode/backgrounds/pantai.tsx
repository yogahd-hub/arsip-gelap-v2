import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#0a0e0c';
const LUMUT = '#4f7a3a', BIRU = '#0e2a44', BIRU_L = '#2a5a80', PASIR = '#8a7e66', KARAT = '#8a4a22';

// Pantai Sanur di sisi taman terbengkalai: pasir, ombak biru gelap, semak pantai, gerbang tua.
// pose: atap (dari atas: atap-atap berlumut di tepi pantai) | jalur_atas (dari atas: jalur masuk gelap antara pasir terang & hutan taman)
// | gerbang_buka (gerbang besi berkarat terbuka sedikit di semak) | pasir_kamera (pasir basah + kamera saku tua) | jejak (ECU jejak kaki raksasa bercakar)
const Ombak: React.FC<{f: number; y: number; vertical?: boolean}> = ({f, y}) => (
  <g>{Array.from({length: 5}, (_, i) => <path key={i} d={`M-40 ${y + i * 60 + Math.sin(f / 15 + i) * 8} Q270 ${y + i * 60 - 20} 540 ${y + i * 60 + Math.sin(f / 15 + i) * 8} T1120 ${y + i * 60}`} stroke="#8ab8d8" strokeWidth="5" fill="none" opacity={0.25 - i * 0.03} />)}</g>
);
const Pantai: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const m = pose ?? 'atap';
  const T = f / Math.max(1, D);
  const svg = (c: React.ReactNode) => <svg width={1080} height={1920} viewBox="0 0 1080 1920">{c}</svg>;
  if (m === 'atap' || m === 'jalur_atas') {
    const jalur = m === 'jalur_atas';
    return svg(<>
      {/* laut di kanan, pasir, lalu hutan taman di kiri */}
      <rect width="1080" height="1920" fill="#0a160e" />
      <rect x={jalur ? 620 : 760} y="0" width="460" height="1920" fill={jalur ? '#c8b890' : PASIR} />
      <rect x={jalur ? 900 : 960} y="0" width="200" height="1920" fill={BIRU} />
      {Array.from({length: 6}, (_, i) => <path key={i} d={`M${(jalur ? 900 : 960) + Math.sin(f / 12 + i) * 10} ${i * 340} q-30 170 0 340`} stroke="#c8e0f0" strokeWidth="8" fill="none" opacity="0.5" />)}
      {/* kanopi hutan */}
      {Array.from({length: 18}, (_, i) => <circle key={i} cx={60 + ((i * 197) % (jalur ? 520 : 680))} cy={80 + ((i * 271) % 1800)} r={90 + (i % 4) * 30} fill={i % 2 ? '#1a3018' : '#244022'} stroke={INK} strokeWidth="5" />)}
      {!jalur && [[200, 400], [480, 700], [260, 1100], [560, 1400], [300, 1700]].map(([x, y], i) => <g key={i}>
        <rect x={x - 130} y={y - 90} width="260" height="180" fill="#5a4a3a" stroke={INK} strokeWidth="8" />
        <line x1={x - 130} y1={y} x2={x + 130} y2={y} stroke="#3a2a1a" strokeWidth="6" />
        <ellipse cx={x - 40} cy={y - 30} rx="90" ry="50" fill={LUMUT} opacity="0.9" /><ellipse cx={x + 60} cy={y + 40} rx="70" ry="40" fill="#3e6a2e" opacity="0.9" />
        <path d={`M${x + 60} ${y - 90} L${x + 130} ${y - 20} L${x + 130} ${y - 90} Z`} fill="#06080a" />
      </g>)}
      {jalur && <g>
        <path d="M560 1920 Q600 1400 640 1000 Q660 600 620 0 L700 0 Q740 600 720 1000 Q690 1400 680 1920 Z" fill="#050806" />
        {Array.from({length: 8}, (_, i) => <circle key={i} cx={650 + Math.sin(i) * 20} cy={200 + i * 220} r="36" fill="#0e1a10" />)}
        <rect width="1080" height="1920" fill="#fff6d8" opacity="0.06" />
      </g>}
      <rect width="1080" height="1920" fill={BIRU} opacity={jalur ? 0.1 : 0.35} />
    </>);
  }
  if (m === 'gerbang_buka') return svg(<>
    <defs><linearGradient id="pn-l" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#03070e" /><stop offset="1" stopColor={BIRU} /></linearGradient></defs>
    <rect width="1080" height="1920" fill="url(#pn-l)" />
    <rect y="1250" width="1080" height="670" fill="#2a2a24" />
    <rect x="180" y="640" width="90" height="760" fill="#4a4e48" stroke={INK} strokeWidth="10" /><rect x="810" y="640" width="90" height="760" fill="#4a4e48" stroke={INK} strokeWidth="10" />
    {/* daun kiri tertutup, daun kanan terbuka sedikit */}
    <g><rect x="270" y="720" width="270" height="680" fill="none" stroke={KARAT} strokeWidth="14" />{Array.from({length: 7}, (_, i) => <line key={i} x1={290 + i * 38} y1="720" x2={290 + i * 38} y2="1400" stroke={KARAT} strokeWidth="10" />)}</g>
    <g transform="translate(620 0) skewY(-6)"><rect x="0" y="780" width="190" height="680" fill="none" stroke={KARAT} strokeWidth="14" />{Array.from({length: 5}, (_, i) => <line key={i} x1={20 + i * 38} y1="780" x2={20 + i * 38} y2="1460" stroke={KARAT} strokeWidth="10" />)}</g>
    <rect x="540" y="720" width="80" height="680" fill="#000" opacity="0.85" />
    {[[100, 1330, 200], [420, 1400, 140], [960, 1340, 220], [720, 1420, 160]].map(([x, y, r], i) => <ellipse key={i} cx={x} cy={y} rx={r} ry={r * 0.55} fill="#14281a" stroke={INK} strokeWidth="6" />)}
    <ellipse cx="540" cy="1500" rx="600" ry="60" fill="#4a7aa0" opacity="0.15" />
  </>);
  if (m === 'pasir_kamera') return svg(<>
    <rect width="1080" height="1920" fill="#6e6452" />
    <rect width="1080" height="900" fill={BIRU} />
    <Ombak f={f} y={700} />
    <path d="M0 900 Q540 860 1080 900 V1000 Q540 960 0 1000 Z" fill="#9aa8b0" opacity="0.4" />
    <rect x="60" y="300" width="70" height="560" fill="#4a4e48" stroke={INK} strokeWidth="8" />
    <rect x="130" y="380" width="160" height="480" fill="none" stroke={KARAT} strokeWidth="10" />
    {[[200, 1300], [700, 1500], [400, 1700], [900, 1200]].map(([x, y], i) => <ellipse key={i} cx={x} cy={y} rx="60" ry="14" fill="#4a4436" opacity="0.6" />)}
    {/* kamera saku tua */}
    <g transform="translate(600 1260) rotate(-12)">
      <ellipse cx="0" cy="70" rx="170" ry="24" fill="#000" opacity="0.4" />
      <rect x="-150" y="-60" width="300" height="140" rx="20" fill="#2a2a2e" stroke={INK} strokeWidth="9" />
      <rect x="-150" y="-60" width="300" height="40" rx="14" fill="#c0c0c0" stroke={INK} strokeWidth="6" />
      <circle cx="10" cy="20" r="52" fill="#141418" stroke={INK} strokeWidth="8" /><circle cx="10" cy="20" r="30" fill="#2a3a4a" /><circle cx="0" cy="10" r="9" fill="#c8d8e8" opacity="0.8" />
      <rect x="90" y="-48" width="40" height="22" fill="#5a5a5a" />
      <path d="M-120 60 q40 -10 70 10" stroke="#6e6452" strokeWidth="14" />
    </g>
    <rect width="1080" height="1920" fill={BIRU} opacity="0.35" />
  </>);
  if (m === 'jejak') {
    const wet = 0.5 + 0.1 * Math.sin(f / 10);
    return svg(<>
      <rect width="1080" height="1920" fill="#5e5644" />
      {Array.from({length: 30}, (_, i) => <circle key={i} cx={(i * 173) % 1080} cy={(i * 311) % 1920} r={3 + (i % 3)} fill="#4a4436" />)}
      {/* telapak kaki raksasa bercakar */}
      <g transform="translate(540 1050) rotate(-8)">
        <path d="M-170 300 Q-220 60 -150 -140 Q-60 -260 60 -230 Q190 -170 180 60 Q170 260 40 360 Q-90 410 -170 300 Z" fill="#3e3628" stroke="#2a2418" strokeWidth="10" />
        <path d="M-150 280 Q-190 80 -130 -110" stroke="#4a4232" strokeWidth="14" fill="none" />
        {[[-150, -260], [-60, -330], [40, -340], [140, -290], [210, -160]].map(([x, y], i) => <g key={i}>
          <ellipse cx={x} cy={y} rx="46" ry="60" fill="#3e3628" stroke="#2a2418" strokeWidth="8" />
          <path d={`M${x} ${y - 56} L${x + (i - 2) * 8} ${y - 150}`} stroke="#1e1a12" strokeWidth="16" strokeLinecap="round" />
        </g>)}
        <ellipse cx="10" cy="80" rx="120" ry="160" fill="#2a3a4a" opacity={wet * 0.5} />
      </g>
      <path d="M700 1900 Q620 1650 760 1500" stroke="#3e3628" strokeWidth="40" opacity="0.5" fill="none" />
      <rect width="1080" height="1920" fill={BIRU} opacity="0.35" />
    </>);
  }
  return svg(<rect width="1080" height="1920" fill="#000" />);
};
export default Pantai;
