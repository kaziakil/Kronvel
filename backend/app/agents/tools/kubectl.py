"""
Agent tool: scoped, policy-relevant Kubernetes actions.

SECURITY-SENSITIVE — see SECURITY.md. This tool intentionally exposes only an
explicit allowlist of safe, reversible actions (cordon/uncordon a node). No
delete, no exec, no arbitrary kubectl passthrough. The credentials used here
must be the scoped kronvel-agent ServiceAccount from Task 1 — never a
cluster-admin context. Any expansion of ALLOWED_ACTIONS requires explicit
security review per SECURITY.md, not routine approval.

Defaults to dry_run=True. The policy gate that decides when dry_run may be
overridden is built Day 5-6 (agents/policy.py) — this tool itself has no
opinion on whether an action *should* run, only on whether it's allowed to
exist at all and what happens when it's told to actually execute.
"""
import logging

from kubernetes import client as k8s_client
from kubernetes import config as k8s_config
from kubernetes.client.rest import ApiException

logger = logging.getLogger("kronvel.agents.tools.kubectl")

ALLOWED_ACTIONS = {"cordon", "uncordon"}


class KubectlTool:
    name = "kubectl_action"
    description = (
        "Execute a scoped, allowlisted Kubernetes action (cordon or uncordon a node). "
        "Defaults to dry_run=True; live execution must be explicitly requested."
    )

    def __init__(self, kubeconfig_path: str | None = None, in_cluster: bool = False):
        if in_cluster:
            k8s_config.load_incluster_config()
        else:
            k8s_config.load_kube_config(config_file=kubeconfig_path)
        self._api = k8s_client.CoreV1Api()

    async def run(self, action: str, node: str, dry_run: bool = True) -> dict:
        if action not in ALLOWED_ACTIONS:
            raise ValueError(f"Action '{action}' is not in the allowlist {ALLOWED_ACTIONS}")

        unschedulable = action == "cordon"

        if dry_run:
            logger.info("[DRY RUN] Would set node '%s' unschedulable=%s", node, unschedulable)
            return {"node": node, "action": action, "dry_run": True, "executed": False}

        body = {"spec": {"unschedulable": unschedulable}}
        try:
            self._api.patch_node(node, body)
        except ApiException as exc:
            logger.error("kubectl action '%s' failed for node '%s': %s", action, node, exc)
            raise
        logger.info("Executed '%s' on node '%s'", action, node)
        return {"node": node, "action": action, "dry_run": False, "executed": True}
    