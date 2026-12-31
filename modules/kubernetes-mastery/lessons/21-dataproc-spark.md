# 21 · Dataproc & Spark on Kubernetes (optional)

> Interpretation note: you asked for "Kubernetes and Dataproc". Dataproc is
> Google Cloud's managed Spark/Hadoop service — it is **not** Kubernetes and
> cannot run locally for $0. This chapter explains Dataproc, how Spark runs
> *on* Kubernetes locally instead, and how your Databricks CI/CD experience
> maps. Main track remains Kubernetes.

## Lecture

**Apache Spark**: distributed data processing; a **driver** coordinates
**executors** that process partitions in parallel. **Dataproc** (GCP) runs
Spark/Hadoop clusters managed for you (also Dataproc Serverless, and
Dataproc on GKE = Spark on Kubernetes). **Databricks** (your experience) is
the AWS/Azure/GCP lakehouse platform — different product, same Spark core.
Your TCS work deploys Databricks jobs via CI/CD; you do not configure
clusters — say so honestly, same pattern as EKS.

Spark on Kubernetes: driver pod asks API server to create executor pods;
needs RBAC (driver SA can create/delete pods), image with Spark + code,
shuffle/storage considerations, and the **Spark Operator** (Kubeflow/Google)
adds a `SparkApplication` CRD so you declare jobs like Deployments.
Local $0 practice: run Spark in Docker single-node first, then operator on
Kind with tiny data — concepts transfer, scale does not.

```mermaid
flowchart LR
  Submit[spark-submit / SparkApplication] --> Driver[Driver pod]
  Driver -->|creates via K8s API| E1[Executor pod] & E2[Executor pod]
  E1 & E2 --> Data[(Object storage: S3/GCS)]
```

## Demo (conceptual + local Docker, optional)

```bash
docker run --rm -it apache/spark:3.5.0 /opt/spark/bin/pyspark --version
# On Kind, operator path (heavy images; only on a laptop with 8GB+ free):
# helm repo add spark-operator https://kubeflow.github.io/spark-operator
# helm upgrade --install spark-operator spark-operator/spark-operator -n spark --create-namespace
kubectl apply --dry-run=client -f modules/kubernetes-mastery/manifests/21-spark-app.yaml
```

The sample SparkApplication validates as YAML; applying it needs the operator
CRD installed first — expected error without it is "no matches for kind".

## Interview questions

1. *Dataproc vs Databricks vs Spark on EKS?* GCP managed Spark vs lakehouse
   platform vs self-managed on Kubernetes.
2. *Driver vs executor?* Coordinates vs computes partitions.
3. *Why RBAC for Spark on K8s?* Driver creates executor pods via API.

## Checklist

- [ ] I can place Dataproc/Databricks/Spark-on-K8s correctly in one sentence each
