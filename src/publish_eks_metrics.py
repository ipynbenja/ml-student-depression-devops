import subprocess
import boto3

REGION = "us-east-1"
NAMESPACE = "StudentDepression/EKS"

cloudwatch = boto3.client("cloudwatch", region_name=REGION)

def kubectl_top(resource):
    result = subprocess.run(
        ["kubectl", "top", resource, "-A"] if resource == "pods"
        else ["kubectl", "top", resource],
        capture_output=True,
        text=True,
        check=True
    )
    return result.stdout.strip().splitlines()

def cpu_to_millicores(value):
    if value.endswith("m"):
        return float(value[:-1])
    if value.endswith("u"):
        return float(value[:-1]) / 1000
    if value.endswith("n"):
        return float(value[:-1]) / 1_000_000
    return float(value) * 1000

def memory_to_bytes(value):
    units = {
        "Ki": 1024,
        "Mi": 1024 ** 2,
        "Gi": 1024 ** 3,
        "Ti": 1024 ** 4,
        "K": 1000,
        "M": 1000 ** 2,
        "G": 1000 ** 3,
    }

    for unit, multiplier in units.items():
        if value.endswith(unit):
            return float(value[:-len(unit)]) * multiplier

    return float(value)

def publish(metrics):
    # CloudWatch PutMetricData admite hasta 1000 datos por llamada.
    for start in range(0, len(metrics), 1000):
        cloudwatch.put_metric_data(
            Namespace=NAMESPACE,
            MetricData=metrics[start:start + 1000]
        )

metrics = []

# MÉTRICAS DE NODOS
node_lines = kubectl_top("nodes")

for line in node_lines[1:]:
    columns = line.split()

    if len(columns) < 5:
        continue

    node, cpu, cpu_percent, memory, memory_percent = columns[:5]

    metrics.extend([
        {
            "MetricName": "NodeCPUUtilization",
            "Dimensions": [
                {"Name": "NodeName", "Value": node}
            ],
            "Value": float(cpu_percent.rstrip("%")),
            "Unit": "Percent"
        },
        {
            "MetricName": "NodeMemoryUtilization",
            "Dimensions": [
                {"Name": "NodeName", "Value": node}
            ],
            "Value": float(memory_percent.rstrip("%")),
            "Unit": "Percent"
        }
    ])

# MÉTRICAS DE PODS
pod_lines = kubectl_top("pods")

for line in pod_lines[1:]:
    columns = line.split()

    if len(columns) < 4:
        continue

    namespace, pod, cpu, memory = columns[:4]

    dimensions = [
        {"Name": "Namespace", "Value": namespace},
        {"Name": "PodName", "Value": pod}
    ]

    metrics.extend([
        {
            "MetricName": "PodCPUUsage",
            "Dimensions": dimensions,
            "Value": cpu_to_millicores(cpu),
            "Unit": "None"
        },
        {
            "MetricName": "PodMemoryUsage",
            "Dimensions": dimensions,
            "Value": memory_to_bytes(memory),
            "Unit": "Bytes"
        }
    ])

publish(metrics)

print(f"Se publicaron {len(metrics)} datos de métricas.")
print(f"Namespace: {NAMESPACE}")