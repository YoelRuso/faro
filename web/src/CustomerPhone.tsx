import { CircleX, LoaderCircle, ShoppingBag } from "lucide-react";
import { useEffect, useState } from "react";

type Props = {
  waitMs: number;
  errorCode: string;
  /** The visitor is looking, so the purchase can start. */
  isVisible: boolean;
};

/** A customer who tries to buy. It waits as long as the real ones, and gets their error. */
export function CustomerPhone({ waitMs, errorCode, isVisible }: Props) {
  const [hasFailed, setHasFailed] = useState(false);
  useEffect(() => {
    if (!isVisible) return;
    const timer = setTimeout(() => setHasFailed(true), waitMs);
    return () => clearTimeout(timer);
  }, [isVisible, waitMs]);

  return (
    <div className="flex h-33 w-20 flex-col items-center rounded-xl border-2 border-foreground/70 bg-card px-1 pt-1.5 pb-2 text-center text-[0.6875rem] leading-tight">
      <span className="h-1 w-5 rounded-full bg-foreground/30" />
      <ShoppingBag strokeWidth={1.5} className="mt-2 size-6" />
      {hasFailed ? (
        <div className="appear mt-auto flex flex-col items-center gap-1 text-destructive">
          <CircleX className="size-5" />
          No se pudo comprar
          <span className="text-muted-foreground">Error {errorCode}</span>
        </div>
      ) : (
        <div className="mt-auto mb-3 flex flex-col items-center gap-2 text-muted-foreground">
          <LoaderCircle className="size-5 motion-safe:animate-spin" />
          Comprando…
        </div>
      )}
    </div>
  );
}
