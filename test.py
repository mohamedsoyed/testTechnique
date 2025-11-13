def est_safe(report):
    diffs=[ (report[i+1]-report[i]) for i in range(len(report)-1)]
    incresing=True
    Decreasing=True
    for d in diffs:
        if d<0:
            incresing=False
    for d in diffs:
        if d>0:
            Decreasing=False
            
    if any(d==0 for d in diffs):
        return False
    
    if not (incresing or Decreasing):
         return False 
    
    if any(abs(d)<1 or abs(d)>3 for d in diffs):
        return False
    
    return True               

with open("input.txt") as inputs:
    reports=[list(map(int,line.split()))   for line in inputs]
    
safe_counts=sum(est_safe(report) for report in reports)      

print("le nombre des rapports safe est",safe_counts)