import { usePolling } from "../../hooks/usePolling"
import { getReactionReport } from "../../services/api"

export function ReactionReport() {
  const {
    data,
    loading,
    error,
  } = usePolling(() => getReactionReport(), 3000)

  if (loading) {
    return (
      <div className="panel">
        <h2>Reaction Report</h2>
        Loading...
      </div>
    )
  }

  if (error || !data) {
    return (
      <div className="panel panel--error">
        Failed to load Reaction Report.
      </div>
    )
  }

  return (
    <div className="panel">
      <h2>Reaction Report</h2>

      <div className="reaction-grid">

        <div className="reaction-card">
          <div className="reaction-value">
            {data.successful_remediations}
          </div>

          <div className="reaction-label">
            Successful Remediations
          </div>
        </div>

        <div className="reaction-card">
          <div className="reaction-value">
            {data.avoided_downtime_minutes} min
          </div>

          <div className="reaction-label">
            Avoided Downtime
          </div>
        </div>

        <div className="reaction-card">
          <div className="reaction-value">
            {data.gpu_capacity_saved} GPU-min
          </div>

          <div className="reaction-label">
            GPU Capacity Saved
          </div>
        </div>

      </div>
    </div>
  )
}