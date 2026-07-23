import type { NodeState } from "../../types/api"
import { HealthBadge } from "../shared/StatusBadge"

export function NodeCard({ node }: { node: NodeState }) {
  const gpu = node.gpus[0]
  return (
    <div className={`node-card node-card--${node.health_status}`}>
      <div className="node-card__header">
        <span className="node-card__name">{node.node}</span>
        <HealthBadge status={node.health_status} />
      </div>
      {gpu && (
        <div className="node-card__metrics">
          <div>Temp: {gpu.temperature_celsius.toFixed(1)}°C</div>
          <div>Util: {gpu.utilization_percent.toFixed(0)}%</div>
          <div>Power: {gpu.power_watts.toFixed(0)}W</div>
          {gpu.xid_error_code > 0 && <div className="node-card__alert">XID {gpu.xid_error_code}</div>}
          {gpu.ecc_sbe_total > 0 && <div className="node-card__alert">ECC errors: {gpu.ecc_sbe_total}</div>}
        </div>
      )}
    </div>
  )
}
