import java.util.*;
/** No execution API. The host supplies verified session facts, never a predicted confirmation. */
final class Session {
 private String target="", pending="",question="",player="",audio="";
 private long stamp=-1;
 private void reset(){target=pending=question=player=audio="";stamp=-1;}
 void verified(String key,long now){
  reset();stamp=now;
  switch(key){
   case "volume":case "brightness":target=key;break;
   case "paused":case "idle":player=key;break;
   case "alarm_time":question=key;break;
   case "SET_ALARM":pending=key;break;
   case "muted":audio=key;break;
   default:reset();throw new IllegalArgumentException();
  }
 }
 Map<String,String> get(long now){
  Map<String,String> ctx=new TreeMap<>();
  if(stamp<0||now<stamp||now-stamp>30000){reset();return ctx;}
  if(!target.isEmpty())ctx.put("last_target",target);
  if(!question.isEmpty())ctx.put("question",question);
  if(!pending.isEmpty())ctx.put("pending",pending);
  if(!audio.isEmpty())ctx.put("audio",audio);
  if(!player.isEmpty())ctx.put("player",player);
  if(audio.isEmpty()&&player.isEmpty())ctx.put("age","fresh");
  return ctx;
 }
 String check(String input,String output,long now){
  Map<String,String> ctx=get(now);
  String label=output.split("/")[0];
  if(input.contains("[unk]")||input.trim().length()<3||input.trim().split("\\s+").length<2)return "ASK_REPEAT";
  if(label.equals("STOP_CANCEL")||output.endsWith("/cancel_pending")){reset();return "STOP";}
  if(label.equals("UNKNOWN")||output.endsWith("/refuse"))return "REFUSE";
  if(label.equals("NO_ACTION"))return "IGNORE";
  if(label.equals("FOLLOW_UP")&&target.isEmpty()||label.equals("CORRECT_TIME")&&pending.isEmpty()||label.equals("AFFIRM"))return "ASK_DETAIL";
  if(label.equals("CALL_CONTACT")||label.startsWith("SEND_"))return "REQUIRE_VERIFIED_RECIPIENT_AND_CONFIRMATION";
  if(label.equals("SET_ALARM"))return "VERIFY_TIME";
  return "REVIEW_ONLY";
 }
}
