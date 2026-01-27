import Link from "next/link";
import { useEffect, useState } from "react";

export default function Home() {
  const [mode, setMode] = useState<"online"|"offline">("offline");
  const [search, setSearch] = useState("");
  const [watchlist, setWatchlist] = useState<{ticker:string}[]>([]);

  useEffect(() => {
    fetch("http://localhost:8000/mode").then(r=>r.json()).then(d => setMode(d.online ? "online":"offline"));
    fetch("http://localhost:8000/watchlist").then(r=>r.json()).then(d => setWatchlist(d.items || []));
  }, []);

  return (
    <div className="container space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <div className="text-2xl font-semibold">India Market Dashboard</div>
          <div className="text-sm text-neutral-400">Mode: {mode} | Market: NSE/BSE</div>
        </div>
        <div className="flex items-center gap-2">
          <input value={search} onChange={e=>setSearch(e.target.value)} className="px-3 py-2 rounded bg-neutral-800 border border-neutral-700" placeholder="Search (e.g., RELIANCE, TCS)" />
          {search && <Link className="px-3 py-2 rounded bg-blue-600" href={`/stock/${search.toUpperCase()}`}>Analyze</Link>}
          <Link href="/import" className="px-3 py-2 rounded bg-gray-700 hover:bg-gray-600">Import</Link>
          <Link href="/settings" className="px-3 py-2 rounded bg-gray-700 hover:bg-gray-600">Settings</Link>
        </div>
      </div>

      <div className="grid md:grid-cols-3 gap-4">
        <div className="p-4 rounded border border-neutral-700/40">
          <div className="text-sm text-neutral-400">Major Indices</div>
          <div className="mt-2 text-neutral-300 text-sm">S&P 500, NASDAQ, NIFTY (placeholder)</div>
        </div>
        <div className="p-4 rounded border border-neutral-700/40">
          <div className="text-sm text-neutral-400">Market Sentiment</div>
          <div className="mt-2 text-neutral-300 text-sm">Bullish / Neutral / Bearish (aggregated placeholder)</div>
        </div>
        <div className="p-4 rounded border border-neutral-700/40">
          <div className="text-sm text-neutral-400">Recently Analyzed</div>
          <div className="mt-2 text-neutral-300 text-sm">AAPL, TSLA, MSFT (placeholder)</div>
        </div>
      </div>

      <div className="p-4 rounded border border-neutral-700/40">
        <div className="text-sm text-neutral-400 mb-2">Watchlist</div>
        <div className="flex flex-wrap gap-2">
          {watchlist.map(w => <Link key={w.ticker} className="px-3 py-1 rounded bg-neutral-800 border border-neutral-700" href={`/stock/${w.ticker}`}>{w.ticker}</Link>)}
        </div>
      </div>
    </div>
  );
}
