export interface Device {
  id: number;
  name: string;
  device_type: string;
  status: string;
  location: string | null;
  created_at: string;
  updated_at: string;
}

export interface SensorData {
  device_id: string;
  temperature?: number;
  humidity?: number;
  timestamp: string;
}

export interface WSMessage {
  type: "sensor_data" | "device_status" | "command" | "error";
  payload: Record<string, unknown>;
  timestamp: string;
  source: string;
}
