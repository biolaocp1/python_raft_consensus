# Python Raft Consensus Library

Deterministic Raft-style consensus core for leader election, replicated distributed configuration, network partitions, node crashes/restarts, and joint-consensus membership changes.

Modeled safety rules:
- one vote per node per term
- candidates must have an up-to-date log
- append consistency uses previous log index/term
- minority partitions cannot commit
- leaders count only current-term entries when advancing commit
- committed entries survive leader replacement
- CONFIG_JOINT requires majority(old) AND majority(new)
- CONFIG_FINAL installs the new voter set without downtime

This is a protocol model/library, not yet a production consensus daemon. Production use still requires crash-consistent durable term/vote/log persistence, WAL/fsync ordering, snapshot/install-snapshot, authenticated RPC, linearizable read handling, slow-follower backpressure, disk-failure handling, and external Jepsen-style verification.
