from typing import Dict, Any

REQUIRED = {
    "terraform": ["reusable_module","remote_state","plan_required","env_separation","drift_detection","version_pinning","recovery_path"],
    "aws_kubernetes": ["network_owner","autoscaling","workload_identity","least_privilege","requests_limits","network_policy","rds_backup","static_delivery"],
    "cicd": ["pipeline","tests","security_gate","progressive_delivery","production_validation","rollback","multi_env_promotion"],
    "observability": ["prometheus","grafana","logs","slo","burn_rate_alerts","customer_impact_signal","owner","runbook"],
    "security": ["secrets","encryption","audit_evidence","vulnerability_scan","access_review","soc2_mapping","iso27001_mapping","hipaa_mapping","break_glass"],
    "customer": ["implementation_owner","environment_discovery","onboarding_checklist","training_delivered","runbook_handoff","adoption_success_criteria","gap_tracking","escalation_path"],
    "data": ["pipeline_owner","retry_policy","dead_letter","backpressure","idempotency","partition_strategy","capacity_headroom","lineage_retention_owner"],
}

def evaluate(spec: Dict[str, Any]):
    findings=[]
    for section, fields in REQUIRED.items():
        values=spec.get(section,{})
        for field in fields:
            if not values.get(field):
                findings.append(f"{section}.{field} is required")
    return {"allowed": not findings, "findings": findings}
