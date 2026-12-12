# Architecture

NFKC lowercase tokens plus within-word boundary-marked character 2–4 grams. Deduplicate features and L2-normalize the binary bag. Accumulate sparse rows, apply ReLU, then a 21-logit linear layer. Inference multiplies the two scales after the dot products. Sort logits and use the top-two gap. A gap below 3 or coverage under 0.30 usually causes abstention. Narrow torch phrases have a margin exception. Scores are not probabilities. On validation the margin and coverage gate retained 47 correct and zero wrong raw predictions before exceptions and routing.

Considered fastText-style pooling, IndicBERT, LiteRT, ONNX Runtime and ExecuTorch. The small sparse network can run directly on CPU with integer accumulation. The prototype uses system WebView to share a tested policy implementation. It incurs browser memory overhead. No runtime head-to-head or pretrained encoder benchmark was run.

Research links
- https://arxiv.org/abs/1607.01759
- https://huggingface.co/ai4bharat/indic-bert
- https://huggingface.co/datasets/AmazonScience/massive
- https://ai.google.dev/edge/litert
- https://onnxruntime.ai/docs/tutorials/mobile/deploy-android.html
- https://docs.pytorch.org/executorch/stable/android-xnnpack.html
