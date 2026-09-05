# Performance strategies

Use these strategies to form hypotheses about a measured performance cost. Attempt a strategy only when the trace shows its signal. Focus on the dominant cost rather than applying every strategy.

## Elimination

Before optimizing work, establish whether it needs to exist. Examples include an unused computation, a feature gate always off for this user, redundant synchronization, or a legacy path with no remaining purpose. The trace identifies cost, but does not establish that the work is safe to delete. Run [How](../../how/SKILL.md) to establish its purpose and dependencies. When the work is unnecessary, prefer removing it to optimizing it.

## Divide and conquer

The dominant cost scales with input size. Split the work so each part touches less data, or run independent parts in parallel. Consider chunks, shards, or a smaller search space.

## Caching

The same computation or fetch repeats on identical inputs. Store and reuse the result. Define what invalidates the cache before claiming an improvement.

## Indirection

An intermediate structure can reduce expensive work on the hot path. Examples include an index instead of a scan, a queue that moves work off the interactive thread, or a handle that allows a cheaper implementation. Add the intermediate step only when it removes more cost from the critical path than it adds.

## Batching

Many small operations each pay a fixed overhead, such as an RPC, query, system call, or draw call. Combine operations to pay that overhead once per batch.

## Redundancy

One slow instance or attempt dominates the wait. Replicas, hedged requests, or speculative execution can duplicate the work and use the fastest result. This trades extra load for lower tail latency. Attempt it only when the trace shows that the wait dominates and the system has capacity for the extra work.

## Lazy evaluation

Work produces results that are unused or not needed yet, such as eager initialization during startup or offscreen rendering. Defer that work until first use.

## Scheduling

Required work delays an interaction. Move it to an idle callback, a background warmup, a precomputation before the user arrives, or cleanup after a frame commits. Unlike lazy evaluation, scheduling can move work earlier than the interaction. Measure latency on the interactive path, since total work may remain unchanged.
