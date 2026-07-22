import numpy as np
import pandas as pd
import random

"""
SYNTHETIC DATA INFRASTRUCTURE GENERATION TOOLKIT
This module houses all localized data simulation engines used across 4 technical sectors.
Developers can call these functions to instantly spin up testing sandboxes with embedded friction.
"""

def generate_clinical_trial_data(n_patients=1000, seed=2026):
    """Healthcare Track: Simulates trial logs with missing elder biometrics."""
    np.random.seed(seed)
    patient_ids = [f"PT-{i:04d}" for i in range(1, n_patients + 1)]
    age = np.random.randint(18, 85, size=n_patients)
    bmi = np.random.normal(loc=26.5, scale=5.0, size=n_patients).round(1)
    drug_dosage_mg = np.random.choice([200, 400, 600, 800], size=n_patients)
    
    toxicity_score = (0.005 * drug_dosage_mg) + (0.12 * bmi) + (0.01 * age) - 5.0
    prob_adverse_event = 1 / (1 + np.exp(-toxicity_score))
    adverse_event = np.random.binomial(n=1, p=prob_adverse_event)
    
    df = pd.DataFrame({'PatientID': patient_ids, 'Age': age, 'BMI': bmi, 'Dosage_MG': drug_dosage_mg, 'AdverseEvent': adverse_event})
    df.loc[df['Age'] > 75, 'BMI'] = np.nan
    return df

def generate_llm_server_logs(n_logs=1500, seed=555):
    """Cloud Ops Track: Simulates server response latency with quadratic bottlenecks and hidden outages."""
    np.random.seed(seed)
    request_ids = [f"REQ-{i:05d}" for i in range(1, n_logs + 1)]
    prompt_tokens = np.random.exponential(scale=800, size=n_logs).astype(int) + 50
    concurrent_users = np.random.randint(10, 500, size=n_logs)
    
    base_latency = 120 + (0.15 * prompt_tokens) + (0.002 * (concurrent_users ** 2))
    noise = np.random.normal(0, 40, size=n_logs)
    latency_ms = np.clip(base_latency + noise, 50, None).round(1)
    api_cost_usd = ((prompt_tokens * 0.0015) / 1000).round(5)
    
    outage_indices = np.random.choice(n_logs, size=15, replace=False)
    latency_ms[outage_indices] = np.random.uniform(15000, 25000, size=15).round(1)
    
    return pd.DataFrame({'RequestID': request_ids, 'PromptTokens': prompt_tokens, 'ConcurrentUsers': concurrent_users, 'Latency_MS': latency_ms, 'Cost_USD': api_cost_usd})

def generate_monte_carlo_projections(n_simulations=2000, seed=42):
    """FinTech Track: Simulates financial market cap forecasting boundaries."""
    np.random.seed(seed)
    current_revenue_bn = 253.5
    base_net_margin = 0.55
    base_pe_multiple = 31.0
    
    simulated_market_caps = []
    simulated_revenues = []
    
    for _ in range(n_simulations):
        annual_growth_rate = np.random.uniform(0.15, 0.54)
        projected_rev_2028 = current_revenue_bn * ((1 + annual_growth_rate) ** 2)
        simulated_margin = base_net_margin - np.random.uniform(0.0, 0.08)
        projected_earnings = projected_rev_2028 * simulated_margin
        simulated_pe = base_pe_multiple * np.random.uniform(0.70, 1.15)
        
        simulated_market_caps.append(projected_earnings * simulated_pe)
        simulated_revenues.append(projected_rev_2028)
        
    return pd.DataFrame({'SimulationID': [f"SIM-{i:04d}" for i in range(1, n_simulations + 1)], 'ProjectedRevenue_BN': np.round(simulated_revenues, 2), 'ProjectedMarketCap_BN': np.round(simulated_market_caps, 2)})

def generate_iot_telemetry(n_readings=1200, seed=42):
    """Industrial IoT Track: Simulates streaming turbine variables with cubic physical output limits."""
    np.random.seed(seed)
    turbine_ids = [f"TURBINE-{np.random.randint(1, 6)}" for _ in range(n_readings)]
    wind_speed_mps = np.random.uniform(0, 30, size=n_readings).round(2)
    blade_pitch_deg = np.random.uniform(0, 45, size=n_readings).round(1)
    
    power_mw = 0.5 * 1.225 * (wind_speed_mps ** 3) * 0.45 / 10000  
    power_mw = np.where(wind_speed_mps > 25, 0.0, power_mw)       
    power_mw = np.where(wind_speed_mps < 3.5, 0.0, power_mw)      
    power_mw = power_mw * (1 - (blade_pitch_deg * 0.015))
    power_mw = np.clip(power_mw + np.random.normal(0, 0.1, size=n_readings), 0, 5.0).round(3)
    
    return pd.DataFrame({'TelemetryID': [f"TEL-{i:05d}" for i in range(1, n_readings + 1)], 'TurbineID': turbine_ids, 'WindSpeed_MPS': wind_speed_mps, 'BladePitch_Deg': blade_pitch_deg, 'PowerOutput_MW': power_mw})

def generate_firewall_logs(n_packets=2500):
    """Cybersecurity Track: Simulates firewall transactions with binary signature threats."""
    traffic_types = [
        {"port": 80, "proto": "HTTP", "payload": "GET /index.html HTTP/1.1", "origin": "Internal"},
        {"port": 443, "proto": "HTTPS", "payload": "POST /login SECURE_SESSION", "origin": "External"},
        {"port": 22, "proto": "SSH", "payload": "EXEC_ROOT_SHELL_SUDO_FORCE", "origin": "External_Unrecognized"},
        {"port": 3389, "proto": "RDP", "payload": "REMOTE_DESKTOP_BRUTE_FORCE_ATTEMPT", "origin": "Malicious_IP_Range"}
    ]
    logs = []
    for i in range(1, n_packets + 1):
        packet = random.choice(traffic_types)
        logs.append({
            "PacketID": f"PKT-{i:05d}", "Port": packet["port"], "Protocol": packet["proto"], 
            "Payload": packet["payload"], "Origin": packet["origin"]
        })
    return pd.DataFrame(logs)

def generate_server_audit_snapshots(n_servers=1200):
    """IT Operations Track: Simulates server profiles tracking baseline compliance drifts."""
    os_types = ['Ubuntu_Linux_22.04', 'Windows_Server_2022', 'RedHat_Enterprise_9']
    update_policies = ['Enabled_Auto', 'Disabled_Manual']
    ssh_root_policies = ['PermitRootLogin_No', 'PermitRootLogin_Yes']
    
    logs = []
    for i in range(1, n_servers + 1):
        logs.append({
            "ServerID": f"SRV-{i:04d}", "OS": random.choice(os_types), 
            "AutoUpdates": random.choice(update_policies), "RootAccess": random.choice(ssh_root_policies),
            "ActiveSessions": random.randint(0, 150)
        })
    return pd.DataFrame(logs)

def generate_cloud_finops_telemetry(n_nodes=1500):
    """Cloud FinOps Track: Simulates cloud provider hypervisor capacity usage records."""
    cloud_providers = ['AWS_us-east-1', 'Azure_westeurope', 'AWS_ap-northeast-1']
    instance_tiers = ['m5.xlarge_Production', 't3.medium_Staging', 'c6g.2xlarge_Dev']
    
    logs = []
    for i in range(1, n_nodes + 1):
        tier = random.choice(instance_tiers)
        cost = 0.38 if 'xlarge' in tier else (0.16 if 'medium' in tier else 0.68)
        logs.append({
            "NodeID": f"NODE-{i:05d}", "CloudZone": random.choice(cloud_providers), "Tier": tier,
            "CPU_Util": round(random.uniform(0.5, 98.5), 1), "HourlyCost": cost
        })
    return pd.DataFrame(logs)
