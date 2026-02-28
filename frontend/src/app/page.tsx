"use client";

import { useState, useEffect } from "react";
import { StatusCard } from "@/components/dashboard/StatusCard";
import { RealtimeChart } from "@/components/charts/RealtimeChart";
import { useWebSocket } from "@/hooks/useWebSocket";

export default function Dashboard() {
  const { messages, connected } = useWebSocket("dashboard");
  const [chartData, setChartData] = useState<{ time: string; value: number }[]>([]);

  useEffect(() => {
    if (messages.length > 0) {
      const last = messages[messages.length - 1];
      const temp = (last.payload as Record<string, number>).temperature;
      if (temp !== undefined) {
        setChartData((prev) => [
          ...prev.slice(-29),
          { time: new Date().toLocaleTimeString(), value: temp },
        ]);
      }
    }
  }, [messages]);

  const lastMsg = messages[messages.length - 1];
  const temp = lastMsg ? (lastMsg.payload as Record<string, number>).temperature ?? "--" : "--";
  const humidity = lastMsg ? (lastMsg.payload as Record<string, number>).humidity ?? "--" : "--";

  return (
    <main className="p-4 max-w-4xl mx-auto space-y-6">
      <h1 className="text-2xl font-bold">Dashboard</h1>

      <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
        <StatusCard
          title="Status"
          value={connected ? "Online" : "Offline"}
          description="WebSocket connection"
        />
        <StatusCard title="Temperature" value={`${temp}°C`} />
        <StatusCard title="Humidity" value={`${humidity}%`} />
        <StatusCard title="Messages" value={messages.length} description="Total received" />
      </div>

      <RealtimeChart data={chartData} title="Temperature (°C)" unit="°C" />
    </main>
  );
}
