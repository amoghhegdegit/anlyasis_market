import { LineChart, Line, XAxis, YAxis, Tooltip, ResponsiveContainer } from "recharts";

type Props = { data: { date: string; close: number }[] };
export default function Chart({ data }: Props) {
  return (
    <div className="p-4 rounded border border-neutral-700/40">
      <div className="text-sm text-neutral-400 mb-2">Price (Close)</div>
      <div style={{ width: "100%", height: 300 }}>
        <ResponsiveContainer>
          <LineChart data={data}>
            <XAxis dataKey="date" hide />
            <YAxis hide />
            <Tooltip />
            <Line type="monotone" dataKey="close" stroke="#60a5fa" dot={false} />
          </LineChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}
