# Parallel and Distributed Computing – Lab Exam Report
----------------------------------------------------

**Name:** Ahmad Hassan Sameen 
**Roll no:** SP23-BAI-004  
**Course:** CSC334 - Parallel and Distributed Computing  
**Date:** 27/10/2025  

---

## TASK RESULTS SUMMARY

### Task 1 – Sequential Processing
Processed **94 images** in **0.41 seconds**

---

### Task 2 – Parallel Processing

| Workers | Time (s) | Speedup |
|----------|-----------|---------|
| 2 workers → | 0.226 s for 94 images | 1.22x |
| 4 workers → | 0.257 s for 94 images | 1.07x |
| 8 workers → | 0.248 s for 94 images | 1.11x |

---

### Task 3 – Simulated Distributed Processing (2 Nodes)

Sequential baseline: **0.450s**

| Node | Images | Time (s) |
|-------|---------|----------|
| Node 1 | 47 | 0.398 |
| Node 2 | 47 | 0.318 |

**Summary:**  
Total distributed time = 0.425 s  
Efficiency = **1.16x over sequential**

---

## COMPARISON TABLE

| Mode | Time (s) | Speedup |
|------|-----------|---------|
| Sequential | 0.45 | 1.00x |
| Parallel (best) | 0.23 | 1.22x |
| Distributed (2) | 0.43 | 1.16x |

---

## DISCUSSION

The sequential version processed all 94 images in **0.41 seconds**.  
When using parallel processing, the speedup was minimal because the dataset was relatively small and the image operations were light.  
The time spent creating and managing multiple processes outweighed the small benefit of parallel execution.

In the simulated distributed setup, two nodes shared the dataset evenly.  
Each node worked independently on its subset using separate processes.  
Although there was a slight improvement over sequential, the total gain was small due to the limited workload size.

---

## BEST CONFIGURATION

The **2-worker parallel configuration** achieved the best balance in this test, offering a small but measurable improvement.  
Increasing beyond that produced diminishing returns due to the limited dataset size.

---

## CONCLUSION

Parallel and distributed computing both help reduce computation time by exploiting concurrency across cores or nodes.  
However, the effectiveness depends heavily on workload size, CPU availability, and I/O bottlenecks.  
For this experiment, all code functioned correctly and produced consistent results across sequential, parallel, and distributed processes.
