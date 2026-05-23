---
title: "UnCLe: Unlearning in Continual Learning"
date: 2025-09-01
authors:
  - Vishnuprasadh Kumaravelu
  - Sayanta Adhikari
  - Srijith P. K.
paper_url: https://arxiv.org/abs/2509.17530
---

# UnCLe: When Machine Unlearning Meets Continual Learning

Machine unlearning lets model owners remove specific data or capabilities without retraining from scratch — increasingly important under privacy regulation and AI safety requirements. Continual learning (CL) offers a complementary idea: update models incrementally as new tasks arrive, without catastrophic forgetting. What happens when a model must unlearn a task it learned weeks ago, in a setting where the original training data is already gone?

**UnCLe** (An Unlearning Framework for Continual Learning), by Kumaravelu, Adhikari, and Srijith, tackles this intersection directly. The paper shows that conventional unlearning methods break down in sequential CL environments and proposes a data-free alternative built on hypernetworks.

## The Problem: Unlearning Meets Continual Learning

Continual learning assumes a stream of requests: learn task *t* from dataset *D<sub>t</sub>*, then later unlearn task *t* with no data available. CL systems deliberately discard past task data to save memory; replay buffers help with forgetting but still conflict with privacy-motivated unlearning.

The authors adapt several state-of-the-art unlearning methods — BadTeacher, SCRUB, SalUn, SSD, GKT, JiT — to a continual setting using DER++ replay. Even with this generous setup, two failure modes appear across Permuted-MNIST, CIFAR-100, TinyImageNet, and a composite 5-Tasks benchmark:

1. **Spillover.** Unlearning one task degrades accuracy on unrelated retained tasks.
2. **Relapse.** After a task is unlearned, subsequent learning partially restores its performance via backward knowledge transfer.

These stem from a fundamental mismatch: offline unlearning optimizes for a single removal on a fixed model, while continual learning keeps changing the model afterward.

## The Method: Hypernetworks and Noise Alignment

UnCLe sidesteps the data requirement by restructuring how task knowledge is stored. A **hypernetwork** *H* generates task-specific main-network parameters *θ<sub>t</sub>* conditioned on a learnable task embedding *e<sub>t</sub>*. Only the hypernetwork weights *φ* and small embeddings need to be retained.

**Learning** minimizes task loss while regularizing the hypernetwork so it still generates similar parameters for previous task embeddings — standard CL-style distillation applied to the generator.

**Unlearning** pushes *H(e<sub>f</sub>; φ)* toward random Gaussian noise rather than meaningful classifier weights. A network whose parameters match a fresh random initialization should behave as if it never learned the task. The objective averages MSE over multiple noise samples to prevent memorizing any single draw, with the same retention regularizer protecting other tasks. No forget-set, no retain-set, no replay of the removed task.

## Key Findings

- **Conventional unlearning fails in CL.** Adapted baselines show large spill and relapse across long random learn/unlearn sequences; end-of-sequence accuracies alone mask this instability.
- **UnCLe stays stable through the sequence.** Task accuracies spike at learning events, drop to chance (~10% for 10-way tasks) at unlearning, and remain flat through unrelated future operations.
- **Near-random forget accuracy with strong retain performance.** On Permuted-MNIST: 96.87% retain / 10.00% forget accuracy, versus SalUn's 92.39% / 59.24% — nearly 60% retained on supposedly forgotten tasks.
- **Lowest spill by a wide margin.** UnCLe's spill on Permuted-MNIST is 0.044 versus 33.05 for BadTeacher and 51.86 for GKT.
- **Membership inference resistance.** MIA scores of ~50% indicate attackers cannot distinguish members of forgotten data from non-members.
- **Unlearning restores plasticity.** On TinyImageNet, periodically unlearning obsolete tasks yields 55.24% average retain accuracy versus 50.47% for learn-only models — forgetting as capacity management, not just privacy.

## Research Angles

**Metrics for sequential unlearning.** The authors introduce **Spill** (collateral damage to non-target tasks) and **Relapse** (accuracy recovery after unlearning). End-point retain/forget accuracy is insufficient; trajectory-level evaluation should become standard.

**Data-free unlearning as a design constraint.** As CL systems scale, the inability to store past data may make data-free removal non-negotiable for regulatory compliance.

**Hypernetworks as editable memory.** Treating task knowledge as a mapping from embedding to weights makes "delete" a geometric operation — push an embedding's output toward noise.

**Unlearning as maintenance.** Removing obsolete tasks may extend model lifespan in long deployments, not only address privacy.

**Open limitations.** UnCLe operates at task granularity, not class-incremental unlearning within a task.

## Further Reading

- **Nguyen et al. (2022)** — survey of machine unlearning definitions and evaluation.
- **Buzzega et al. (2020), DER++** — replay-based CL baseline used to adapt offline unlearners.
- **von Oswald et al. (2020)** — hypernetworks for continual learning, the architectural lineage UnCLe extends.
- **Chatterjee et al. (2024), UniCLUN** — prior unified CL+unlearning attempt via replay and distillation.
- **Chundawat et al. (2023), BadTeacher** — representative offline unlearner that does not transfer cleanly to CL.

The full paper is at [arXiv:2509.17530](https://arxiv.org/abs/2509.17530).
