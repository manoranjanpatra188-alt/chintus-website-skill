# Apple-Style Liquid Glass Surfaces Guide

Synthesized from `rdev/liquid-glass-react`. Use this for tactile, refractive Apple-style Liquid Glass surfaces (floating navbars, dock pills, hero badges, media overlays, and spotlight cards) on `software`, `gaming`, and `tech` websites.

## 1. When to Use vs. Avoid

- **Use for:** Floating navigation pills, hero callout chips, interactive media controls, dock toolbars, or focal CTA buttons placed over rich photography, gradients, or live WebGL/Remotion video backgrounds.
- **Avoid on:** Non-tech local places (`place`), dense data tables/forms, body text containers, or flat white/solid backgrounds where refraction has nothing to bend. Never stack multiple nested glass layers.

## 2. Installation and Basic Usage

```bash
npm install liquid-glass-react
```

```tsx
import LiquidGlass from 'liquid-glass-react'

export function GlassCTA() {
  return (
    <LiquidGlass
      displacementScale={64}
      blurAmount={0.1}
      saturation={130}
      aberrationIntensity={2}
      elasticity={0.35}
      cornerRadius={100}
      padding="8px 16px"
      onClick={() => console.log('Clicked')}
    >
      <span className="text-white font-medium">Start free trial</span>
    </LiquidGlass>
  )
}
```

### Container-Wide Mouse Tracking

Pass `mouseContainer` when the glass surface should react to pointer motion across a parent hero or full-screen section:

```tsx
const containerRef = useRef<HTMLDivElement>(null)

return (
  <div ref={containerRef} className="relative h-screen w-full">
    <LiquidGlass
      mouseContainer={containerRef}
      elasticity={0.3}
      cornerRadius={28}
      padding="24px"
    >
      <h2>Refractive hero panel</h2>
    </LiquidGlass>
  </div>
)
```

## 3. Complete Props Reference

| Prop | Type | Default | Guidance |
| --- | --- | --- | --- |
| `children` | `React.ReactNode` | - | Arbitrary inner content; ensure >= 4.5:1 contrast over busy backgrounds |
| `displacementScale` | `number` | `70` | Edge bending/refraction intensity (use 45-70 for pills, 70-100 for large cards) |
| `blurAmount` | `number` | `0.0625` | Frosting level; raise slightly (`0.1` to `0.15`) over noisy visuals for legibility |
| `saturation` | `number` | `140` | Backdrop color saturation boost |
| `aberrationIntensity` | `number` | `2` | Chromatic aberration at glass edges (keep subtle: 1-3) |
| `elasticity` | `number` | `0.15` | Liquid spring feel on hover/pointer move (`0` = rigid, `0.25-0.35` = tactile pill) |
| `cornerRadius` | `number` | `999` | Radius in px (`999`/`100` for pills, `20-32` for cards) |
| `overLight` | `boolean` | `false` | Set `true` whenever placing glass over a light background to preserve edge highlights and legibility |
| `mode` | `"standard" \| "polar" \| "prominent" \| "shader"` | `"standard"` | Visual refraction mode; prefer `"standard"` or `"prominent"` in production (`"shader"` is most accurate but less stable) |
| `mouseContainer` | `RefObject<HTMLElement \| null>` | `null` | Parent element tracked for elastic pointer response |
| `globalMousePos` | `{ x: number; y: number }` | - | Manual mouse coordinates override |
| `mouseOffset` | `{ x: number; y: number }` | - | Fine-tuning pointer offset |
| `padding` / `className` / `style` / `onClick` | standard | - | Layout spacing, classes, inline styles, click handler |

## 4. Cross-Browser Fallback and Accessibility

- **Safari and Firefox:** SVG displacement refraction is only partially supported in Safari and Firefox (displacement will not be visible). Always pair `LiquidGlass` (or plain HTML/CSS builds) with clean CSS frosted-glass fallback tokens (`backdrop-filter: blur(18px) saturate(160%)`, semi-transparent tint, and a 1px specular border `rgba(255,255,255,0.22)`).
- **Reduced Motion:** Set `elasticity={0}` when `prefers-reduced-motion: reduce` is active.
- **Legibility:** Never rely on pure transparency behind body text; add a subtle scrim or increase `blurAmount` and set `overLight` accurately so text passes 4.5:1 WCAG contrast.
