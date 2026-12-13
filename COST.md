# AI381 Lab 5 - Cost Comparison
## Azure Kubernetes Service (AKS) vs Azure Container Apps (ACA)

**Project:** Churn Prediction API  
**Course:** AI381 - Machine Learning Operations

---

## 1. Workload Assumptions

This comparison evaluates two deployment options for the same containerized Churn Prediction FastAPI service.

### Option A: Azure Kubernetes Service (AKS)
- One AKS cluster.
- Two small worker nodes.
- Azure Load Balancer.
- Prometheus and Grafana monitoring.
- Kubernetes-based deployment and scaling.

### Option B: Azure Container Apps (ACA)
- One Azure Container App.
- Consumption Plan.
- Automatic scaling based on incoming HTTP requests.
- Minimum replicas set to zero (Scale to Zero).
- No need to manage Kubernetes worker nodes.

---

## 2. Cost Comparison

| Cost Component | AKS | Azure Container Apps |
|---|---|---|
| Compute | Two worker nodes must remain provisioned. | Pay based on actual resource consumption. |
| Idle Cost | Node costs continue even with no traffic. | Can scale to zero when idle. |
| Load Balancer | Additional networking costs may apply. | Built-in ingress is available. |
| Monitoring | Prometheus, Grafana, and logging resources may add costs. | Azure Monitor and Log Analytics may add costs. |
| Scaling | Kubernetes HPA and cluster autoscaling. | Automatic scaling based on HTTP traffic. |
| Management | Requires Kubernetes cluster administration. | Azure manages most infrastructure. |
| Complexity | Higher operational complexity. | Simpler deployment and management. |

---

## 3. AKS Cost Analysis

AKS provides full Kubernetes capabilities and control.

However, deploying the churn API using two small worker nodes creates a baseline infrastructure cost.

Even when the application receives no requests, the worker nodes remain provisioned and generate compute costs.

Additional costs may include:

- Azure Load Balancer.
- Managed disks.
- Networking resources.
- Monitoring and logging.
- Additional cluster management fees depending on the selected pricing tier.

The AKS Free tier removes the cluster management fee, but worker nodes and supporting resources are still charged.

AKS is suitable for applications that require advanced Kubernetes capabilities, multiple microservices, and greater infrastructure control.

---

## 4. Azure Container Apps Cost Analysis

Azure Container Apps provides a simpler way to deploy containerized applications without managing Kubernetes worker nodes.

Using the Consumption Plan, the application can automatically scale based on incoming requests.

An important feature is **Scale to Zero**.

When there are no incoming requests, the application can scale down to zero replicas.

This reduces compute costs during idle periods.

Azure Container Apps Consumption also provides monthly free grants per subscription:

- 180,000 vCPU-seconds.
- 360,000 GiB-seconds.
- 2 million HTTP requests.

Usage beyond the free grants is billed according to consumption.

Other connected resources, such as monitoring and networking, may still generate costs.

---

## 5. Recommendation

For the Churn Prediction API, Azure Container Apps Consumption is likely to be the more economical and simpler deployment option.

The main reasons are:

1. Scale to Zero reduces costs when the application is idle.
2. No need to maintain two Kubernetes worker nodes.
3. Less infrastructure management.
4. Automatic scaling based on incoming requests.
5. Suitable for small applications with variable traffic.

However, AKS is a better option when full Kubernetes control, advanced orchestration, or multiple interconnected services are required.

---

## 6. Cost Optimization Recommendations

To reduce deployment costs:

- Use Azure Container Apps Consumption Plan.
- Configure minimum replicas to zero when cold starts are acceptable.
- Set appropriate CPU and memory limits.
- Configure maximum replica limits.
- Monitor resource consumption.
- Avoid unnecessary running resources.
- Configure Azure Cost Management budgets and alerts.
- Monitor logging and storage costs.

---

## 7. Conclusion

Both AKS and Azure Container Apps can successfully host the Churn Prediction API.

AKS provides more control and advanced Kubernetes capabilities, but maintaining worker nodes creates a baseline cost even when the application is idle.

Azure Container Apps provides a simpler and potentially cheaper solution for this workload because it supports automatic scaling and scaling to zero.

Therefore, Azure Container Apps Consumption is the recommended option for a small churn prediction service with intermittent traffic.

---

## 8. References

1. Azure Kubernetes Service Pricing:
https://azure.microsoft.com/en-us/pricing/details/kubernetes-service/

2. AKS Pricing Tiers:
https://learn.microsoft.com/en-us/azure/aks/free-standard-pricing-tiers

3. Azure Container Apps Pricing:
https://azure.microsoft.com/en-us/pricing/details/container-apps/

4. Azure Container Apps Billing:
https://learn.microsoft.com/en-us/azure/container-apps/billing

5. Azure Pricing Calculator:
https://azure.microsoft.com/en-us/pricing/calculator/

---

**Note:** Actual costs depend on the Azure region, selected resources, running hours, and workload consumption. A region-specific estimate should be calculated using the Azure Pricing Calculator.