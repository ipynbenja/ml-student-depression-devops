
import subprocess
import boto3
from statistics import mean

REGION = "us-east-1"
NAMESPACE = "StudentDepression/EKS"

CLUSTER_NAME = "eks-devops-1"
APPLICATION_NAME = "StudentDepression"
APPLICATION_NAMESPACE = "default"
DEPLOYMENT_PREFIX = "student-depression-"

cloudwatch = boto3.client("cloudwatch", region_name=REGION)


def kubectl_top(resource):
    command = (
        ["kubectl", "top", resource, "-A"]
        if resource == "pods"
        else ["kubectl", "top", resource]
    )

    result = subprocess.run(
        command,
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
    for start in range(0, len(metrics), 1000):
        cloudwatch.put_metric_data(
            Namespace=NAMESPACE,
            MetricData=metrics[start:start + 1000]
        )


metrics = []

node_lines = kubectl_top("nodes")

node_cpu_percentages = []
node_memory_percentages = []

for line in node_lines[1:]:
    columns = line.split()

    if len(columns) < 5:
        continue

    _, _, cpu_percent, _, memory_percent = columns[:5]

    node_cpu_percentages.append(
        float(cpu_percent.rstrip("%"))
    )

    node_memory_percentages.append(
        float(memory_percent.rstrip("%"))
    )

if node_cpu_percentages:
    metrics.extend([
        {
            "MetricName": "ClusterNodeCPUUtilization",
            "Dimensions": [
                {"Name": "ClusterName", "Value": CLUSTER_NAME}
            ],
            "Value": mean(node_cpu_percentages),
            "Unit": "Percent"
        },
        {
            "MetricName": "ClusterNodeMemoryUtilization",
            "Dimensions": [
                {"Name": "ClusterName", "Value": CLUSTER_NAME}
            ],
            "Value": mean(node_memory_percentages),
            "Unit": "Percent"
        }
    ])


pod_lines = kubectl_top("pods")

application_cpu = []
application_memory = []

for line in pod_lines[1:]:
    columns = line.split()

    if len(columns) < 4:
        continue

    namespace, pod, cpu, memory = columns[:4]

    if (
        namespace == APPLICATION_NAMESPACE
        and pod.startswith(DEPLOYMENT_PREFIX)
    ):
        application_cpu.append(cpu_to_millicores(cpu))
        application_memory.append(memory_to_bytes(memory))

if application_cpu:
    metrics.extend([
        {
            "MetricName": "ApplicationCPUUsage",
            "Dimensions": [
                {"Name": "Application", "Value": APPLICATION_NAME}
            ],
            "Value": sum(application_cpu),
            "Unit": "None"
        },
        {
            "MetricName": "ApplicationMemoryUsage",
            "Dimensions": [
                {"Name": "Application", "Value": APPLICATION_NAME}
            ],
            "Value": sum(application_memory),
            "Unit": "Bytes"
        }
    ])


if metrics:
    publish(metrics)

print(f"Se publicaron {len(metrics)} datos de métricas.")
print(f"Namespace: {NAMESPACE}")
print(f"Nodos monitoreados: {len(node_cpu_percentages)}")
print(f"Pods de la aplicación: {len(application_cpu)}")

if not application_cpu:
    print("Advertencia: no se encontraron pods de la aplicación.")
