import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#080606';
const KARANG = '#7a5a3e', KARANG_D = '#4a3424', BIRU = '#16304e', BIRU_L = '#4a7aa8', PUTIH = '#c8c0ae', ATAP = '#5a2a1e', KUNING = '#e8c060';

// Benteng Rotterdam (Makassar) dari luar/halaman: tembok batu karang cokelat tua, gedung kolonial berdinding krem dengan
// atap pelana curam merah tua, laut gelap di belakang. pose: deret | tangga | halaman | lengkung
const Gedung: React.FC<{x: number; y: number; w: number; h: number; win?: number}> = ({x, y, w, h, win = 4}) => (
  <g>
    <rect x={x} y={y} width={w} height={h} fill={PUTIH} stroke={INK} strokeWidth="8" />
    <path d={`M${x - 20} ${y} L${x + w / 2} ${y - h * 0.75} L${x + w + 20} ${y} Z`} fill={ATAP} stroke={INK} strokeWidth="8" strokeLinejoin="round" />
    {Array.from({length: win}, (_, i) => <g key={i}><rect x={x + 20 + i * ((w - 40) / win)} y={y + h * 0.25} width={(w - 40) / win - 24} height={h * 0.5} fill="#1a140e" stroke={INK} strokeWidth="5" /><line x1={x + 20 + i * ((w - 40) / win) + ((w - 40) / win - 24) / 2} y1={y + h * 0.25} x2={x + 20 + i * ((w - 40) / win) + ((w - 40) / win - 24) / 2} y2={y + h * 0.75} stroke="#3a2a1a" strokeWidth="4" /></g>)}
  </g>
);
const Langit = ({f}: {f: number}) => (
  <g>
    <defs><linearGradient id="bt-l" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#02060e" /><stop offset="1" stopColor={BIRU} /></linearGradient></defs>
    <rect width="1080" height="1920" fill="url(#bt-l)" />
    <circle cx="820" cy="260" r="60" fill="#d8e4f0" opacity="0.8" /><circle cx="820" cy="260" r="150" fill={BIRU_L} opacity="0.15" />
    {[[140, 200], [460, 120], [620, 380]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r="3" fill="#d8e8ff" opacity={0.3 + 0.3 * Math.sin(f / 9 + i)} />)}
  </g>
);
const Benteng: React.FC<AssetProps> = ({frame: f, pose}) => {
  const m = pose ?? 'deret';
  const svg = (c: React.ReactNode) => <svg width={1080} height={1920} viewBox="0 0 1080 1920">{c}</svg>;
  if (m === 'deret') return svg(<>
    <Langit f={f} />
    {/* laut */}
    <rect y="760" width="1080" height="200" fill="#081222" />
    {[0, 1, 2].map((i) => <path key={i} d={`M-40 ${790 + i * 50 + Math.sin(f / 15 + i) * 6} Q540 ${770 + i * 50} 1120 ${790 + i * 50}`} stroke={BIRU_L} strokeWidth="4" fill="none" opacity="0.3" />)}
    <Gedung x={60} y={1000} w={420} h={360} win={4} />
    <Gedung x={560} y={960} w={460} h={400} win={5} />
    {/* tembok karang depan */}
    <path d="M-20 1360 H1100 V1560 H-20 Z" fill={KARANG} stroke={INK} strokeWidth="10" />
    {Array.from({length: 12}, (_, i) => <rect key={i} x={i * 100} y="1360" width="96" height="60" fill={i % 2 ? KARANG_D : KARANG} stroke={INK} strokeWidth="4" />)}
    <rect y="1560" width="1080" height="360" fill="#2a2018" />
    {[260, 820].map((x) => <g key={x}><ellipse cx={x} cy="1300" rx="160" ry="160" fill={KUNING} opacity="0.16" /><rect x={x - 6} y="1300" width="12" height="260" fill="#2a2a2e" /><rect x={x - 20} y="1280" width="40" height="30" rx="6" fill="#ffd76a" stroke={INK} strokeWidth="5" /></g>)}
    <rect width="1080" height="1920" fill={BIRU} opacity="0.25" />
  </>);
  if (m === 'tangga') return svg(<>
    <rect width="1080" height="1920" fill="#0c0a08" />
    {/* dinding samping tangga */}
    <path d="M0 0 L300 700 V1920 H0 Z" fill={KARANG} stroke={INK} strokeWidth="10" />
    <path d="M1080 0 L780 700 V1920 H1080 Z" fill={KARANG_D} stroke={INK} strokeWidth="10" />
    {/* anak tangga turun ke pintu */}
    {Array.from({length: 9}, (_, i) => { const y = 1920 - i * 110, w = 780 - i * 50; return <g key={i}><rect x={540 - w / 2} y={y - 110} width={w} height="40" fill="#8a6a4a" stroke={INK} strokeWidth="6" /><rect x={540 - w / 2} y={y - 70} width={w} height="70" fill="#5a4030" /></g>; })}
    {/* pintu kayu tebal di bawah (atas layar) */}
    <rect x="360" y="180" width="360" height="560" fill="#4a2e18" stroke={INK} strokeWidth="12" />
    {[0, 1, 2, 3].map((i) => <line key={i} x1={400 + i * 90} y1="190" x2={400 + i * 90} y2="730" stroke="#2e1a0c" strokeWidth="8" />)}
    {[280, 620].map((y) => <g key={y}><rect x="340" y={y} width="180" height="44" rx="6" fill="#4a4a4e" stroke={INK} strokeWidth="6" /><circle cx="370" cy={y + 22} r="8" fill="#2a2a2e" /><ellipse cx="460" cy={y + 22} rx="40" ry="14" fill="#8a4a22" opacity="0.8" /></g>)}
    <ellipse cx="540" cy="460" rx="300" ry="300" fill={KUNING} opacity="0.08" />
    <rect width="1080" height="1920" fill={BIRU} opacity="0.3" />
  </>);
  if (m === 'halaman') return svg(<>
    <Langit f={f} />
    <Gedung x={-40} y={900} w={500} h={360} win={4} />
    <Gedung x={620} y={900} w={500} h={360} win={4} />
    <path d="M300 760 L540 600 L780 760 Z" fill={ATAP} stroke={INK} strokeWidth="8" /><rect x="320" y="760" width="440" height="500" fill={PUTIH} stroke={INK} strokeWidth="8" />
    {/* halaman rumput luas */}
    <rect y="1260" width="1080" height="660" fill="#16241a" />
    <path d="M440 1920 L500 1260 H580 L640 1920 Z" fill="#4a4034" />
    <rect width="1080" height="1920" fill={BIRU_L} opacity="0.12" />
    <rect width="1080" height="1920" fill={BIRU} opacity="0.3" />
  </>);
  return svg(<>
    <Langit f={f} />
    <rect y="500" width="1080" height="900" fill={KARANG} stroke={INK} strokeWidth="10" />
    {[0, 1, 2, 3].map((i) => <path key={i} d={`M${40 + i * 260} 1400 V840 Q${150 + i * 260} 680 ${260 + i * 260} 840 V1400 Z`} fill="#080a10" stroke={INK} strokeWidth="10" />)}
    <rect y="1400" width="1080" height="520" fill="#3a2e22" />
    {[0, 1, 2, 3].map((i) => <path key={'s' + i} d={`M${40 + i * 260} 1400 L${-200 + i * 260} 1920 H${30 + i * 260} L${260 + i * 260} 1400 Z`} fill="#000" opacity="0.5" />)}
    {[0, 1, 2, 3].map((i) => <path key={'l' + i} d={`M${260 + i * 260} 1400 L${30 + i * 260} 1920 H${110 + i * 260} L${300 + i * 260} 1400 Z`} fill={BIRU_L} opacity="0.15" />)}
    <rect width="1080" height="1920" fill={BIRU} opacity="0.3" />
  </>);
};
export default Benteng;
