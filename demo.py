
import json
from raftlib import Cluster
c=Cluster(["n1","n2","n3"])
assert c.campaign("n1")
initial=c.set_value("n1","feature.flag","enabled")
c.partition([{"n1"},{"n2","n3"}])
minority=c.set_value("n1","unsafe","no")
assert c.campaign("n2")
majority=c.set_value("n2","config.version",2)
c.heal(); c.converge("n2",10)
membership=c.change_membership("n2",{"n1","n2","n3","n4"})
c.converge("n2",10)
print(json.dumps({
 "initial_write_committed":initial[1],
 "minority_write_committed":minority[1],
 "majority_write_committed":majority[1],
 "membership_change":membership,
 "final_voters":sorted(c.nodes["n2"].voters),
 "values":{n:nod.state_machine for n,nod in c.nodes.items()}
},indent=2))
