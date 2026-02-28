"use client";

import { useEffect, useRef, useState, useCallback } from "react";
import type { WSMessage } from "@/types";

const WS_BASE = process.env.NEXT_PUBLIC_WS_URL || "ws://localhost:8000/api/v1/ws";

export function useWebSocket(clientId: string) {
  const [messages, setMessages] = useState<WSMessage[]>([]);
  const [connected, setConnected] = useState(false);
  const wsRef = useRef<WebSocket | null>(null);

  const connect = useCallback(() => {
    const ws = new WebSocket(`${WS_BASE}/${clientId}`);
    wsRef.current = ws;

    ws.onopen = () => setConnected(true);
    ws.onclose = () => {
      setConnected(false);
      setTimeout(connect, 3000);
    };
    ws.onmessage = (event) => {
      const msg: WSMessage = JSON.parse(event.data);
      setMessages((prev) => [...prev.slice(-99), msg]);
    };
  }, [clientId]);

  useEffect(() => {
    connect();
    return () => wsRef.current?.close();
  }, [connect]);

  return { messages, connected, lastMessage: messages[messages.length - 1] };
}
