import os, json;
number, rows = json.load(open('/input/'+ os.listdir('/input/')[0])).values();
rows = [row for row in rows if row>.1];
p= len(rows)>>2;

json.dump(dict(label='insufficient_data no_change spike_recovery step_stable sustained_rise'.split()[(sum(rows[p:][p:][:p])>1.15*sum(rows[p:][:p]))+(sum(rows[p:][p:][p:][:p])>1.15*sum(rows[p:][:p]))+(sum(rows[p:][p:][p:][:p])>1.15*sum(rows[p:][p:][:p]))+(p>7)], onset_time=(None, number[sum(row*p<1.2*sum(rows[p:][:p]) for row in rows)* len(number)// len(rows)-1])[(sum(rows[p:][p:][:p])>1.15*sum(rows[p:][:p]))+(sum(rows[p:][p:][p:][:p])>1.15*sum(rows[p:][:p]))+(sum(rows[p:][p:][p:][:p])>1.15*sum(rows[p:][p:][:p]))+(p>7)>1]), open('/output/'+ os.listdir('/input/')[0][:~1]+'out','w'))