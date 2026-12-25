import type React from 'react';

export type Eyes = 'normal' | 'kaget' | 'sipit' | 'takut' | 'tutup' | 'marah' | 'senang';
export type Mouth = 'diam' | 'bicara' | 'teriak' | 'senyum' | 'cemberut' | 'takut';

export type Element = {
  kind: 'character' | 'prop' | 'fx';
  ref: string;
  x?: number; // titik jangkar: tengah-bawah elemen, koordinat 1080×1920
  y?: number;
  scale?: number;
  flip?: boolean;
  z?: number;
  anim?: string;
  enter?: string;
  at?: string; // muncul saat kata ini diucapkan
  eyes?: Eyes;
  mouth?: Mouth;
  talking?: boolean;
  pose?: string;
  pivot?: 'top' | 'center' | 'bottom'; // titik putar anim (default bawah)
};

// Satu shot (gambar) di dalam adegan. Shot pertama mulai di awal adegan; shot berikutnya mulai saat kata `at` diucapkan.
export type Shot = {
  at?: string;
  background: string;
  background_variant?: string;
  camera?: {move: string; strength?: number; focus?: {x: number; y: number}; at?: string};
  elements?: Element[];
  transition?: 'cut' | 'flash' | 'fade';
  visual?: string;
};

export type Scene = {
  shots?: Shot[]; // kalau ada: beberapa gambar bergantian di adegan ini (menggantikan background/camera/elements)
  id: string;
  narration: string;
  visual: string;
  background: string;
  camera: {move: string; strength?: number; focus?: {x: number; y: number}; at?: string};
  sfx_at?: string; // sfx diputar saat kata ini diucapkan (default: awal adegan)
  elements: Element[];
  sfx?: string;
  transition?: 'cut' | 'flash' | 'fade';
  music?: 'normal' | 'redup' | 'hening'; // musik latar di adegan ini
  background_variant?: string; // diteruskan ke latar sebagai `pose`
  vo_style?: string;
  vo_fx?: string;
};

export type CoverSpec = {
  title: string[]; // baris judul besar
  accent?: number[]; // indeks baris yang merah
  kicker?: string; // label kecil merah di atas judul
  size?: number; // ukuran huruf judul (default 118)
  text_y?: number; // posisi atas teks (default 260; zona aman Reels 250–1150)
  background: string;
  background_variant?: string;
  elements?: Element[];
  photo_at?: number; // detik animasi aset yang dipotret (default 3)
  zoom?: number; // 0–1 zoom ke focus
  focus?: {x: number; y: number};
  arrow?: {x1: number; y1: number; x2: number; y2: number};
  circle?: {x: number; y: number; r: number};
};

export type EpisodeData = {
  id: string;
  title: string;
  mood: string;
  watermark?: string; // nama kanal di kiri atas sepanjang video, diikuti part + judul (bukan di sampul)
  part?: number | string; // nomor part; kalau kosong diambil dari ujung title ("... Part 1")
  judul_pendek?: string; // judul untuk watermark kalau title terlalu panjang
  voice?: string;
  rate?: string;
  tts?: 'edge' | 'gemini';
  vo_style?: string;
  characters: Record<string, {desc: string}>;
  scenes: Scene[];
  cover?: CoverSpec; // sampul terpilih, tampil di awal video
  cover_options?: CoverSpec[]; // opsi sampul untuk dipilih user
  cover_seconds?: number; // lama sampul di awal video (default 0.8)
};

export type Word = {w: string; s: number; e: number};
export type SceneTime = {id: string; audio: string; start: number; frames: number; speech: number; words: Word[]};
export type Timeline = {fps: number; total_frames: number; scenes: SceneTime[]};

// Yang diterima setiap aset gambar (latar, properti, karakter).
export type AssetProps = {
  frame: number; // frame di dalam adegan (mulai 0)
  fps: number;
  durationInFrames: number; // panjang adegan
  eyes?: Eyes;
  mouth?: Mouth; // untuk karakter: sudah memperhitungkan gerak bibir saat bicara
  pose?: string;
};
export type Asset = React.FC<AssetProps>;
export type AssetMap = Record<string, Asset>;
