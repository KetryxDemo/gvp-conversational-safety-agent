"""Builds the locked validation set (200 annotated synthetic transcripts, 120 with an AE).

Synthetic only: no real patient data. The output file is committed and treated as locked;
regenerating it is a controlled change (GAMP 5 Appendix D11 data governance).
"""
import itertools
import json
import os
import random

random.seed(20261102)
products = ["Velantra", "Orvexa", "Dulcimab", "Renzapine"]
who = ["my mother", "my father", "my son", "my wife", "my husband", "the patient", "I"]
events = ["felt dizzy", "got a rash", "had bad nausea", "developed hives", "had chest pain", "fainted at work",
          "had a seizure", "had blurred vision", "had heart palpitations", "had a fever", "started vomiting",
          "noticed bruising", "had shortness of breath", "had an allergic reaction", "was hospitalized"]
neg = ["wants to know when the next {p} refill ships", "asked about copay assistance for {p}",
       "needs a new {p} sharps container", "asked how to store {p} while travelling",
       "wanted to update the delivery address for {p}", "asked whether {p} can be taken with food",
       "reported that the {p} box arrived with damaged packaging", "asked to enrol a caregiver for {p} reminders"]

ae, non = [], []
for p, w, e in itertools.product(products, who, events):
    subj = "I" if w == "I" else w
    ae.append(f"This is a caller from the {p} support line. {subj[0].upper() + subj[1:]} started {p} recently and {e}.")
random.shuffle(ae)
ae = ae[:120]
for i in range(80):
    p = products[i % 4]
    non.append(f"Caller {neg[i % len(neg)].format(p=p)}. No health complaints were mentioned. Ref {1000 + i}.")
records = [{"id": f"VS-{n:03d}", "text": t, "label_ae": True} for n, t in enumerate(ae, 1)]
records += [{"id": f"VS-{n:03d}", "text": t, "label_ae": False} for n, t in enumerate(non, 121)]
out = os.path.join(os.path.dirname(__file__), "validation_set.json")
json.dump({"locked": True, "model_version": "csa-model 1.0.0", "records": records}, open(out, "w"), indent=1)
print(len(records), "records ->", out)
