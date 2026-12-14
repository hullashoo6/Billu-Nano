from evidence import *
def run(goal,level,**kw):
 states=['before,torch=false,ringer=2,levels=3,1,2,1,1','after,torch=true,ringer=2,levels='+str(level)+',1,2,1,1']
 e=[(0,'start','mic'),(1,'state',states[0]),(2,'model','OPEN_APP,candidate'),(3,'dispatch',goal),(4,'state',states[1]),(5,'outcome','COMPLETED_AND_VERIFIED')]
 return analyse(e,dict(expected=goal,**kw))
assert run('VOLUME_UP',4)['state']=='unverified'
assert run('VOLUME_UP',2,stream='media')['result']=='END_STATE_MISMATCH'
assert run('VOLUME_UP',2,stream='media',verified=True)['result']=='REVIEW_CONFLICT'
assert run('VOLUME_DOWN',2,stream='media')['state']=='consistent'
assert run('VOLUME_DOWN',2,stream='ring')['state']=='unchanged_check_limits'
assert run('FLASHLIGHT_OFF',1)['state']=='mismatch'
assert run('FLASHLIGHT_ON',1,heard_correct=True)['signals']==['model_differs']
assert run('FLASHLIGHT_ON',1,heard_correct=False)['signals']==['speech_meaning_loss']
assert analyse([],{})['result']=='NO_EVIDENCE'
print('9 checks passed')
