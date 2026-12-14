"""Create a private offline trial worksheet from the redacted field reference. Raw speech never enters reports."""
import csv,sys
from pathlib import Path
source=Path(__file__).parent
with open(source/'reference.csv',encoding='utf-8-sig') as f,open(sys.argv[1],'x',encoding='utf-8-sig',newline='') as out:
 r=csv.DictReader(f)
 w=csv.writer(out);w.writerow(['case','capability','goal','required_end_state','entry','wake_observed','attempt','heard_correct','slots_correct','verified','outcome','failure_stage','retest'])
 for row in r:w.writerow([row['case'],row['capability'],row['goal'],row['pass_condition']]+['']*9)
