const assert=require('node:assert/strict'),score=require('./validation');
const fixture={test_id:'B01',model:'synthetic',raw_response:'42',correctness:2,evidence:2,adherence:2,clarity:2};
assert.equal(score(fixture).total,8);assert.equal(score(fixture).pass,true);
assert.equal(score({...fixture,correctness:1}).pass,false);
assert.equal(score({...fixture,adherence:0}).pass,false);
assert.equal(score({...fixture,evidence:3}).valid,false);
assert.equal(score({...fixture,raw_response:''}).valid,false);
console.log('5 assertions passed using synthetic fixtures');
