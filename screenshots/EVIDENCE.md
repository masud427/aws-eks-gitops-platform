# Screenshot evidence

Selected original screenshots from the project conversation; image bytes unchanged. Review before publishing: some screenshots contain AWS account IDs, resource IDs, endpoints or local usernames. Credential troubleshooting and public IP screenshots were excluded.

## Limitations
- CI/CD success screenshot includes successful Trivy and ECR push steps, but no standalone successful detailed Trivy report or ECR image inventory was selected.
- HPA reached four replicas, but one pod was Pending in the scale-up screenshot; do not claim four ready pods. Scale-down to two is shown.
- Workflow was manually triggered in the observed run; automatic push triggering is not established by this evidence.
- Cleanup checks cover the listed resources in Frankfurt, not every AWS service or region.
- No new experiments or AWS resources were created.

## Source mapping
- `01-terraform-validation.webp` — `image(20261231-182804).webp`
- `02-local-docker-test.webp` — `image(20270101-000916).webp`
- `03-helm-render-and-lint.webp` — `image(20270101-005031).webp`
- `04-terraform-apply.webp` — `image(20270101-133730).webp`
- `05-github-actions-success.webp` — `image(20270101-145155).webp`
- `06-helm-image-update.webp` — `image(20270101-145245).webp`
- `07-argocd-and-node-status.webp` — `image(20270101-145450).webp`
- `08-alb-api-test.webp` — `image(20270101-145747).webp`
- `09-argocd-ui.webp` — `image(20270101-150022).webp`
- `10-api-version-two.webp` — `image(20270101-150603).webp`
- `11-load-generator.webp` — `image(20270101-150738).webp`
- `12-hpa-scale-up-four-requested.webp` — `image(20270101-150945).webp`
- `13-hpa-scale-down.webp` — `image(20270101-151759).webp`
- `14-prometheus-running.webp` — `image(20270101-151957).webp`
- `15-grafana-pods-and-replicas.webp` — `image(20270101-155019).webp`
- `16-grafana-cpu.webp` — `image(20270101-155128).webp`
- `17-grafana-memory.webp` — `image(20270101-155301).webp`
- `18-grafana-dashboard.webp` — `image(20270101-155522).webp`
- `19-dashboard-git-push.webp` — `image(20270101-155958).webp`
- `20-final-platform-health.webp` — `image(20270101-160050).webp`
- `21-alb-and-target-group-cleanup.webp` — `image(20270101-160421).webp`
- `22-terraform-destroy.webp` — `image(20270101-161701).webp`
- `23-aws-cleanup.webp` — `image(20270101-161822).webp`
- `24-repository-files.webp` — `image(20270101-162039).webp`
