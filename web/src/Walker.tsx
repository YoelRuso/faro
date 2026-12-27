import { type RefObject, useEffect, useLayoutEffect, useRef, useState } from "react";
import { Faro, type Gaze } from "./Faro";
import { useMediaQuery } from "./hooks/useMediaQuery";
import { getDistances, getRoute, getStops, type Layout, type Place, type Stop } from "./layouts";

const MS_PER_UNIT = 1.7;
const MIN_WALK_MS = 450;
const MAX_WALK_MS = 1500;

type Props = {
  layout: Layout;
  place: Place;
  /** Where Faro is drawn while the visitor is at the top of the page. */
  cover: RefObject<HTMLElement | null>;
  isHappy: boolean;
  onArrive: () => void;
};

/** Faro on the map. It walks to each new place and says when it arrives. */
export function Walker({ layout, place, cover, isHappy, onArrive }: Props) {
  const outer = useRef<HTMLDivElement>(null);
  const inner = useRef<HTMLDivElement>(null);
  const previous = useRef(place);
  const [isWalking, setIsWalking] = useState(false);
  const [gazeX, setGazeX] = useState<Gaze["x"]>(0);
  const isStill = useMediaQuery("(prefers-reduced-motion: reduce)");
  const { isScrolling, isOnCover } = useScrollFromCover(cover, outer, inner, isStill);
  const pointerX = usePointerSide(inner, isOnCover);

  // The latest function, without starting the walk again when it changes.
  const arrive = useRef(onArrive);
  useEffect(() => {
    arrive.current = onArrive;
  });

  useEffect(() => {
    const stops = getStops(layout, getRoute(layout, previous.current, place));
    const distances = getDistances(stops);
    const total = distances.at(-1)!;
    setGazeX(Math.sign(stops.at(-1)!.x - stops[0]!.x) as Gaze["x"]);
    previous.current = place;
    if (total === 0 || isStill) {
      arrive.current();
      return;
    }
    setIsWalking(true);
    const walk = outer.current!.animate(
      stops.map((stop, index) => ({ transform: toTransform(layout, stop), offset: distances[index]! / total })),
      { duration: Math.min(Math.max(total * MS_PER_UNIT, MIN_WALK_MS), MAX_WALK_MS) },
    );
    walk.onfinish = () => {
      setIsWalking(false);
      arrive.current();
    };
    return () => {
      walk.cancel();
      setIsWalking(false);
    };
  }, [layout, place, isStill]);

  const mood = isWalking || isScrolling ? "walking" : isHappy ? "happy" : "looking";
  let gaze: Gaze = { x: 0, y: 1 }; // to the place under its feet
  if (isWalking) gaze = { x: gazeX, y: 0 };
  else if (isOnCover) gaze = { x: pointerX, y: 0 };
  else if (isScrolling || isHappy) gaze = { x: 0, y: 0 };
  return (
    <div
      ref={outer}
      className="pointer-events-none absolute top-0 left-0 z-20 w-12 md:w-16"
      style={{ transform: toTransform(layout, { ...layout.places[place], onTop: true }) }}
    >
      <div ref={inner} className="origin-bottom">
        <Faro mood={mood} gaze={gaze} />
      </div>
    </div>
  );
}

/** The feet of Faro on a stop. 100cqw is the width of the map, and 28px half a button. */
function toTransform({ width }: Layout, { x, y, onTop }: Stop): string {
  const cqw = (value: number) => `${(value / width) * 100}cqw`;
  return `translate(calc(${cqw(x)} - 50%), calc(${cqw(y)} - 100% - ${onTop ? 28 : 0}px))`;
}

/** On the cover, Faro looks to the side where the pointer is. It starts looking at the title. */
function usePointerSide(faro: RefObject<HTMLElement | null>, isActive: boolean): Gaze["x"] {
  const [side, setSide] = useState<Gaze["x"]>(-1);
  useEffect(() => {
    if (!isActive) return;
    function onMove(event: PointerEvent) {
      const { left, width } = faro.current!.getBoundingClientRect();
      const distance = event.clientX - (left + width / 2);
      setSide(Math.abs(distance) < width / 2 ? 0 : (Math.sign(distance) as Gaze["x"]));
    }
    window.addEventListener("pointermove", onMove);
    return () => window.removeEventListener("pointermove", onMove);
  }, [faro, isActive]);
  return side;
}

/** Moves Faro from the cover to the map while the visitor scrolls. */
function useScrollFromCover(
  cover: RefObject<HTMLElement | null>,
  outer: RefObject<HTMLElement | null>,
  inner: RefObject<HTMLElement | null>,
  isStill: boolean,
): { isScrolling: boolean; isOnCover: boolean } {
  const [isScrolling, setIsScrolling] = useState(false);
  const [isOnCover, setIsOnCover] = useState(true);

  useLayoutEffect(() => {
    let timer = 0;
    function place() {
      const from = cover.current!.getBoundingClientRect();
      const to = outer.current!.getBoundingClientRect();
      const map = outer.current!.parentElement!.closest("section")!;
      const progress = Math.min(1, window.scrollY / map.offsetTop);
      // Without motion, Faro is in one of the two places and never in between.
      const left = isStill ? Math.round(1 - progress) : 1 - progress;
      const x = (from.left + from.width / 2 - (to.left + to.width / 2)) * left;
      const y = (from.bottom - to.bottom) * left;
      const scale = 1 + (from.width / to.width - 1) * left;
      inner.current!.style.transform = `translate(${x}px, ${y}px) scale(${scale})`;
      setIsOnCover(progress < 0.1);
      return progress;
    }
    function onScroll() {
      const progress = place();
      clearTimeout(timer);
      setIsScrolling(progress < 1 && !isStill);
      timer = window.setTimeout(() => setIsScrolling(false), 150);
    }
    place();
    window.addEventListener("scroll", onScroll, { passive: true });
    // Fonts and images can also move the cover, not only the window.
    const observer = new ResizeObserver(() => place());
    observer.observe(document.body);
    return () => {
      clearTimeout(timer);
      window.removeEventListener("scroll", onScroll);
      observer.disconnect();
    };
  }, [cover, outer, inner, isStill]);

  return { isScrolling, isOnCover };
}
