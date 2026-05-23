---
title: "Drift-aware Neural Hawkes Process for Time-to-Event Modelling"
date: 2024-12-01
authors:
  - Vaibhav Shah
  - Manisha Dubey
  - Vishnuprasadh Kumaravelu
  - Srijith P. K.
paper_url: https://dl.acm.org/doi/10.1145/3703323.3703753
---

# Drift-aware Neural Hawkes Process for Time-to-Event Modelling

## Introduction

Predicting when the next event will occur— a hospital visit, a tweet, a restaurant check-in— means modelling **temporal point processes (TPPs)**: discrete events in continuous time. Neural Hawkes processes have made these models far more expressive, yet most assume the event distribution is fixed between training and testing. Real streams violate that assumption constantly. **DriftHawkes**, by Vaibhav Shah, Manisha Dubey, Vishnuprasadh Kumaravelu, and Srijith P. K. (CODS-COMAD 2024), addresses **evolving domain generalization** for time-to-event modelling: learning from a sequence of shifting domains to forecast events in a future, unseen one. Kumaravelu's co-authorship reflects ongoing work on adaptive sequential models that bridge deep learning and stochastic processes.

## Problem

Neural TPPs learn an intensity function—how likely an event is at each moment given history. They capture self-excitation and rich metadata well, but struggle when the underlying distribution **drifts** across time.

Take Yelp business check-ins from 2010 to 2021. Seasonality, demographic change, and pandemic-era behaviour alter check-in rhythms year by year. Common fixes each fall short: pooling all years blurs distinct regimes; training only on the latest year discards long-term evolution; continual fine-tuning adapts locally without modelling how Hawkes parameters themselves evolve.

The authors formalize data as sequential periods \(D_1, \ldots, D_N\), each holding many timestamped sequences with metadata descriptors. Distributions shift between periods. The task is to predict event times in \(D_{N+1}\) by learning how the generative process changes—not merely memorizing past events.

## Method

DriftHawkes combines two components.

**DriftRepresenter.** An LSTM reads past periods and outputs a drift embedding \(e_s\) per domain. If Neural Hawkes weights \(W_s\) evolve systematically, the LSTM can track that trajectory and extrapolate toward \(W_{N+1}\).

**Drift-conditioned hypernetwork Neural Hawkes Process.** Hypernetworks generate period-specific Hawkes weights from \(e_s\): one network produces RNN parameters \(W_s^r\) for history-dependent hidden states; another produces FNN parameters \(W_s^t\) for the cumulative hazard function, with positivity constraints enforced. At inference, the LSTM predicts \(e_{N+1}\), hypernetworks materialize \(W_{N+1}\), and the Hawkes model forecasts next-event times via median survival prediction.

The framework trains end-to-end by maximizing survival log-likelihood across periods. It is modular—the hypernetwork can wrap other Neural Hawkes variants beyond the RNN–FNN parameterization used in the paper.

## Key findings

Results hold on both synthetic and real data.

On a **synthetic Hawkes benchmark** with drifting excitation and decay parameters, DriftHawkes achieves the best MNLL and MAE. The gap over an all-periods baseline is dramatic (MNLL roughly \(-1.17\) vs. \(7.26\)), confirming that a single static model cannot reconcile multiple regimes.

On **Yelp check-ins** from four U.S. cities with yearly periods and business metadata, DriftHawkes leads on both metrics in nearly every city. In Tampa, naive continual fine-tuning collapses (MNLL \(3.63\)) while DriftHawkes remains stable (\(-2.62\)). In Saint Louis, it beats last-period and fine-tuned baselines on MNLL and MAE alike.

Three takeaways emerge. **Pooling history is insufficient** when check-in patterns differ by era. **Recency alone misses** longer evolutionary structure. **Naive continual learning can hurt** without an explicit drift model. LSTM depth sensitivity peaks around eight layers—expressive enough to capture drift without washing out sequential signal.

## Research angles

**EDG beyond classification.** Evolving domain generalization has focused on labels; DriftHawkes transfers the idea to generative event forecasting via conditional intensities—a template for demand forecasting, failure prediction, and epidemic modelling.

**Hypernetworks for non-stationary processes.** Separating *what changed* (LSTM drift state) from *how events fire* (Hawkes dynamics) is architecturally clean. Meta-learning or pretraining on many drifting streams could warm-start the hypernetwork.

**Benchmark gap.** The drift-aware Yelp subset exists because public TPP datasets rarely annotate temporal domains. Controlled drift benchmarks would accelerate follow-up.

**Uncertainty and interpretability.** DriftHawkes outputs median point predictions; calibrated intervals and drift embeddings tied to exogenous shocks (policy, seasonality) would strengthen deployment.

**Versus dynamic Hawkes models.** Prior work models community-level state evolution; DriftHawkes predicts **model parameters** for the next domain—a more portable abstraction across applications.

## Further reading

- [Paper (ACM)](https://dl.acm.org/doi/10.1145/3703323.3703753) — full methodology, Algorithm 1, and result tables.
- [Code: DriftHawkes](https://github.com/vaibhavfshah/DriftHawkes) — implementation and experiments.
- Mei & Eisner, *The Neural Hawkes Process* — the RNN–FNN intensity parameterization DriftHawkes extends.
- Evolving domain generalization literature (Liu et al. and related EDG work cited in the paper) for classification-side foundations extended here to event streams.

For non-stationary event streams, DriftHawkes offers a concrete recipe: model drift explicitly, generate Hawkes parameters on demand, and evaluate on domains you have never seen.
