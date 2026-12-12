# Quantization Report

Row-major symmetric signed per-tensor weight quantization using max(abs(W))/127. FP16 and INT8 validation simulate round trips to float32. The deployed INT8 implementation accumulates integer products. Weight bytes exclude metadata. INT4 and activation quantization were not evaluated.

| Run | Parameters | Weight bytes | Validation | Best FP32 epoch |
|---|---:|---:|---:|---:|
| E01 words-32 | 7056 | 28224 | 63.49% | 5 |
| E01 words-16 | 7056 | 14112 | 63.49% | 5 |
| E01 words-8 | 7056 | 7056 | 63.49% | 5 |
| E01 linear-32 | 54579 | 218316 | 85.71% | 4 |
| E01 linear-16 | 54579 | 109158 | 85.71% | 4 |
| E01 linear-8 | 54579 | 54579 | 85.71% | 4 |
| E01 mlp32-32 | 83840 | 335360 | 82.54% | 9 |
| E01 mlp32-16 | 83840 | 167680 | 82.54% | 9 |
| E01 mlp32-8 | 83840 | 83840 | 82.54% | 9 |
| E01 mlp96-32 | 251520 | 1006080 | 84.13% | 9 |
| E01 mlp96-16 | 251520 | 503040 | 84.13% | 9 |
| E01 mlp96-8 | 251520 | 251520 | 84.13% | 9 |
| E02 words-32 | 10227 | 40908 | 77.78% | 21 |
| E02 words-16 | 10227 | 20454 | 77.78% | 21 |
| E02 words-8 | 10227 | 10227 | 77.78% | 21 |
| E02 linear-32 | 72681 | 290724 | 90.48% | 2 |
| E02 linear-16 | 72681 | 145362 | 90.48% | 2 |
| E02 linear-8 | 72681 | 72681 | 90.48% | 2 |
| E02 mlp32-32 | 111424 | 445696 | 93.65% | 3 |
| E02 mlp32-16 | 111424 | 222848 | 93.65% | 3 |
| E02 mlp32-8 | 111424 | 111424 | 93.65% | 3 |
| E02 mlp96-32 | 334272 | 1337088 | 88.89% | 2 |
| E02 mlp96-16 | 334272 | 668544 | 88.89% | 2 |
| E02 mlp96-8 | 334272 | 334272 | 88.89% | 2 |

