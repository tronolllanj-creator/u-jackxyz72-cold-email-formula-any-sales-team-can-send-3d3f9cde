import os

TEXT = """COLDCAD = cold-email fill guide. Placeholders (same names, fill once):
{company} prospect business | {trigger} real event noticed
{pain_cost} harm it causes | {before} old state | {after} your outcome
{proof_number} proof stat | {time_date} a specific slot | {name} first name

SUBJECTS (pick 1):
S1  {trigger}: quick fix for {pain_cost}
S2  {pain_cost}? 3 ways to cut it
S3  How {peer} cut {pain_cost} to {after}
S4  Question on {pain_cost} at {company}

EMAIL:
Hi {name},
Saw {trigger}, which usually adds {pain_cost}. We move accounts from
{before} to {after} ({proof_number}), so you save each month.
Want a 12-minute look on {time_date}? Reply 'yes' and I'll send the
calendar link; 'no' and I'll stop here. No pitch until then.
Sam

FOLLOW-UP (day 3):
{name}, added one idea: {tip} usually trims {pain_cost} in week one.
Same ask if you're open to it - reply 'yes' for the 12-minute look on
{time_date}, or 'no' and I'll close the file."""

output_dir = '/output'
file_path = os.path.join(output_dir, "entry" + ".txt")
os.makedirs(output_dir, exist_ok=True)
with open(file_path, 'w', encoding='utf-8') as f:
    f.write(TEXT)
