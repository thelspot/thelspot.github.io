function score(item) {
  const keys=['correctness','evidence','adherence','clarity'];
  if (!item.test_id || !item.model || typeof item.raw_response !== 'string' || !item.raw_response.trim())
    return {...item, valid:false, reason:'Missing required record values'};
  if (keys.some(k=>!Number.isInteger(item[k]) || item[k]<0 || item[k]>2))
    return {...item, valid:false, reason:'Scores must be integers from 0 to 2'};
  const total=keys.reduce((s,k)=>s+item[k],0);
  return {...item, valid:true, total, pass:item.correctness===2 && item.adherence===2 && total>=7};
}
module.exports=score;
