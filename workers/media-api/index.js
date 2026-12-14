const ALLOWED_ORIGIN = "https://amerhwitat.github.io";
const MODELS = {
  video: { endpoint: "minimax/h3-max/text-to-video", input: p => ({ prompt:p, prompt_expansion_mode:"balanced", duration:5, resolution:"768P", enable_safety_checker:true, aspect_ratio:"16:9" }) },
  audio: { endpoint: "fal-ai/minimax/speech-2.8-hd", input: p => ({ prompt:p, language_boost:"auto", output_format:"url" }) }
};
function json(data,status=200,origin=ALLOWED_ORIGIN){return new Response(JSON.stringify(data),{status,headers:{"Content-Type":"application/json; charset=utf-8","Access-Control-Allow-Origin":origin,"Access-Control-Allow-Methods":"GET, POST, OPTIONS","Access-Control-Allow-Headers":"Content-Type","Cache-Control":"no-store","Vary":"Origin"}})}
function validQueueUrl(value,endpoint,suffix){try{const u=new URL(value);return u.protocol==="https:"&&u.hostname==="queue.fal.run"&&u.pathname.startsWith("/"+endpoint+"/requests/")&&u.pathname.endsWith(suffix)}catch(_){return false}}
export default {
 async fetch(request,env){
  const origin=request.headers.get("Origin")||"";
  if(origin!==ALLOWED_ORIGIN)return json({error:"Origin not allowed"},403,ALLOWED_ORIGIN);
  if(request.method==="OPTIONS")return new Response(null,{status:204,headers:{"Access-Control-Allow-Origin":ALLOWED_ORIGIN,"Access-Control-Allow-Methods":"GET, POST, OPTIONS","Access-Control-Allow-Headers":"Content-Type","Access-Control-Max-Age":"86400","Vary":"Origin"}});
  const url=new URL(request.url);
  if(!env.FAL_KEY)return json({error:"Media provider is not configured on the server"},503);
  if(url.pathname==="/api/generate"&&request.method==="POST"){
   let body;try{body=await request.json()}catch(_){return json({error:"Expected JSON request body"},400)}
   const kind=body.kind,prompt=typeof body.prompt==="string"?body.prompt.trim():"",model=MODELS[kind];
   if(!model)return json({error:"kind must be audio or video"},400);
   if(prompt.length<2||prompt.length>(kind==="video"?4000:9000))return json({error:"Prompt length is invalid"},400);
   try{
    const upstream=await fetch("https://queue.fal.run/"+model.endpoint,{method:"POST",headers:{"Authorization":"Key "+env.FAL_KEY,"Content-Type":"application/json"},body:JSON.stringify(model.input(prompt))});
    const data=await upstream.json();
    if(!upstream.ok)return json({error:data.detail||data.error||"Provider submission failed"},502);
    if(!data.request_id||!data.status_url||!data.response_url)return json({error:"Provider did not return queue handles"},502);
    return json({status:"SUBMITTED",kind,request_id:data.request_id,status_url:data.status_url,response_url:data.response_url,endpoint:model.endpoint});
   }catch(e){return json({error:"Provider request failed: "+e.message},502)}
  }
  if(url.pathname==="/api/status"&&request.method==="GET"){
   const kind=url.searchParams.get("kind"),model=MODELS[kind],statusUrl=url.searchParams.get("status_url"),responseUrl=url.searchParams.get("response_url");
   if(!model||!validQueueUrl(statusUrl,model.endpoint,"/status")||!validQueueUrl(responseUrl,model.endpoint,""))return json({error:"Invalid provider job handles"},400);
   try{
    const sr=await fetch(statusUrl,{headers:{"Authorization":"Key "+env.FAL_KEY}}),status=await sr.json();
    if(!sr.ok)return json({error:status.detail||"Could not read job status"},502);
    if(status.status!=="COMPLETED")return json({status:status.status||"IN_PROGRESS",queue_position:status.queue_position??null});
    if(status.error)return json({status:"FAILED",error:status.error},502);
    const rr=await fetch(responseUrl,{headers:{"Authorization":"Key "+env.FAL_KEY}}),result=await rr.json();
    if(!rr.ok)return json({error:result.detail||"Could not retrieve generated media"},502);
    const media=kind==="video"?(result.video?.url||result.output?.video?.url):(result.audio?.url||result.audio_url||result.output?.audio?.url);
    if(!media)return json({error:"Provider completed but no recognized media URL was returned",result_fields:Object.keys(result)},502);
    return json({status:"COMPLETED",kind,url:media,model:model.endpoint});
   }catch(e){return json({error:"Could not retrieve media status: "+e.message},502)}
  }
  return json({error:"Not found"},404);
 }
};
