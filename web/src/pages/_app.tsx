import type { AppProps } from "next/app";
import "../styles/globals.css";
import { useEffect, useState } from "react";
import clsx from "clsx";

export default function App({ Component, pageProps }: AppProps) {
  const [dark, setDark] = useState(true);
  useEffect(() => {
    document.documentElement.classList.toggle("dark", dark);
  }, [dark]);
  return (
    <div className={clsx("min-h-screen", dark ? "bg-neutral-900 text-white" : "bg-white text-neutral-900")}>
      <header className="border-b border-neutral-700/30 sticky top-0 backdrop-blur bg-black/30">
        <div className="container flex items-center justify-between py-3">
          <div className="font-semibold">AI Stock Platform</div>
          <div className="flex items-center gap-3">
            <button className="px-3 py-1 rounded bg-neutral-800 hover:bg-neutral-700" onClick={() => setDark(!dark)}>
              {dark ? "Light" : "Dark"}
            </button>
          </div>
        </div>
      </header>
      <main>
        <Component {...pageProps} />
      </main>
    </div>
  );
}
