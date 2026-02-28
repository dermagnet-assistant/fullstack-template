"use client";

import { useEffect, useState, useCallback } from "react";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import type { Device } from "@/types";

const API_BASE = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000/api/v1";

export default function DevicesPage() {
  const [devices, setDevices] = useState<Device[]>([]);
  const [loading, setLoading] = useState(true);
  const [showForm, setShowForm] = useState(false);
  const [editingDevice, setEditingDevice] = useState<Device | null>(null);
  const [form, setForm] = useState({ name: "", device_type: "", location: "" });

  const fetchDevices = useCallback(async () => {
    try {
      const res = await fetch(`${API_BASE}/devices`);
      const json = await res.json();
      setDevices(json.data || []);
    } catch (err) {
      console.error("Failed to fetch devices:", err);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => { fetchDevices(); }, [fetchDevices]);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    const body = {
      name: form.name,
      device_type: form.device_type,
      location: form.location || null,
    };

    if (editingDevice) {
      await fetch(`${API_BASE}/devices/${editingDevice.id}`, {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body),
      });
    } else {
      await fetch(`${API_BASE}/devices`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body),
      });
    }
    resetForm();
    fetchDevices();
  };

  const handleDelete = async (id: number) => {
    if (!confirm("确认删除该设备？")) return;
    await fetch(`${API_BASE}/devices/${id}`, { method: "DELETE" });
    fetchDevices();
  };

  const handleEdit = (device: Device) => {
    setEditingDevice(device);
    setForm({
      name: device.name,
      device_type: device.device_type,
      location: device.location || "",
    });
    setShowForm(true);
  };

  const resetForm = () => {
    setForm({ name: "", device_type: "", location: "" });
    setEditingDevice(null);
    setShowForm(false);
  };

  const statusColor = (status: string) => {
    switch (status) {
      case "online": return "bg-green-500";
      case "offline": return "bg-gray-400";
      case "error": return "bg-red-500";
      default: return "bg-yellow-500";
    }
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <p className="text-muted-foreground">加载中...</p>
      </div>
    );
  }

  return (
    <div className="container mx-auto p-4 sm:p-6 lg:p-8 max-w-6xl">
      <div className="flex items-center justify-between mb-6">
        <h1 className="text-2xl font-bold">设备管理</h1>
        <Button onClick={() => { resetForm(); setShowForm(!showForm); }}>
          {showForm ? "取消" : "添加设备"}
        </Button>
      </div>

      {showForm && (
        <Card className="mb-6">
          <CardHeader>
            <CardTitle>{editingDevice ? "编辑设备" : "添加新设备"}</CardTitle>
          </CardHeader>
          <CardContent>
            <form onSubmit={handleSubmit} className="grid gap-4 sm:grid-cols-3">
              <input
                className="border rounded px-3 py-2"
                placeholder="设备名称"
                value={form.name}
                onChange={(e) => setForm({ ...form, name: e.target.value })}
                required
              />
              <input
                className="border rounded px-3 py-2"
                placeholder="设备类型"
                value={form.device_type}
                onChange={(e) => setForm({ ...form, device_type: e.target.value })}
                required
              />
              <input
                className="border rounded px-3 py-2"
                placeholder="位置（可选）"
                value={form.location}
                onChange={(e) => setForm({ ...form, location: e.target.value })}
              />
              <div className="sm:col-span-3 flex gap-2">
                <Button type="submit">{editingDevice ? "更新" : "创建"}</Button>
                {editingDevice && (
                  <Button type="button" variant="outline" onClick={resetForm}>
                    取消编辑
                  </Button>
                )}
              </div>
            </form>
          </CardContent>
        </Card>
      )}

      {devices.length === 0 ? (
        <Card>
          <CardContent className="py-12 text-center text-muted-foreground">
            暂无设备。点击"添加设备"创建第一个设备。
          </CardContent>
        </Card>
      ) : (
        <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {devices.map((device) => (
            <Card key={device.id}>
              <CardHeader className="pb-2">
                <div className="flex items-center justify-between">
                  <CardTitle className="text-lg">{device.name}</CardTitle>
                  <span className={`inline-block w-3 h-3 rounded-full ${statusColor(device.status)}`} />
                </div>
              </CardHeader>
              <CardContent>
                <dl className="text-sm space-y-1 text-muted-foreground">
                  <div className="flex justify-between">
                    <dt>类型</dt>
                    <dd>{device.device_type}</dd>
                  </div>
                  <div className="flex justify-between">
                    <dt>状态</dt>
                    <dd>{device.status}</dd>
                  </div>
                  {device.location && (
                    <div className="flex justify-between">
                      <dt>位置</dt>
                      <dd>{device.location}</dd>
                    </div>
                  )}
                </dl>
                <div className="flex gap-2 mt-4">
                  <Button size="sm" variant="outline" onClick={() => handleEdit(device)}>
                    编辑
                  </Button>
                  <Button size="sm" variant="outline" onClick={() => handleDelete(device.id)}>
                    删除
                  </Button>
                </div>
              </CardContent>
            </Card>
          ))}
        </div>
      )}
    </div>
  );
}
