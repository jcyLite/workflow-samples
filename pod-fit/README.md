# Same totals, different fit

Can a Pod requesting **600m CPU and 768Mi memory** fit on any one of three nodes? Run `python3 check.py` using the Python standard library.

| Remaining request budget | Node A | Node B | Node C | Fits |
| --- | --- | --- | --- | --- |
| Split | 800m / 256Mi | 400m / 1024Mi | 300m / 768Mi | None |
| Aligned | 800m / 1024Mi | 400m / 256Mi | 300m / 768Mi | A |

Both rows total 1500m CPU and 2048Mi memory. In the first row, A has enough CPU but too little memory. B and C have enough memory but too little CPU. The second fixture swaps the remaining memory budgets of A and B. The totals stay the same.

The inputs represent node allocatable capacity after subtracting existing requests. Live utilization and physical RAM are different measurements. This example models one ordinary container without overhead. A resource fit alone does not guarantee placement. Other constraints such as taints, affinity, volumes and per-node Pod counts still apply.

[Reference: Kubernetes resource management for Pods and containers](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/)

This AI-assisted exercise uses synthetic inputs. It makes no cluster calls or cost estimates.
