import { useRouter } from "next/router";
import { useEffect, useState } from "react";
import Chart from "../../components/Chart";
import SentimentGauge from "../../components/SentimentGauge";
import RecommendationCard from "../../components/RecommendationCard";

type Analysis = {
  ticker: string;
  mode: string;
  current_price: number;
  tech_signal: string;
  rsi?: number;
  macd?: number;
  fundamentals: any;
  sentiment: { Score?: number; Sentiment?: string; Sample_Headlines?: string[] };
};

export default function StockPage() {
  const router = useRouter();
  const { ticker } = router.query;
  const [data, setData] = useState<{ date: string; close: number }[]>([]);
  const [analysis, setAnalysis] = useState<Analysis | null>(null);
  const [rec, setRec] = useState<{ recommendation: string; confidence: number; risk: string } | null>(null);

  useEffect(() => {
    if (!ticker) return;
    (async () => {
      const resData = await fetch(`http://localhost:8000/stocks/${ticker}/data`).then(r => r.json());
      const resAnalysis = await fetch(`http://localhost:8000/stocks/${ticker}/analysis`).then(r => r.json());
      setAnalysis(resAnalysis);
      const series = (resData.index || []).map((d: string, i: number) => ({ date: d, close: resData.close[i] }));
      setData(series);
      const rep = await fetch(`http://localhost:8000/reports/${ticker}/generate`, { method: "POST" }).then(r=>r.json());
      setRec(rep.recommendation);
    })();
  }, [ticker]);

  if (!ticker) return null;
  return (
    <div className="container space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <div className="text-2xl font-semibold">{ticker}</div>
          <div className="text-sm text-neutral-400">Mode: {analysis?.mode} · Price: ₹{analysis?.current_price}</div>
        </div>
        <a className="px-3 py-2 rounded bg-blue-600" href={`/api/report/${ticker}`} target="_blank" rel="noreferrer">Open Report</a>
      </div>

      <div className="grid md:grid-cols-3 gap-4">
        <div className="md:col-span-2 space-y-4">
          <Chart data={data} />
          <div className="grid md:grid-cols-2 gap-4">
            <div className="p-4 rounded border border-neutral-700/40">
              <div className="text-sm text-neutral-400">Technical Indicators</div>
              <div className="mt-2 text-neutral-300 text-sm">RSI: {analysis?.rsi ?? "N/A"} · MACD: {analysis?.macd ?? "N/A"} · Signal: {analysis?.tech_signal}</div>
            </div>
            <SentimentGauge score={analysis?.sentiment?.Score} verdict={analysis?.sentiment?.Sentiment} />
          </div>
        </div>
        <div className="space-y-4">
          <div className="p-4 rounded border border-neutral-700/40">
            <div className="text-sm text-neutral-400">Company Overview</div>
            <div className="mt-2 text-neutral-300 text-sm">
              <p className="mb-2">{analysis?.fundamentals?.summary}</p>
              <div className="grid grid-cols-2 gap-2 text-xs">
                 <div>Sector: {analysis?.fundamentals?.Sector || "N/A"}</div>
                 <div>P/E: {analysis?.fundamentals?.PE_Ratio || "N/A"}</div>
                 <div>PEG: {analysis?.fundamentals?.PEG_Ratio || "N/A"}</div>
                 <div>Mkt Cap: {analysis?.fundamentals?.['Market Cap'] || "N/A"}</div>
              </div>
            </div>
            {analysis?.fundamentals?.strengths?.length > 0 && (
              <div className="mt-4">
                <div className="text-xs text-green-400 font-semibold mb-1">Strengths</div>
                <ul className="list-disc list-inside text-xs text-neutral-400">
                  {analysis?.fundamentals?.strengths.slice(0, 3).map((s: string, i: number) => <li key={i}>{s}</li>)}
                </ul>
              </div>
            )}
          </div>
          <RecommendationCard rec={rec} />
        </div>
      </div>
    </div>
  );
}
