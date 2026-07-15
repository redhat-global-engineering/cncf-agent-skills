# Landscape → `projects/<slug>/` overrides

Edit [`corpus-slug-overrides.json`](corpus-slug-overrides.json) (used by [`dd-corpus-inventory.sh`](${TOC_PRIVATE_ROOT}/scripts/dd-corpus-inventory.sh)).

| Landscape name / key | `projects/` slug |
| :--- | :--- |
| OpenTelemetry | `open-telemetry` |
| wasmCloud | `wasmcloud` |
| HAMi | `hami` |
| OpenFGA | `openfga` |
| KServe | `kserve` |
| Kyverno | `kyverno` |
| Dapr | `dapr` |
| Open Policy Agent (OPA) | `open-policy-agent` (not `opa`; artifacts live under `open-policy-agent/`) |
| SPIFFE / SPIRE | `spiffe-spire` (joint incubation/graduation evaluation; same `projects/` folder) |
| Emissary-Ingress | `emissary-ingress` (incubation doc: `ambassadorapigateway.adoc`; formerly Ambassador — [cncf/toc#435](https://github.com/cncf/toc/pull/435)) |
| The Update Framework (TUF) | `tuf` (not `the-update-framework-tuf`; see [projects/tuf](https://github.com/cncf/toc/tree/main/projects/tuf)) |
| CubeFS | `cubefs` (landscape `lfx_slug: chubaofs`; legacy incubation/sandbox under [projects/chubaofs](https://github.com/cncf/toc/tree/main/projects/chubaofs)) |

Filename aliases (no `incubation` in name): [`corpus-artifact-aliases.json`](corpus-artifact-aliases.json).

Add rows when gap report shows **resolved slug** but no directory — usually a new override or a missing `projects/` folder on `cncf/toc`.
