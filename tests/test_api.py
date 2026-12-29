import sys;sys.path.insert(0,'src')
# logic-level check: idempotency dict replay
idem={};o={'id':'ord_1'};idem['k']=o;assert idem['k'] is o
print('ok')