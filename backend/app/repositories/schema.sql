CREATE TABLE IF NOT EXISTS nodes (
    node        TEXT PRIMARY KEY,
    gpu_count   INTEGER NOT NULL,
    health_status TEXT NOT NULL DEFAULT 'unknown',
    updated_at  TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS anomalies (
    id            SERIAL PRIMARY KEY,
    node          TEXT NOT NULL,
    gpu_index     TEXT NOT NULL,
    anomaly_type  TEXT NOT NULL,
    severity      TEXT NOT NULL,
    metric_value  DOUBLE PRECISION NOT NULL,
    threshold     DOUBLE PRECISION NOT NULL,
    description   TEXT NOT NULL,
    detected_at   TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX IF NOT EXISTS idx_anomalies_node ON anomalies (node);
CREATE INDEX IF NOT EXISTS idx_anomalies_detected_at ON anomalies (detected_at DESC);

-- action_audit table is added Day 6 alongside the remediation service.

