# Results

Baselines from [notebooks/02_baselines.ipynb](notebooks/02_baselines.ipynb).
All numbers are on the validation set (776 messages: 678 ham, 98 spam).

## Day 2: Baselines

| Model | Accuracy | Spam precision | Spam recall | Spam F1 | Macro F1 |
|---|---|---|---|---|---|
| Dummy (most frequent) | 0.87 | 0.00 | 0.00 | 0.00 | 0.47 |
| TF-IDF + LogReg | 0.96 | 0.97 | 0.70 | 0.82 | 0.90 |
| TF-IDF + LogReg (`class_weight="balanced"`) | **0.98** | 0.88 | **0.94** | **0.91** | **0.95** |

### Notes

- **Accuracy can mislead here.** Always predicting "ham" already gets 87% accuracy and catches no spam at all. Spam recall and F1 are the numbers to watch.
- **Plain TF-IDF + LogReg** almost never flags ham by mistake (spam precision 0.97), but it misses about 30% of spam (roughly 29 of 98).
- **Class balancing** raises spam recall from 0.70 to 0.94 (about 6 missed instead of 29). The cost is a few more false alarms: spam precision drops from 0.97 to 0.88 (about 12 ham messages flagged).
- **Words the model leans on most:**
  - Spam: `call`, `txt`, `free`, `text`, `stop`, `reply`, `mobile`, `www`, `claim`, `to`, `uk`, `prize`, `your`, `com`, `150p`
  - Ham: `me`, `my`, `that`, `gt`, `lt`, `can`, `ok`, `am`, `it`, `so`, `but`, `how`, `da`, `at`, `come`
  - `gt` / `lt` come from HTML-escaped `&gt;` / `&lt;` in the raw text.

**Current best:** TF-IDF + LogReg with `class_weight="balanced"` (spam F1 0.91).

### Observations (Day 2)

**1. Why does "always ham" have high accuracy but 0 recall?**
About 87% of the validation messages are ham (678 of 776). A model that always says "ham" is right on all of those, so it gets 0.87 accuracy. It never says "spam", so it catches none of the 98 spam messages, and spam recall is 0. When one class is rare, accuracy hides that.

**2. TF-IDF + LogReg: is spam precision or spam recall higher? What does that mean?**
Precision is much higher (0.97) than recall (0.70). When the model says "spam" it is almost always right, but it is too careful: it lets about 3 in 10 spam messages through as ham.

**3. What changed with `class_weight="balanced"`?**
Mistakes on spam now cost the model more, so it flags spam more readily. Spam recall rose from 0.70 to 0.94 and spam F1 from 0.82 to 0.91. The cost was a drop in spam precision, from 0.97 to 0.88, so a few more ham messages are wrongly marked as spam. Accuracy still went up, from 0.96 to 0.98.

**4. For a real phone spam filter, which mistake is worse?**
Hiding a friend's message (a false positive) is worse. A missed spam is a small annoyance: you see it and delete it. A hidden real message can mean missing something important, such as a family emergency, a bank code or a meeting change, and you may never know it happened. So for a real filter I would push precision up, even if a bit more spam gets through. The balanced model catches more spam, but it hides more real messages too. Before using it for real I would tune the decision threshold for high precision.

**5. Did the top spam words match what I saw on Day 1?**
Yes. The Day 1 spam samples were full of `call`, `txt`/`text`, `free`, `reply`, `stop`, `claim`, `prize`, `mobile`, `150p`, plus calls to action and prices. These are exactly the top spam words the model learned. The ham words (`me`, `my`, `ok`, `come`, `da`) match the short, casual chat style of the ham samples. One surprise was `gt`/`lt` on the ham side. They come from the HTML codes `&gt;`/`&lt;` in the raw text, so they are an artifact of the data, not real words.
