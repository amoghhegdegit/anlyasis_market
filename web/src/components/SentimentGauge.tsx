type Props = { score?: number; verdict?: string };
export default function SentimentGauge({ score = 0, verdict = "NEUTRAL" }: Props) {
  const pct = Math.min(100, Math.max(0, Math.round(((score ?? 0) + 1) * 50)));
  const color = verdict === "POSITIVE" ? "bg-green-600" : verdict === "NEGATIVE" ? "bg-red-600" : "bg-neutral-600";
  return (
    <div className="p-4 rounded border border-neutral-700/40">
      <div className="text-sm text-neutral-400">News Sentiment</div>
      <div className="mt-2 h-2 bg-neutral-700 rounded relative">
        <div className={`h-2 ${color} rounded`} style={{ width: `${pct}%` }} />
      </div>
      <div className="mt-2 text-sm text-neutral-300">Verdict: {verdict} · Score: {score}</div>
    </div>
  );
}
