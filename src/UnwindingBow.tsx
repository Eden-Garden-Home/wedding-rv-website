import { useEffect, useId, useState } from "react";

const bowImage = "/assets/wedding/gatefold-sage-bow.webp";
const waxOutline = "M819 73 C876 70 920 111 935 160 C951 210 937 266 899 296 C873 318 842 326 808 322 C755 318 718 283 706 238 C692 193 701 145 729 112 C751 85 783 72 819 73 Z";

/* Preserve the photographed rim and reflections. The channel gains match the
   pine-green midtones sampled from the ASTARON product photograph in sRGB. */
function BowPhotograph() {
  const id = useId();
  return (
    <>
      <defs>
        <image id={`${id}-original`} href={bowImage} width="1650" height="550" />
        <clipPath id={`${id}-surface`}><path d={waxOutline} /></clipPath>
        <filter id={`${id}-pine`} colorInterpolationFilters="sRGB">
          <feColorMatrix values=".21 .59 .05 0 -.012
                                 .28 .90 .06 0 .020
                                 .23 .72 .05 0 -.006
                                 0   0   0   1  0" />
        </filter>
      </defs>
      <use href={`#${id}-original`} />
      <g clipPath={`url(#${id}-surface)`}>
        <use href={`#${id}-original`} filter={`url(#${id}-pine)`} />
      </g>
    </>
  );
}

export function ClosedBow() {
  return <svg className="gatefold-bow" viewBox="0 0 1650 550" aria-hidden="true"><BowPhotograph /></svg>;
}

export const ribbonFilm = "/assets/wedding/chiffon-release.webp";

export function UnwindingBow({ onUntied }: { onUntied: () => void }) {
  const [playback, setPlayback] = useState<"loading" | "playing" | "skipped">("loading");

  useEffect(() => {
    if (playback === "skipped") {
      onUntied();
      return;
    }
    // Both ribbon ends clear the panels before the paper turns.
    const timer = playback === "playing"
      ? window.setTimeout(onUntied, 467)
      : window.setTimeout(() => setPlayback("skipped"), 1500);
    return () => window.clearTimeout(timer);
  }, [playback, onUntied]);

  if (playback === "skipped") return null;
  return (
    <img
      className="ribbon-film"
      data-playing={playback === "playing" || undefined}
      src={ribbonFilm}
      alt=""
      draggable="false"
      onLoad={() => setPlayback("playing")}
      onError={() => setPlayback("skipped")}
    />
  );
}
