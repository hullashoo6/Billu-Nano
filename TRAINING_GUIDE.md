# Training Guide

On Windows run the following from the release root in PowerShell. Reproduce in a separate copy to preserve checkpoints. Python 3.15.1 and NumPy 2.5.5 were used with Node 24.14.0.
    
    python -m venv .venv
    .venv\Scripts\python -m pip install numpy==2.5.5
    Push-Location E02
    ..\.venv\Scripts\python train.py
    Pop-Location
    python export.py
    python pack.py
    node evaluate.js
    node test.js

Run E01 the same way to recover earlier results. Training uses seeded minibatches, dropout on features, Adam-style updates with linear decay and early stopping. NPZ files are best weights per run. Restart individual short fits from seed, optimizer state is not persisted. Numerical libraries may vary. Export explicitly selects E02 mlp32. Review choice.json before exporting any new run. Do not reuse the frozen set as fresh evidence.
