type Props = { rec?: { recommendation: string; confidence: number; risk: string } | null };
export default function RecommendationCard({ rec }: Props) {
  if (!rec) return null;
  const color =
    rec.recommendation === "BUY" ? "bg-green-600" :
    rec.recommendation === "SHORT" ? "bg-red-600" :
    rec.recommendation === "HOLD" ? "bg-yellow-600" : "bg-neutral-600";
  return (
    <div className="p-4 rounded border border-neutral-700/40">
      <div className="flex items-center justify-between">
        <div className="text-sm text-neutral-400">Final Recommendation</div>
        <div className="text-xs text-neutral-400">Risk: {rec.risk}</div>
      </div>
      <div className="mt-2 flex items-center gap-3">
        <div className={`px-3 py-1 rounded ${color}`}>{rec.recommendation}</div>
        <div className="text-sm text-neutral-300">Confidence: {rec.confidence}</div>
      </div>
    </div>
  );
}
