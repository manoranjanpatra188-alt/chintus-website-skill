# Remotion Programmatic Motion and Web Player Guide

Synthesized from `remotion-dev/remotion`. Use Remotion when a website needs deterministic, data-driven product demos, interactive hero animations, parameterized showreels, or video previews embedded directly in React/Next.js apps via `@remotion/player`.

## 1. When to Use Remotion on a Website

- **Use `@remotion/player` for:** Live parameterized hero product demos, interactive feature walk-throughs driven by React state, dynamic social/marketing preview widgets, and timeline-choreographed explainers where frame-accurate React rendering beats heavy MP4 files.
- **Use CSS/GSAP instead for:** Standard UI micro-interactions, button hovers, tab transitions, or simple scroll reveals.
- **Static HTML Fallback:** When building a pure static HTML/CSS site without React, replace `<Player>` with a clean `<video autoplay muted loop playsinline poster="...">` slot (with a visible pause button if motion exceeds 5 seconds) or lightweight Canvas/SVG animation.

## 2. Core Composition Building Blocks

Every Remotion visual is a pure function of the current frame:

```tsx
import { AbsoluteFill, Sequence, interpolate, spring, useCurrentFrame, useVideoConfig } from 'remotion';

export const HeroDemo: React.FC<{ headline: string }> = ({ headline }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const scale = spring({ frame, fps, config: { damping: 16, stiffness: 120 } });
  const opacity = interpolate(frame, [0, 20], [0, 1], { extrapolateRight: 'clamp' });

  return (
    <AbsoluteFill style={{ justifyContent: 'center', alignItems: 'center' }}>
      <Sequence from={0} durationInFrames={120}>
        <div style={{ transform: `scale(${scale})`, opacity }}>{headline}</div>
      </Sequence>
    </AbsoluteFill>
  );
};
```

- Drive all animation from `useCurrentFrame()`, `spring()`, and `interpolate(..., { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' })`.
- Never use CSS transitions or `requestAnimationFrame` inside a Remotion composition (they break frame determinism during scrubbing and server/cloud rendering).

## 3. Production `@remotion/player` Best Practices

Follow these three mandatory performance and browser-compatibility rules whenever embedding `<Player>` on a website:

### Rule A: Isolate `<Player>` from Frequently Updating State

Never store `currentTime` or `frame` state in the same component that renders `<Player>`, or the entire video tree will re-render on every frame. Render `PlayerOnly` and `ControlsOnly` as siblings sharing a `playerRef`:

```tsx
import { Player, type PlayerRef } from '@remotion/player';
import { useEffect, useMemo, useRef, useState } from 'react';

const PlayerOnly: React.FC<{ playerRef: React.RefObject<PlayerRef | null>; headline: string }> = ({
  playerRef,
  headline,
}) => {
  const inputProps = useMemo(() => ({ headline }), [headline]);

  return (
    <Player
      ref={playerRef}
      component={HeroDemo}
      durationInFrames={150}
      compositionWidth={1920}
      compositionHeight={1080}
      fps={30}
      inputProps={inputProps}
      style={{ width: '100%', aspectRatio: '16 / 9' }}
      loop
    />
  );
};

const ControlsOnly: React.FC<{ playerRef: React.RefObject<PlayerRef | null> }> = ({ playerRef }) => {
  const [frame, setFrame] = useState(0);

  useEffect(() => {
    const player = playerRef.current;
    if (!player) return;
    const onTimeUpdate = (e: { detail: { frame: number } }) => setFrame(e.detail.frame);
    player.addEventListener('timeupdate', onTimeUpdate);
    return () => player.removeEventListener('timeupdate', onTimeUpdate);
  }, [playerRef]);

  return (
    <button type="button" onClick={(e) => playerRef.current?.toggle(e)}>
      Toggle Play (Frame {frame})
    </button>
  );
};
```

### Rule B: Always Memoize `inputProps`

Wrap `inputProps` in `useMemo(...)` so parent state changes do not force expensive full-composition re-renders.

### Rule C: Pass the User Interaction Event to `.play()` and `.toggle()`

Always forward the browser click event (`playerRef.current?.play(e)` or `.toggle(e)`) to avoid browser autoplay blocks.

## 4. Loading, Previews, and Accessibility

- **Static Previews:** Use `<Thumbnail>` from `@remotion/player` for card grids, gallery previews, or `prefers-reduced-motion: reduce` fallbacks so users see a crisp static frame immediately.
- **No Flickers:** Preload media assets (`@remotion/preload` or premounting `<Sequence premountFor={fps}>`) and handle buffer state cleanly.
- **Reduced Motion:** Disable `autoPlay` and show a static `<Thumbnail>` or pause button by default when `prefers-reduced-motion: reduce` matches.
