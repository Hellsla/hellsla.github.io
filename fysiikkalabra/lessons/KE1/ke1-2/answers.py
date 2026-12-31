"""Every numeric answer in exercises.json for ke1-2 (python -I answers.py). The export share is read from the chart
(figures.py vienti) and the total is the value in the task. Prints {id: number}."""
import json
a = {}
a["ke1-2-L2-04"] = 0.29 * 15.8        # basic chemicals 29 % of 15,8 bn euros = 4,582 -> 4,6
print(json.dumps(a))
