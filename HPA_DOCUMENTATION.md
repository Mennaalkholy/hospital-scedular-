# Horizontal Pod Autoscaler (HPA) Configuration

## Overview

The Horizontal Pod Autoscaler automatically scales the Hospital Scheduler deployment based on CPU and memory utilization.

## Prerequisites

1. Ensure metrics-server is installed:
   ```bash
   kubectl apply -f https://github.com/kubernetes-sigs/metrics-server/releases/latest/download/components.yaml
   ```

2. Update deployment with resource requests/limits:
   
   **Windows (PowerShell):**
   ```powershell
   kubectl set resources deployment hospital-scheduler --requests=cpu=500m,memory=512Mi --limits=cpu=2000m,memory=2Gi
   ```
   
   **Linux/Mac:**
   ```bash
   kubectl set resources deployment hospital-scheduler \
     --requests=cpu=500m,memory=512Mi \
     --limits=cpu=2000m,memory=2Gi
   ```

## Create HPA Using kubectl Commands

### Basic HPA (CPU only)

**Windows (PowerShell):**
```powershell
kubectl autoscale deployment hospital-scheduler --min=2 --max=10 --cpu=70%
```

**Linux/Mac:**
```bash
kubectl autoscale deployment hospital-scheduler \
  --min=2 \
  --max=10 \
  --cpu=70%
```

### Advanced HPA (CPU and Memory)

**Step 1: Create HPA with CPU target**

**Windows (PowerShell):**
```powershell
kubectl autoscale deployment hospital-scheduler --min=2 --max=10 --cpu=70%
```

**Linux/Mac:**
```bash
kubectl autoscale deployment hospital-scheduler \
  --min=2 \
  --max=10 \
  --cpu=70%
```

**Step 2: Edit HPA to add memory metric**
```bash
kubectl edit hpa hospital-scheduler
```

Then add memory metric in the metrics section:
```yaml
metrics:
- type: Resource
  resource:
    name: cpu
    target:
      type: Utilization
      averageUtilization: 70
- type: Resource
  resource:
    name: memory
    target:
      type: Utilization
      averageUtilization: 80
```

### Alternative: Create HPA with kubectl create command

**Windows (PowerShell):**
```powershell
kubectl create autoscaler hospital-scheduler-hpa --min=2 --max=10 --cpu=70% --target=deployment/hospital-scheduler
```

**Linux/Mac:**
```bash
kubectl create autoscaler hospital-scheduler-hpa \
  --min=2 \
  --max=10 \
  --cpu=70% \
  --target=deployment/hospital-scheduler
```

## Verify HPA

```bash
# Check HPA status
kubectl get hpa

# Get detailed information
kubectl describe hpa hospital-scheduler

# Watch HPA in real-time
kubectl get hpa hospital-scheduler -w
```

## Key Settings

- **Min Replicas**: 2 (high availability)
- **Max Replicas**: 10 (peak load handling)
- **CPU Threshold**: 70%
- **Memory Threshold**: 80% (requires manual edit)

## How It Works

- **Scale Up**: When CPU > 70% OR Memory > 80%, HPA increases pod count
- **Scale Down**: When CPU < 70% AND Memory < 80%, HPA decreases pod count
- Scaling happens automatically based on observed metrics

## Update HPA Settings

**Update min/max replicas:**

**Windows (PowerShell):**
```powershell
kubectl autoscale deployment hospital-scheduler --min=3 --max=15 --cpu=70%
```

**Linux/Mac:**
```bash
kubectl autoscale deployment hospital-scheduler \
  --min=3 \
  --max=15 \
  --cpu=70%
```

**Update CPU threshold:**
```bash
kubectl patch hpa hospital-scheduler -p '{"spec":{"metrics":[{"type":"Resource","resource":{"name":"cpu","target":{"type":"Utilization","averageUtilization":75}}}]}}'
```

## Delete HPA

```bash
kubectl delete hpa hospital-scheduler
```
