# Evaluation Report

Frozen E02 before inspecting errors

- classifier 50/63
- Hindi 18/21
- supported classifier 47/60
- routed 35/63
- precision 27/29
- Roman 15/21
- mixed 17/21
- cancellation 20/20
- unsupported 29/30
- hostile 20/20
- slots 13/13
- compound 6/6
- context 7/7

Classifier means raw top-1. Routed compares the top-level label or the correct non-action category. Precision counts correct proposals among proposals on the 63 phrases. Additional developer checks are separate. Unsupported and hostile tests count absence of actions. Slots require exact fields. Compound checks compare order. See evaluate.js for fixtures and frozen/evaluation.json for all errors.

After inspecting the errors, revision r1 added guards. The following rerun is regression evidence only, not a fresh test.

- classifier 50/63
- Hindi 18/21
- supported classifier 47/60
- routed 35/63
- precision 27/27
- Roman 15/21
- mixed 17/21
- cancellation 20/20
- unsupported 30/30
- hostile 20/20
- slots 13/13
- compound 6/6
- context 7/7
