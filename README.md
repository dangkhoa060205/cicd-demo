# cicd-demo

Ứng dụng mẫu cho chuỗi bài lab CI/CD (GitHub Actions → GHCR → Helm → Argo CD → K3s).

- `app/` : API FastAPI (`/`, `/healthz`, `/api/info`, `/api/add`)
- `tests/` : test bằng pytest
- `Dockerfile` : đóng gói image
- `charts/cicd-demo/` : Helm chart để deploy lên Kubernetes
- `argocd/application.yaml` : khai báo ứng dụng cho Argo CD
- `docs/solutions/` : file workflow mẫu của từng bài lab (lab03, lab04, lab05, lab08)

Chạy nhanh ở máy:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
pytest -v
uvicorn app.main:app --reload   # mở http://localhost:8000
```

Làm theo hướng dẫn lab để dựng pipeline đầy đủ.
