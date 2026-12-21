import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#0c0c0e';
const KUNINGAN = '#b8923a', KUNINGAN_D = '#7a5e22', KUNING = '#e8c060', BATU = '#8a8578', BATU_D = '#5a564c', BESI = '#6a6e72';

// Bagian dalam Gedung Lonsum: dinding batu/plester tua, lantai marmer, lorong panjang, tangga beton, ruang mesin.
// pose: pelat | lorong_atas | lobi | lorong_gelap | lantai_atas | lorong_kedip | tangga | gelap_wajah | ruang_mesin | panel | lobi_atas | lobi_kertas

// lorong perspektif, titik hilang (540, 820)
const Lorong: React.FC<{light?: number; end?: string; floor?: string}> = ({light = 1, end = '#000', floor = '#2a2822'}) => (
  <g>
    <rect width="1080" height="1920" fill="#3a3830" />
    <path d="M0 0 H1080 L620 740 H460 Z" fill="#4a473e" />
    <path d="M0 0 L460 740 V900 L0 1700 Z" fill="#6a665a" stroke={INK} strokeWidth="8" />
    <path d="M1080 0 L620 740 V900 L1080 1700 Z" fill="#5e5a50" stroke={INK} strokeWidth="8" />
    {[0.3, 0.55, 0.75].map((k) => <g key={k}>
      <rect x={460 * k - 60 * (1 - k)} y={740 * k + 200 * (1 - k)} width={90 * (1 - k) + 12} height={700 * (1 - k) + 100} fill="#2a2218" stroke={INK} strokeWidth="5" />
      <rect x={1080 - 460 * k - 30 * (1 - k)} y={740 * k + 200 * (1 - k)} width={90 * (1 - k) + 12} height={700 * (1 - k) + 100} fill="#2a2218" stroke={INK} strokeWidth="5" />
    </g>)}
    <rect x="460" y="740" width="160" height="160" fill={end} />
    <path d="M0 1700 L460 900 H620 L1080 1700 V1920 H0 Z" fill={floor} stroke={INK} strokeWidth="8" />
    {[0.2, 0.45, 0.7].map((k) => <g key={k} opacity={light}><rect x={540 - 120 * (1 - k)} y={740 * k} width={240 * (1 - k) + 8} height={20 * (1 - k) + 4} fill="#ffe8a0" /><ellipse cx="540" cy={740 * k + 40} rx={300 * (1 - k)} ry={80 * (1 - k) + 10} fill={KUNING} opacity="0.15" /></g>)}
  </g>
);
const Interior: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const m = pose ?? 'lobi';
  const T = f / Math.max(1, D);
  const svg = (c: React.ReactNode) => <svg width={1080} height={1920} viewBox="0 0 1080 1920">{c}</svg>;

  if (m === 'pelat') return svg(<>
    <rect width="1080" height="1920" fill={BATU} />
    {Array.from({length: 14}, (_, r) => <g key={r}><line x1="0" y1={r * 140} x2="1080" y2={r * 140} stroke={BATU_D} strokeWidth="6" />{Array.from({length: 5}, (_, c) => <line key={c} x1={c * 240 + (r % 2) * 120} y1={r * 140} x2={c * 240 + (r % 2) * 120} y2={r * 140 + 140} stroke={BATU_D} strokeWidth="5" />)}</g>)}
    <path d="M120 0 L180 300 L130 520 L220 800 M900 1300 L840 1600 L900 1920" stroke={INK} strokeWidth="8" fill="none" />
    <rect x="190" y="640" width="700" height="440" rx="16" fill={KUNINGAN_D} stroke={INK} strokeWidth="14" />
    <rect x="220" y="670" width="640" height="380" rx="10" fill={KUNINGAN} stroke={INK} strokeWidth="6" />
    <text x="540" y="790" textAnchor="middle" fontFamily="Georgia, serif" fontWeight="700" fontSize="58" fill="#3a2a0e" letterSpacing="4">ANNO</text>
    <text x="540" y="960" textAnchor="middle" fontFamily="Georgia, serif" fontWeight="700" fontSize="170" fill="#3a2a0e">1909</text>
    {[[240, 690], [840, 690], [240, 1030], [840, 1030]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r="12" fill="#5a4418" stroke={INK} strokeWidth="4" />)}
    {[[300, 1000], [780, 740]].map(([x, y], i) => <ellipse key={i} cx={x} cy={y} rx="60" ry="24" fill="#4a7a5a" opacity="0.5" />)}
    <ellipse cx="540" cy="700" rx="500" ry="300" fill={KUNING} opacity="0.1" />
    <rect width="1080" height="1920" fill="#000" opacity="0.3" />
  </>);

  if (m === 'lorong_atas' || m === 'lobi_atas' || m === 'lobi_kertas') {
    const lobi = m !== 'lorong_atas';
    return svg(<>
      <rect width="1080" height="1920" fill="#14130f" />
      {lobi ? <>
        {/* lantai marmer kotak-kotak gelap dari atas */}
        {Array.from({length: 12}, (_, r) => Array.from({length: 7}, (_, c) => <rect key={`${r}-${c}`} x={c * 160} y={r * 160} width="160" height="160" fill={(r + c) % 2 ? '#2a2824' : '#1a1916'} stroke="#0c0b09" strokeWidth="3" />))}
        {/* pintu lift di atas (dinding) dan pantulannya */}
        <rect x="300" y="0" width="480" height="280" fill="#0a0907" stroke={KUNINGAN_D} strokeWidth="14" />
        <rect x="300" y="280" width="480" height="360" fill="#0a0907" opacity="0.5" />
        {Array.from({length: 7}, (_, i) => <line key={i} x1={320 + i * 70} y1="290" x2={320 + i * 70} y2="620" stroke={BESI} strokeWidth="6" opacity="0.25" />)}
        <ellipse cx="540" cy="1100" rx="400" ry="300" fill={KUNING} opacity="0.06" />
        {m === 'lobi_kertas' && <g transform="translate(540 620) rotate(-8)">
          <ellipse cx="0" cy="30" rx="150" ry="20" fill="#000" opacity="0.5" />
          <rect x="-130" y="-90" width="260" height="170" fill="#c8b890" stroke={INK} strokeWidth="7" />
          <rect x="-120" y="-100" width="260" height="170" fill="#d8caa0" stroke={INK} strokeWidth="7" />
          {[0, 1, 2, 3, 4].map((i) => <line key={i} x1="-90" y1={-70 + i * 28} x2="100" y2={-70 + i * 28} stroke="#6a5a3a" strokeWidth="5" />)}
          <rect x="-125" y="-20" width="260" height="20" fill="#8a2a1a" opacity="0.8" />
        </g>}
      </> : <>
        {/* lorong panjang dari atas */}
        <rect x="330" y="0" width="420" height="1920" fill="#2a2822" />
        {Array.from({length: 12}, (_, i) => <line key={i} x1="330" y1={i * 170} x2="750" y2={i * 170} stroke="#1a1916" strokeWidth="5" />)}
        <rect x="290" y="0" width="40" height="1920" fill="#5a564c" /><rect x="750" y="0" width="40" height="1920" fill="#5a564c" />
        {[300, 900, 1500].map((y) => <g key={y}><ellipse cx="540" cy={y} rx="160" ry="120" fill={KUNING} opacity="0.14" /><rect x="520" y={y - 10} width="40" height="20" fill="#ffe8a0" opacity="0.6" /></g>)}
        {[200, 700, 1200, 1700].map((y) => <rect key={y} x="250" y={y} width="40" height="200" fill="#2a2218" />)}
      </>}
      <rect width="1080" height="1920" fill="#000" opacity="0.2" />
    </>);
  }

  if (m === 'lobi') {
    const off = Math.min(1, T * 1.6);
    return svg(<>
      <rect width="1080" height="1920" fill="#2a2620" />
      <rect x="0" y="0" width="1080" height="1250" fill="#7a7668" />
      {[0, 1, 2].map((i) => <rect key={i} x={120 + i * 330} y="200" width="180" height="1050" fill="#8a8678" stroke={INK} strokeWidth="8" />)}
      <rect x="380" y="520" width="320" height="730" fill="#0a0907" stroke={KUNINGAN_D} strokeWidth="14" />
      {Array.from({length: 5}, (_, i) => <line key={i} x1={400 + i * 70} y1="530" x2={400 + i * 70} y2="1240" stroke={BESI} strokeWidth="8" />)}
      <path d={`M380 470 Q540 380 700 470`} stroke={KUNINGAN} strokeWidth="18" fill="none" />
      {/* lampu gantung utama */}
      {[260, 820].map((x, i) => <g key={x} opacity={i === 0 ? 1 - off : 1 - Math.max(0, off - 0.3) * 1.4}>
        <line x1={x} y1="0" x2={x} y2="140" stroke="#2a2a2e" strokeWidth="6" />
        <circle cx={x} cy="170" r="40" fill="#ffe8a0" />
        <circle cx={x} cy="170" r="220" fill={KUNING} opacity="0.18" />
      </g>)}
      {/* lantai marmer */}
      <path d="M0 1250 H1080 V1920 H0 Z" fill="#26231e" />
      {Array.from({length: 6}, (_, i) => <line key={i} x1={540 + (i - 2.5) * 140} y1="1250" x2={540 + (i - 2.5) * 500} y2="1920" stroke="#1a1814" strokeWidth="6" />)}
      {[1400, 1600, 1820].map((y) => <line key={y} x1="0" y1={y} x2="1080" y2={y} stroke="#1a1814" strokeWidth="6" />)}
      <rect width="1080" height="1920" fill="#000" opacity={0.15 + off * 0.45} />
    </>);
  }

  if (m === 'lorong_gelap') return svg(<>
    <Lorong light={0} end="#000" />
    <rect width="1080" height="1920" fill="#000" opacity="0.55" />
    <ellipse cx="540" cy="830" rx="140" ry="140" fill="#000" opacity="0.6" />
    <text x="120" y="420" fontFamily="Georgia, serif" fontWeight="700" fontSize="90" fill={KUNINGAN} opacity="0.35">4</text>
  </>);

  if (m === 'lantai_atas') return svg(<>
    <Lorong light={0.25} end="#3a2a10" />
    <rect width="1080" height="1920" fill="#000" opacity="0.35" />
    <ellipse cx="560" cy="830" rx="200" ry="160" fill={KUNING} opacity="0.4" />
    <rect x="470" y="750" width="140" height="150" fill="#ffd76a" opacity="0.45" />
    <text x="900" y="420" fontFamily="Georgia, serif" fontWeight="700" fontSize="90" fill={KUNINGAN} opacity="0.45">5</text>
  </>);

  if (m === 'lorong_kedip') {
    const on = Math.floor(f / 5) % 9 === 0 || Math.floor(f / 7) % 13 === 0 ? 0.15 : 1;
    return svg(<>
      <Lorong light={on} end="#000" floor="#24221e" />
      <rect width="1080" height="1920" fill="#000" opacity={on > 0.5 ? 0.25 : 0.6} />
    </>);
  }

  if (m === 'tangga') return svg(<>
    <rect width="1080" height="1920" fill="#1c1a16" />
    {/* poros lift di kiri: kisi besi */}
    <rect x="0" y="0" width="360" height="1920" fill="#0c0b09" />
    {Array.from({length: 6}, (_, i) => <rect key={i} x={20 + i * 64} y="0" width="12" height="1920" fill="#3e4246" />)}
    {Array.from({length: 14}, (_, j) => <g key={j}><line x1="0" y1={j * 140} x2="360" y2={j * 140 + 140} stroke="#3e4246" strokeWidth="6" /><line x1="360" y1={j * 140} x2="0" y2={j * 140 + 140} stroke="#3e4246" strokeWidth="6" /></g>)}
    <rect x="350" y="0" width="30" height="1920" fill="#5a5e62" stroke={INK} strokeWidth="6" />
    {/* dinding sudut + tangga beton naik ke kanan atas */}
    <rect x="380" y="0" width="700" height="1920" fill="#5a564c" />
    <path d="M380 1500 L1080 1500 V1920 H380 Z" fill="#3a3830" />
    {Array.from({length: 9}, (_, i) => <g key={i}><rect x={380 + i * 0} y={1500 - i * 90} width={160} height="90" fill={i % 2 ? '#6a665a' : '#76725f'} stroke={INK} strokeWidth="6" transform={`translate(${-i * 0} 0)`} /></g>)}
    {Array.from({length: 9}, (_, i) => <rect key={'s' + i} x={380} y={1500 - (i + 1) * 90} width={140 - i * 10} height="12" fill="#2a2822" />)}
    <path d="M540 1500 L540 690" stroke="#2a2a2e" strokeWidth="14" />
    <path d="M540 700 L380 700" stroke="#2a2a2e" strokeWidth="14" />
    <ellipse cx="800" cy="600" rx="300" ry="400" fill={KUNING} opacity="0.08" />
    <rect x="860" y="180" width="140" height="50" fill="#2a5a3a" stroke={INK} strokeWidth="5" opacity="0.7" />
    <text x="930" y="216" textAnchor="middle" fontFamily="Arial, sans-serif" fontWeight="900" fontSize="26" fill="#e8f0e0" opacity="0.7">DARURAT</text>
    <rect width="1080" height="1920" fill="#000" opacity="0.3" />
  </>);

  if (m === 'gelap_wajah') return svg(<>
    <rect width="1080" height="1920" fill="#0a0907" />
    <ellipse cx="540" cy="200" rx="600" ry="300" fill={KUNING} opacity="0.08" />
  </>);

  if (m === 'ruang_mesin') {
    const rot = f * 0.6;
    return svg(<>
      <rect width="1080" height="1920" fill="#16140f" />
      <rect x="0" y="0" width="1080" height="900" fill="#2a2620" />
      {Array.from({length: 6}, (_, i) => <line key={i} x1={i * 200} y1="0" x2={i * 200} y2="900" stroke="#1e1c17" strokeWidth="8" />)}
      <rect x="760" y="120" width="160" height="240" fill="#3a3a30" stroke={INK} strokeWidth="6" />
      <path d="M760 120 L520 1600" stroke="#000" strokeWidth="100" opacity="0.45" />
      {/* roda besi besar */}
      {[[380, 1000, 300], [760, 1180, 180], [220, 1400, 140]].map(([x, y, r], i) => <g key={i} transform={`rotate(${(i % 2 ? -rot : rot) * (300 / r)} ${x} ${y})`}>
        <circle cx={x} cy={y} r={r} fill="#2e2e30" stroke={INK} strokeWidth="12" />
        {Array.from({length: 16}, (_, j) => { const a = j * Math.PI / 8; return <rect key={j} x={x + Math.cos(a) * r - 14} y={y + Math.sin(a) * r - 14} width="28" height="28" fill="#4a4a4e" transform={`rotate(${j * 22.5} ${x + Math.cos(a) * r} ${y + Math.sin(a) * r})`} />; })}
        {[0, 1, 2, 3].map((j) => <line key={j} x1={x} y1={y} x2={x + Math.cos(j * Math.PI / 2) * r * 0.85} y2={y + Math.sin(j * Math.PI / 2) * r * 0.85} stroke="#4a4a4e" strokeWidth={r * 0.12} />)}
        <circle cx={x} cy={y} r={r * 0.18} fill={KUNINGAN_D} stroke={INK} strokeWidth="6" />
      </g>)}
      <rect x="0" y="1600" width="1080" height="320" fill="#1a1812" />
      <ellipse cx="840" cy="240" rx="300" ry="200" fill="#8aa8c8" opacity="0.1" />
    </>);
  }

  if (m === 'panel') return svg(<>
    <rect width="1080" height="1920" fill="#6a3a2a" />
    {Array.from({length: 24}, (_, r) => <g key={r}><line x1="0" y1={r * 80} x2="1080" y2={r * 80} stroke="#3e1e14" strokeWidth="6" />{Array.from({length: 6}, (_, c) => <line key={c} x1={c * 200 + (r % 2) * 100} y1={r * 80} x2={c * 200 + (r % 2) * 100} y2={r * 80 + 80} stroke="#3e1e14" strokeWidth="5" />)}</g>)}
    <rect x="200" y="460" width="680" height="900" rx="14" fill="#2a2a26" stroke={INK} strokeWidth="14" />
    <rect x="230" y="490" width="620" height="840" fill="#3a3a34" stroke={INK} strokeWidth="6" />
    {[0, 1, 2].map((i) => <g key={i}>
      <rect x={290 + i * 180} y="580" width="120" height="300" rx="10" fill="#1a1a18" stroke={INK} strokeWidth="6" />
      <rect x={330 + i * 180} y={i === 1 ? 600 : 760} width="40" height="100" rx="8" fill={KUNINGAN} stroke={INK} strokeWidth="5" />
      <circle cx={350 + i * 180} cy="940" r="30" fill={KUNINGAN_D} stroke={INK} strokeWidth="5" />
    </g>)}
    <rect x="300" y="1050" width="480" height="200" fill="#1a1a18" stroke={INK} strokeWidth="6" />
    <path d="M330 1150 Q400 1080 470 1150 T610 1150 T750 1150" stroke={KUNINGAN} strokeWidth="6" fill="none" />
    {/* debu */}
    {Array.from({length: 50}, (_, i) => <circle key={i} cx={230 + ((i * 131) % 620)} cy={490 + ((i * 197) % 840)} r={3 + (i % 4) * 2} fill="#8a8678" opacity="0.35" />)}
    {[[320, 460], [760, 1360]].map(([x, y], i) => <path key={i} d={`M${x} ${y} q20 -200 -20 -460`} stroke="#1a1a18" strokeWidth="18" fill="none" />)}
    <ellipse cx="540" cy="700" rx="400" ry="400" fill={KUNING} opacity="0.08" />
    <rect width="1080" height="1920" fill="#000" opacity="0.25" />
  </>);
  return svg(<rect width="1080" height="1920" fill="#000" />);
};
export default Interior;
