import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#080606';
const KARANG = '#7a5a3e', KARANG_D = '#4a3424', KARANG_L = '#9a7a58', LUMUT = '#5a4a24', BIRU = '#16304e', BIRU_L = '#4a7aa8', KAYU = '#4a2e18', KUNING = '#e8c060';

// Sel bawah tanah Benteng Rotterdam: ruang sempit dinding batu karang cokelat tua lembap berlumut, langit-langit rendah,
// celah jeruji kecil di atas dengan cahaya biru malam, pintu kayu jati tebal berengsel besi.
// pose: langit | dinding | celah_atas | pintu_buka | tekstur | mundur | ruang | tetes | kosong_jeruji | lorong_senter
// | sudut_lantai | gelap_senter | atas_sel | paku | intip | senter_lantai | pintu_tutup | telapak

// tekstur batu karang (blok tak rata + pori)
const Karang: React.FC<{x?: number; y?: number; w?: number; h?: number; f: number; seed?: number; dark?: number}> = ({x = 0, y = 0, w = 1080, h = 1920, f, seed = 1, dark = 0}) => (
  <g>
    <rect x={x} y={y} width={w} height={h} fill={KARANG_D} />
    {Array.from({length: Math.ceil(h / 150)}, (_, r) => Array.from({length: Math.ceil(w / 220) + 1}, (_, c) => {
      const bx = x + c * 220 - (r % 2) * 110 + ((r * c * seed) % 20), by = y + r * 150;
      return <rect key={`${r}-${c}`} x={bx + 6} y={by + 6} width={206} height={138} rx="18" fill={(r + c + seed) % 3 ? KARANG : '#6a4c34'} stroke={INK} strokeWidth="5" />;
    }))}
    {Array.from({length: 60}, (_, i) => <circle key={i} cx={x + ((i * 137 * seed) % w)} cy={y + ((i * 251) % h)} r={3 + (i % 4) * 2} fill={KARANG_D} opacity="0.8" />)}
    {Array.from({length: 7}, (_, i) => <ellipse key={'l' + i} cx={x + ((i * 311 * seed) % w)} cy={y + ((i * 523) % h)} rx="90" ry="40" fill={LUMUT} opacity="0.7" />)}
    {Array.from({length: 6}, (_, i) => <path key={'w' + i} d={`M${x + ((i * 173 * seed) % w)} ${y + ((i * 389) % h)} q6 80 0 180`} stroke="#b8c8d0" strokeWidth="4" opacity={0.25 + 0.15 * Math.sin(f / 12 + i)} fill="none" />)}
    {dark > 0 && <rect x={x} y={y} width={w} height={h} fill="#000" opacity={dark} />}
  </g>
);
// ruang sel perspektif (titik hilang 540, 900): dinding belakang + samping + lantai + langit-langit rendah
const Ruang: React.FC<{f: number; light?: number; back?: boolean}> = ({f, light = 1}) => (
  <g>
    <Karang f={f} seed={2} />
    <path d="M0 0 H1080 L800 420 H280 Z" fill="#3a2818" stroke={INK} strokeWidth="8" />
    <path d="M0 0 L280 420 V1300 L0 1920 Z" fill="#000" opacity="0.35" />
    <path d="M1080 0 L800 420 V1300 L1080 1920 Z" fill="#000" opacity="0.45" />
    <path d="M0 1920 L280 1300 H800 L1080 1920 Z" fill="#2e2218" stroke={INK} strokeWidth="8" />
    {[1450, 1620, 1800].map((y) => <line key={y} x1="0" y1={y} x2="1080" y2={y} stroke="#1e160e" strokeWidth="5" />)}
    <rect x="280" y="420" width="520" height="880" fill="none" stroke={INK} strokeWidth="8" />
    <rect width="1080" height="1920" fill={BIRU} opacity={0.25} />
    <rect width="1080" height="1920" fill="#000" opacity={0.35 * (1 - light)} />
  </g>
);

const Sel: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const m = pose ?? 'ruang';
  const T = f / Math.max(1, D);
  const svg = (c: React.ReactNode) => <svg width={1080} height={1920} viewBox="0 0 1080 1920">{c}</svg>;

  if (m === 'langit') return svg(<>
    <Karang f={f} seed={3} dark={0.25} />
    {/* langit-langit rendah dari bawah: balok batu menekan */}
    <path d="M0 0 H1080 V700 Q540 820 0 700 Z" fill="#3a2818" stroke={INK} strokeWidth="10" />
    {[160, 380, 600].map((y) => <path key={y} d={`M0 ${y} Q540 ${y + 120} 1080 ${y}`} stroke="#2a1c10" strokeWidth="18" fill="none" />)}
    <rect x="460" y="120" width="160" height="40" fill="#0a0e18" stroke={INK} strokeWidth="6" />
    {[480, 520, 560, 600].map((x) => <line key={x} x1={x} y1="120" x2={x} y2="160" stroke="#4a4a4e" strokeWidth="6" />)}
    <path d="M460 160 L380 900 H700 L620 160 Z" fill={BIRU_L} opacity="0.12" />
    <rect width="1080" height="1920" fill={BIRU} opacity="0.3" />
  </>);

  if (m === 'dinding' || m === 'tekstur' || m === 'paku' || m === 'telapak') {
    const close = m !== 'dinding';
    return svg(<>
      <Karang f={f} seed={m === 'tekstur' ? 5 : m === 'paku' ? 7 : m === 'telapak' ? 9 : 4} />
      {close && Array.from({length: 40}, (_, i) => <circle key={i} cx={(i * 173) % 1080} cy={(i * 311) % 1920} r={6 + (i % 4)} fill="#d8e8f0" opacity="0.4" />)}
      {m === 'tekstur' && [0, 1, 2].map((i) => <ellipse key={i} cx={300 + i * 240} cy={600 + ((f * 3 + i * 200) % 900)} rx="8" ry="13" fill="#d8e8f0" opacity="0.7" />)}
      {m === 'paku' && <>
        <circle cx="540" cy="860" r="70" fill="#3a3a3e" stroke={INK} strokeWidth="10" />
        <rect x="520" y="860" width="40" height="160" fill="#5a3a22" stroke={INK} strokeWidth="6" transform="rotate(10 540 860)" />
        <circle cx="540" cy="860" r="70" fill="#d8eef8" opacity={Math.min(0.6, T * 0.9)} />
        {Array.from({length: 12}, (_, i) => <path key={i} d={`M540 860 l${Math.cos(i * 0.52) * (60 + T * 50)} ${Math.sin(i * 0.52) * (60 + T * 50)}`} stroke="#e8f8ff" strokeWidth="4" opacity={T} />)}
        <ellipse cx="540" cy="860" rx="300" ry="300" fill={BIRU_L} opacity="0.1" />
      </>}
      {m === 'telapak' && <>
        <ellipse cx="540" cy="860" rx="440" ry="440" fill="#fff6d8" opacity="0.22" />
        <g transform="translate(540 900)" opacity={0.85}>
          <path d="M-120 200 Q-150 40 -110 -40 L110 -40 Q150 40 120 200 Q0 260 -120 200 Z" fill="#2a1c12" opacity="0.75" />
          {[-90, -35, 20, 75].map((x, i) => <g key={i}><path d={`M${x} -40 L${x - 6 + i * 4} ${-240 - (i === 1 || i === 2 ? 40 : 0)}`} stroke="#2a1c12" strokeWidth="44" strokeLinecap="round" opacity="0.75" /><path d={`M${x - 6 + i * 4} ${-240 - (i === 1 || i === 2 ? 40 : 0)} L${x - 4 + i * 6} ${-330 - (i === 1 || i === 2 ? 40 : 0)}`} stroke="#0a0606" strokeWidth="12" strokeLinecap="round" /></g>)}
          <path d="M-110 60 Q-200 20 -230 -60" stroke="#2a1c12" strokeWidth="44" strokeLinecap="round" opacity="0.75" fill="none" />
          {[-60, 10, 60].map((x, i) => <path key={i} d={`M${x} 200 q4 ${80 + i * 30} 0 ${160 + i * 40}`} stroke="#2a1c12" strokeWidth="10" opacity="0.6" />)}
        </g>
      </>}
      {m === 'dinding' && <rect width="1080" height="1920" fill={BIRU} opacity="0.2" />}
      <rect width="1080" height="1920" fill="#000" opacity={m === 'telapak' ? 0.25 : 0.2} />
    </>);
  }

  if (m === 'celah_atas') return svg(<>
    <rect width="1080" height="1920" fill="#0a0806" />
    <Karang f={f} seed={6} dark={0.55} />
    {/* lantai sel dari atas, ruang sempit */}
    <rect x="240" y="360" width="600" height="1200" fill="#2a1e14" stroke={INK} strokeWidth="10" />
    {/* jeruji di bagian atas dinding (di depan kamera) */}
    <path d="M460 0 L340 1500 H740 L620 0 Z" fill={BIRU_L} opacity="0.22" />
    <rect x="400" y="0" width="280" height="130" fill="#0a1424" stroke={INK} strokeWidth="10" />
    {[440, 490, 540, 590, 640].map((x) => <rect key={x} x={x - 8} y="0" width="16" height="130" fill="#4a4a4e" stroke={INK} strokeWidth="3" />)}
    {[0, 1, 2, 3].map((i) => <rect key={i} x={420 + i * 70} y="300" width="10" height="1200" fill="#000" opacity="0.35" />)}
    <ellipse cx="540" cy="1300" rx="200" ry="60" fill={BIRU_L} opacity="0.3" />
  </>);

  if (m === 'pintu_buka' || m === 'pintu_tutup' || m === 'intip') {
    const ang = m === 'pintu_tutup' ? Math.max(0, 0.6 - T * 0.8) : m === 'intip' ? 0.12 : 0.35;
    const gap = 40 + ang * 500;
    return svg(<>
      <Karang f={f} seed={8} dark={0.3} />
      <rect x="250" y="360" width="580" height="1300" fill="#020203" stroke={INK} strokeWidth="14" />
      {/* lorong gelap di balik pintu */}
      <path d={`M${830 - gap} 360 H830 V1660 H${830 - gap} Z`} fill="#050608" />
      {m !== 'intip' && <ellipse cx={830 - gap / 2} cy="1000" rx={gap / 2} ry="400" fill={BIRU} opacity="0.4" />}
      {m === 'intip' && (() => {
        const glow = 0.85 + 0.15 * Math.sin(f / 6);
        const x = 830 - gap / 2 + 10;
        return <g>
          <ellipse cx={x + 60} cy="900" rx="110" ry="140" fill="#c8c4b8" opacity="0.9" />
          <path d={`M${x - 60} 760 Q${x + 60} 700 ${x + 180} 780 L${x + 180} 1200 L${x - 60} 1200 Z`} fill="#050404" opacity="0.6" />
          <ellipse cx={x + 30} cy="890" rx="22" ry="14" fill="#ff3a22" opacity={glow} />
          <circle cx={x + 30} cy="890" r="44" fill="#ff2a1a" opacity={0.35 * glow} />
          <path d={`M${x + 10} 980 Q${x + 40} 970 ${x + 70} 980`} stroke="#200808" strokeWidth="6" fill="none" />
        </g>;
      })()}
      {/* daun pintu kayu jati tebal */}
      <path d={`M250 360 H${830 - gap} V1660 H250 Z`} fill={KAYU} stroke={INK} strokeWidth="12" />
      {Array.from({length: 5}, (_, i) => <line key={i} x1={280 + i * ((550 - gap) / 5)} y1="370" x2={280 + i * ((550 - gap) / 5)} y2="1650" stroke="#2e1a0c" strokeWidth="8" />)}
      {[520, 1460].map((y) => <rect key={y} x="250" y={y} width={580 - gap} height="40" fill="#5a3a22" stroke={INK} strokeWidth="5" />)}
      {[520, 1460].map((y) => <rect key={'e' + y} x="230" y={y - 10} width="90" height="60" rx="6" fill="#5a3a26" stroke={INK} strokeWidth="6" />)}
      {[[300, 700], [600, 1100], [400, 1500]].map(([x, y], i) => <circle key={i} cx={Math.min(x, 810 - gap)} cy={y} r="14" fill="#8a5a2a" />)}
      {m === 'pintu_tutup' && <rect x="250" y="300" width="580" height="60" fill={BIRU_L} opacity="0.35" />}
      <rect width="1080" height="1920" fill={BIRU} opacity="0.2" />
    </>);
  }

  if (m === 'mundur' || m === 'ruang' || m === 'tetes' || m === 'kosong_jeruji' || m === 'sudut_lantai' || m === 'senter_lantai') {
    const jeruji = m === 'kosong_jeruji';
    return svg(<>
      <Ruang f={f} light={m === 'mundur' ? 0.6 : 1} />
      {jeruji && [0, 1, 2, 3, 4, 5].map((i) => <path key={i} d={`M${300 + i * 90} 1920 L${330 + i * 70} 1300`} stroke="#000" strokeWidth="30" opacity="0.55" />)}
      {jeruji && <path d="M300 1300 L120 1920 H960 L780 1300 Z" fill={BIRU_L} opacity="0.12" />}
      {m === 'tetes' && <>
        <path d="M380 0 L420 400 L360 800 L440 1300" stroke={INK} strokeWidth="20" fill="none" />
        {[0, 1, 2, 3].map((i) => <ellipse key={i} cx={395 + (i % 2) * 20} cy={500 + ((f * 9 + i * 160) % 900)} rx="10" ry="16" fill="#d8eef8" opacity="0.8" />)}
        <path d="M420 400 Q430 900 410 1400" stroke="#b8d8e8" strokeWidth="8" opacity="0.5" fill="none" />
      </>}
      {m === 'sudut_lantai' && <ellipse cx="560" cy="1400" rx="400" ry="160" fill="#fff6d8" opacity="0.18" />}
      {m === 'senter_lantai' && <g>
        <path d="M600 1560 L300 600 H820 Z" fill="#fff6d8" opacity="0.18" />
        <ellipse cx="540" cy="800" rx="300" ry="260" fill="#fff6d8" opacity="0.2" />
        <g transform="translate(600 1600) rotate(-70)">
          <rect x="-130" y="-34" width="200" height="68" rx="16" fill="#2a2a2e" stroke={INK} strokeWidth="8" />
          <path d="M70 -50 H130 V50 H70 Z" fill="#3a3a3e" stroke={INK} strokeWidth="8" />
          <rect x="126" y="-40" width="14" height="80" fill="#fff6d8" />
        </g>
      </g>}
      {m === 'mundur' && <rect width="1080" height="1920" fill="#000" opacity="0.3" />}
    </>);
  }

  if (m === 'lorong_senter' || m === 'gelap_senter') return svg(<>
    <rect width="1080" height="1920" fill="#040406" />
    {m === 'lorong_senter' && <>
      <path d="M0 1920 L420 900 H660 L1080 1920 Z" fill="#2a2018" />
      <path d="M0 0 L420 900 M1080 0 L660 900" stroke="#1a120c" strokeWidth="10" />
      {Array.from({length: 8}, (_, i) => <line key={i} x1={420 - i * 60} y1={900 + i * 140} x2={660 + i * 60} y2={900 + i * 140} stroke="#140e08" strokeWidth="6" />)}
    </>}
    {/* sorot senter */}
    <defs><radialGradient id="sl-b" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stopColor="#fff6d8" stopOpacity="0.55" /><stop offset="1" stopColor="#fff6d8" stopOpacity="0" /></radialGradient></defs>
    <ellipse cx={540 + Math.sin(f / 25) * 60} cy={m === 'lorong_senter' ? 1300 : 1100} rx="420" ry={m === 'lorong_senter' ? 220 : 500} fill="url(#sl-b)" />
    {m === 'lorong_senter' && Array.from({length: 6}, (_, i) => <ellipse key={i} cx={400 + i * 60 + Math.sin(f / 25) * 60} cy={1250 + (i % 2) * 60} rx="30" ry="8" fill="#d8eef8" opacity="0.5" />)}
    <rect width="1080" height="1920" fill={BIRU} opacity="0.2" />
  </>);

  if (m === 'atas_sel') return svg(<>
    <rect width="1080" height="1920" fill="#0a0806" />
    {/* lorong utama horizontal berlampu kuning */}
    <rect x="0" y="300" width="1080" height="360" fill="#3a2c1e" stroke={INK} strokeWidth="8" />
    {[200, 540, 880].map((x) => <g key={x}><ellipse cx={x} cy="480" rx="160" ry="120" fill={KUNING} opacity="0.18" /><rect x={x - 20} y="470" width="40" height="20" fill="#ffe8a0" opacity="0.7" /></g>)}
    {/* sel-sel di bawah lorong */}
    {[0, 1, 2].map((i) => <rect key={i} x={60 + i * 340} y="700" width="300" height="420" fill="#1e160e" stroke={KARANG_D} strokeWidth="24" />)}
    {/* satu sel terpisah jauh di bawah */}
    <rect x="380" y="1300" width="320" height="420" fill="#060504" stroke={KARANG_D} strokeWidth="26" />
    <rect x="520" y="1120" width="40" height="180" fill="#2a1e14" />
    <rect width="1080" height="1920" fill={BIRU} opacity="0.25" />
  </>);

  return svg(<rect width="1080" height="1920" fill="#000" />);
};
export default Sel;
