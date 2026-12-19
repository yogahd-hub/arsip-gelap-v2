import '@fontsource/poppins/800.css';
import React from 'react';
import {Composition, staticFile} from 'remotion';
import {CoverStill, Episode} from './engine/Episode';
import type {EpisodeData, Timeline} from './engine/types';

type Props = {ep: EpisodeData | null; tl: Timeline | null};

export const RemotionRoot: React.FC = () => (
  <>
  <Composition
    id="Cover"
    component={CoverStill}
    width={1080}
    height={1920}
    fps={30}
    durationInFrames={1}
    defaultProps={{ep: null, i: 0} as {ep: EpisodeData | null; i: number}}
    calculateMetadata={async ({props}) => {
      const r = await fetch(staticFile('episode.json'));
      return {props: {...props, ep: r.ok ? await r.json() : null}};
    }}
  />
  <Composition
    id="Episode"
    component={Episode}
    width={1080}
    height={1920}
    fps={30}
    durationInFrames={30}
    defaultProps={{ep: null, tl: null} as Props}
    calculateMetadata={async () => {
      const get = async (f: string) => {
        const r = await fetch(staticFile(f));
        return r.ok ? r.json() : null;
      };
      const ep = (await get('episode.json')) as EpisodeData | null;
      const tl = (await get('timeline.json')) as Timeline | null;
      const cover = ep?.cover ? Math.round((ep.cover_seconds ?? 0.8) * 30) : 0;
      return {durationInFrames: (tl?.total_frames ?? 30) + cover, props: {ep, tl}};
    }}
  />
  </>
);
