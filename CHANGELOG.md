# Changelog

All notable changes to plugforge are documented here.

## [0.1.0] - 2026-08-18

### Added
- Plugin registry: publish, versioning (SemVer), namespaces, inverted-index search.
- Security scanner: 15 built-in static rules, suspicious-API capability detection,
  dependency/SBOM scan with blocklist, CVSS 3.1 scorer, heuristic malware detector.
- Signature & provenance: Ed25519 signing, manifest verification, hash-chain log.
- Dependency resolver: topological ordering, version-range conflict detection.
- Installer: local-dir + URL install, lockfile, rollback, security gate.
- Policy engine: license compliance + severity thresholds + network denial.
- FastAPI control plane (14+ routes) + Python SDK + TypeScript SDK.
- React dark-theme console (search, browse, security dashboard).
- CLI: search / list / install / publish / scan / verify / doctor / remove / serve.
- Deployment: Docker, docker-compose, Kubernetes, Helm, GitHub Actions CI + CodeQL.
- 20+ docs, 30+ unit tests, 3 example plugins.
