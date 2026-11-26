-- INSOC-DT core schema (PostgreSQL). Changes go through PR; update docs/database.md too.

CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(64) UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    role VARCHAR(20) NOT NULL CHECK (role IN ('admin','analyst','network_engineer')),
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE devices (            -- monitored hosts / assets
    id SERIAL PRIMARY KEY,
    hostname VARCHAR(128),
    ip_address INET NOT NULL,
    mac_address MACADDR,
    vlan INT,
    device_type VARCHAR(32),
    criticality SMALLINT NOT NULL DEFAULT 1 CHECK (criticality BETWEEN 1 AND 5),
    is_allowlisted BOOLEAN NOT NULL DEFAULT FALSE
);

CREATE TABLE events (
    id BIGSERIAL PRIMARY KEY,
    ts TIMESTAMPTZ NOT NULL,
    source VARCHAR(16) NOT NULL,   -- suricata | zeek | wazuh
    event_type VARCHAR(64) NOT NULL,
    src_ip INET, dst_ip INET,
    src_port INT, dst_port INT,
    protocol VARCHAR(16),
    severity SMALLINT,
    raw JSONB
);
CREATE INDEX idx_events_ts ON events (ts);
CREATE INDEX idx_events_src_ip ON events (src_ip);

CREATE TABLE alerts (
    id BIGSERIAL PRIMARY KEY,
    event_id BIGINT REFERENCES events(id),
    ts TIMESTAMPTZ NOT NULL DEFAULT now(),
    alert_type VARCHAR(64) NOT NULL,
    detection_method VARCHAR(16) NOT NULL,  -- signature | behavioral | ml
    confidence REAL,
    status VARCHAR(16) NOT NULL DEFAULT 'new'
);

CREATE TABLE incidents (
    id BIGSERIAL PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    attack_type VARCHAR(64),
    source_ip INET,
    target_device_id INT REFERENCES devices(id),
    severity VARCHAR(16),
    risk_score SMALLINT CHECK (risk_score BETWEEN 0 AND 100),
    status VARCHAR(24) NOT NULL DEFAULT 'detected',
    owner_id INT REFERENCES users(id),
    evidence JSONB,
    resolution_notes TEXT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    closed_at TIMESTAMPTZ
);

CREATE TABLE incident_alerts (
    incident_id BIGINT REFERENCES incidents(id) ON DELETE CASCADE,
    alert_id BIGINT REFERENCES alerts(id) ON DELETE CASCADE,
    PRIMARY KEY (incident_id, alert_id)
);

CREATE TABLE responses (
    id BIGSERIAL PRIMARY KEY,
    incident_id BIGINT REFERENCES incidents(id),
    action VARCHAR(32) NOT NULL,     -- block_ip | isolate_host | quarantine_vlan ...
    target VARCHAR(64) NOT NULL,
    status VARCHAR(16) NOT NULL DEFAULT 'pending',  -- pending | applied | verified | rolled_back | failed
    expires_at TIMESTAMPTZ,
    executed_by VARCHAR(64),
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE network_devices (    -- digital twin inventory
    id SERIAL PRIMARY KEY,
    name VARCHAR(64) UNIQUE NOT NULL,
    device_type VARCHAR(24) NOT NULL,  -- router | switch | firewall | server | endpoint
    mgmt_ip INET,
    status VARCHAR(16) DEFAULT 'up'
);

CREATE TABLE links (
    id SERIAL PRIMARY KEY,
    a_device INT REFERENCES network_devices(id),
    a_interface VARCHAR(32),
    b_device INT REFERENCES network_devices(id),
    b_interface VARCHAR(32),
    state VARCHAR(8) DEFAULT 'up'
);

CREATE TABLE routes (
    id SERIAL PRIMARY KEY,
    device_id INT REFERENCES network_devices(id),
    prefix CIDR NOT NULL,
    next_hop INET,
    protocol VARCHAR(16),
    metric INT
);

CREATE TABLE configurations (
    id SERIAL PRIMARY KEY,
    device_id INT REFERENCES network_devices(id),
    version INT NOT NULL,
    config_text TEXT NOT NULL,
    captured_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE audit_logs (
    id BIGSERIAL PRIMARY KEY,
    ts TIMESTAMPTZ NOT NULL DEFAULT now(),
    actor VARCHAR(64) NOT NULL,
    action VARCHAR(64) NOT NULL,
    details JSONB
);
