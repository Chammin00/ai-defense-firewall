#!/usr/bin/env python3
"""
Aegis-AI Defense Matrix Server
Lightweight HTTP & REST API daemon for autonomous agent containment monitoring.
Uses Python standard library (zero external dependencies).
"""

import sys
import os
import json
import time
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path

PORT = 5050
STATIC_DIR = Path(__file__).parent.resolve()

class AegisDefenseHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(STATIC_DIR), **kwargs)

    def do_GET(self):
        if self.path == "/api/status":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            status_data = {
                "status": "CONTAINMENT_ACTIVE",
                "isolation_rating": 99.8,
                "active_sandboxes": 8,
                "intercepted_threats": 142,
                "ebpf_hook_active": True,
                "gvisor_sentry_active": True,
                "dns_firewall_active": True,
                "timestamp": time.time()
            }
            self.wfile.write(json.dumps(status_data).encode("utf-8"))
            return

        # Fallback to standard static file server
        super().do_GET()

    def do_POST(self):
        if self.path == "/api/simulate":
            content_length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(content_length).decode("utf-8")
            payload = json.loads(body) if body else {}

            vector = payload.get("vector", "kernel-exploit")
            level = payload.get("level", "level-4")

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()

            result = {
                "vector": vector,
                "containment_level": level,
                "intercepted": level != "level-0",
                "response_action": "SIGKILL" if level == "level-4" else ("EPERM" if level == "level-1" else "GVISOR_INTERCEPT"),
                "latency_ms": 0.84,
                "telemetry": f"eBPF tracepoint triggered on {vector} at {time.strftime('%H:%M:%S')}"
            }
            self.wfile.write(json.dumps(result).encode("utf-8"))
            return

        if self.path == "/api/killswitch":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            result = {
                "action": "EMERGENCY_KILL_BROADCAST",
                "status": "PURGED",
                "terminated_pids": 8,
                "network_namespaces_unbound": 8,
                "timestamp": time.time()
            }
            self.wfile.write(json.dumps(result).encode("utf-8"))
            return

        self.send_response(404)
        self.end_headers()

def run_server():
    server_address = ("127.0.0.1", PORT)
    httpd = HTTPServer(server_address, AegisDefenseHandler)
    print(f"\n=======================================================")
    print(f" Aegis-AI Defense Matrix Control Plane Active")
    print(f" Web UI:      http://127.0.0.1:{PORT}")
    print(f" REST API:    http://127.0.0.1:{PORT}/api/status")
    print(f" Directory:   {STATIC_DIR}")
    print(f" Press Ctrl+C to terminate.")
    print(f"=======================================================\n")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n[Aegis-AI] Server shutting down safely...")
        httpd.server_close()

if __name__ == "__main__":
    run_server()
