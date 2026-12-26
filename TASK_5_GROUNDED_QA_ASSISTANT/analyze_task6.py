from pathlib import Path
import pandas as pd
import numpy as np
from sklearn.metrics import cohen_kappa_score

DATA = Path("data")
r = pd.read_csv(DATA/"responses.csv")
h = pd.read_csv(DATA/"human_ratings.csv")
j = pd.read_csv(DATA/"judge_scores.csv")
c = pd.read_csv(DATA/"costs.csv")
hw = h.pivot(index="response_id", columns="rater", values="is_correct")
ha = h.groupby("response_id").agg(human_mean_score=("score_1_to_5","mean"),
    human_majority_correct=("is_correct",lambda x:int(x.sum()>=2))).reset_index()
d = r.merge(ha,on="response_id").merge(j,on="response_id")
d["judge_agrees_majority"] = d.is_correct == d.human_majority_correct
print("Judge/staff-majority agreement:", round(d.judge_agrees_majority.mean(),4))
print("All-correct baseline agreement:", round(d.human_majority_correct.mean(),4))
print("Fleiss kappa:", round((((np.square(np.column_stack([(hw==0).sum(axis=1),(hw==1).sum(axis=1)])).sum(axis=1)-3)/6).mean() -
    ((np.column_stack([(hw==0).sum(axis=1),(hw==1).sum(axis=1)]).sum(axis=0)/(len(hw)*3))**2).sum()) /
    (1-((np.column_stack([(hw==0).sum(axis=1),(hw==1).sum(axis=1)]).sum(axis=0)/(len(hw)*3))**2).sum()),3))
for s,g in d.groupby("system"):
    cost = float(c.set_index("system").loc[s,"inr_per_100_answers"])*400
    print(s, "accuracy",round(g.human_majority_correct.mean(),3),
          "mean seconds",round(g.seconds.mean(),3),
          "within 2s",round((g.seconds<=2).mean(),3),
          "monthly INR",round(cost))
