# 11 · Storage — PV, PVC, StorageClass

## Objective

Give a pod data that survives pod deletion; explain binding, access modes,
reclaim policy, dynamic provisioning, and why databases are special.

## Lecture

Container filesystem dies with pod. **PersistentVolume (PV)** = actual storage
(disk/NFS/cloud volume). **PersistentVolumeClaim (PVC)** = pod's request
(size, access mode, class). **StorageClass** = template for dynamic
provisioning: PVC asks class → provisioner creates PV automatically
(Kind: local-path; EKS: EBS CSI gp3; EFS for shared RWX).
Access modes: **RWO** ReadWriteOnce (one node — most block disks),
**ROX** read-only many, **RWX** ReadWriteMany (shared filesystem).
Reclaim: **Delete** (PV+disk gone with PVC) vs **Retain** (keep for recovery).
`emptyDir` = scratch space living with pod; `hostPath` = node folder (avoid prod).
StatefulSet + `volumeClaimTemplates` gives each replica its own PVC.

```mermaid
flowchart LR
  Pod -->|mounts| PVC[PVC: 1Gi, RWO, class standard]
  PVC -->|binds| PV[PV provisioned by StorageClass]
  PV --> Disk[(Disk / local path / EBS)]
```

## Demo

```bash
kubectl apply -f modules/kubernetes-mastery/manifests/11-storage.yaml
kubectl get pvc,pv,storageclass
kubectl exec deploy/km-store -- sh -c 'echo hello-$(date +%s) >> /data/log.txt; cat /data/log.txt'
kubectl delete pod -l app=km-store; kubectl rollout status deploy/km-store
kubectl exec deploy/km-store -- cat /data/log.txt   # data survived pod death
```

## Break it / fix it

Request `storageClassName: does-not-exist` → PVC `Pending` forever,
`describe pvc` explains. Or request 1Ti on laptop → Pending (no capacity).
Pending PVC = storage debugging entry point, like Pending pod = scheduling.

## Interview questions

1. *PV vs PVC vs StorageClass?* Supply vs request vs provisioning template.
2. *RWO vs RWX, EBS vs EFS?* Block single-node vs shared filesystem.
3. *What happens to data when pod/PVC deleted?* Pod: survives via PVC.
   PVC: depends on reclaim policy.

## Checklist

- [ ] Data survived pod deletion; I saw a Pending PVC and read why
