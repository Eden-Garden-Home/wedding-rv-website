import { useEffect, useId, useState } from "react";

const bowImage = "/assets/wedding/gatefold-sage-bow.webp";
const waxOutline = "M819 73 C876 70 920 111 935 160 C951 210 937 266 899 296 C873 318 842 326 808 322 C755 318 718 283 706 238 C692 193 701 145 729 112 C751 85 783 72 819 73 Z";

/* Preserve the photographed rim and reflections. The channel gains match the
   pine-green midtones sampled from the ASTARON product photograph in sRGB. */
export function WaxSeal() {
  const id = useId();
  return (
    <div className="gatefold-wax">
      <svg viewBox="691 68 260 260">
        <defs>
          <clipPath id={`${id}-surface`}><path d={waxOutline} /></clipPath>
          <filter id={`${id}-pine`} colorInterpolationFilters="sRGB">
            <feColorMatrix values=".21 .59 .05 0 -.012
                                   .28 .90 .06 0 .020
                                   .23 .72 .05 0 -.006
                                   0   0   0   1  0" />
          </filter>
        </defs>
        <image href={bowImage} width="1650" height="550"
          clipPath={`url(#${id}-surface)`} filter={`url(#${id}-pine)`} />
      </svg>
    </div>
  );
}

// The first cached release included the wax, now rendered on the paper.
export const ribbonFilm = "/assets/wedding/chiffon-release.webp?v=2";

export function UnwindingBow({ started, onUntied }: { started: boolean; onUntied: () => void }) {
  const [playback, setPlayback] = useState<"loading" | "playing" | "fallback">("loading");

  useEffect(() => {
    if (!started || playback === "fallback") return;
    // The WebP plays once, 34 frames at 40 fps including a hold on the wax.
    // On slow networks let the still slide off instead of delaying the invite.
    const timer = playback === "playing"
      ? window.setTimeout(onUntied, 850)
      : window.setTimeout(() => setPlayback("fallback"), 500);
    return () => window.clearTimeout(timer);
  }, [started, playback, onUntied]);

  return (
    <>
      {playback !== "playing" && (
        <img
          className="gatefold-bow"
          src="/assets/wedding/chiffon-tied.webp"
          fetchPriority="high"
          alt=""
          draggable="false"
          data-fallback={playback === "fallback" || undefined}
          onAnimationEnd={onUntied}
        />
      )}
      {started && playback !== "fallback" && (
        <img
          className="ribbon-film"
          data-playing={playback === "playing" || undefined}
          src={ribbonFilm}
          alt=""
          draggable="false"
          onLoad={() => setPlayback("playing")}
          onError={() => setPlayback("fallback")}
        />
      )}
    </>
  );
}
