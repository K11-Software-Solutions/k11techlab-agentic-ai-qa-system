# 14. How to Extend the Platform with New Agents and Integrations

This architecture is designed for extension. New capabilities should preserve state contract discipline.

## Add a new specialist agent

Minimal path:

1. Implement new agent class extending BaseQAAgent.
2. Define stable output shape and severity mapping.
3. Register suite type in Phase 2 dispatch map.
4. Add unit and integration coverage.
5. Update report aggregation if new metadata is introduced.

## Add a new MCP integration

1. Create a typed client in mcps.
2. Reuse base request and error handling patterns.
3. Wire client into mcp client factory.
4. Add health checks and timeout policy.

## Improve decision policy

Potential enhancements:

- dynamic risk thresholds by repository criticality
- weighted defect consensus instead of flat thresholds
- historical precision feedback loops for route tuning

## Hardening for enterprise environments

- migrate from SQLite to shared checkpoint backend
- introduce per-tenant isolation in multi-repo deployments
- add run provenance signing for regulated releases

## Product roadmap ideas

- richer policy-as-code for merge decisions
- auto-remediation proposal loops with approval gates
- expanded non-functional testing packs
- longitudinal trend dashboards over run history

Next: [Appendix A](../appendix/a-commands.md)
