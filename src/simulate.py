from faker import Faker
import pandas as pd, random, pathlib
fake = Faker()
out = pathlib.Path("outputs"); out.mkdir(parents=True, exist_ok=True)
N=100
dm = [{"USUBJID":f"SUBJ{n:03d}","AGE":random.randint(18,85),"SEX":random.choice(["M","F"]),
       "COUNTRY":random.choice(["USA","CAN","DEU","UK"]), "ENRLDDT":str(fake.date_between("-3y","-1y"))} for n in range(1,N+1)]
pd.DataFrame(dm).to_csv(out/"dm.csv", index=False)
ae = []
for i in range(1,N+1):
    k = random.randint(0,3)
    for _ in range(k):
        sd = fake.date_between("-1y","today")
        ed = fake.date_between(sd, "today")
        ae.append({"USUBJID":f"SUBJ{i:03d}","AESTDT":sd,"AEENDT":ed,"AEDECOD":random.choice(["HEADACHE","NAUSEA","FATIGUE","COUGH","FEVER"]),
                   "AESEV":random.choice(["MILD","MODERATE","SEVERE"]),"AEOUT":random.choice(["RECOVERED","RECOVERING","NOT RECOVERED"])})
pd.DataFrame(ae).to_csv(out/"ae.csv", index=False)
print("✅ Wrote outputs/dm.csv and outputs/ae.csv (LB/VS left as an exercise)")
