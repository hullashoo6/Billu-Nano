from get13 import *
with cf.ThreadPoolExecutor(2) as pool:
 jobs=[pool.submit(grab,k,fn) for k,fn in [('models/google/muril-base-cased',lambda x:x in ['pytorch_model.bin','config.json','special_tokens_map.json','vocab.txt','tokenizer_config.json']),('datasets/google/fleurs',lambda x:x=='parquet-data/hi_in/validation-00000-of-00001.parquet')]]
 for j in jobs:print(j.exception())
