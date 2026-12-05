#!/usr/bin/env python3
"""A Poem for the Last Message You Never Sent.

Prints one original poem about the message that stayed in drafts,
and writes it to /output/entry.txt as the competition requires.
"""
import os

POEM = """Drafts (1)

At 2 a.m. I typed it out in full —
I miss you, and the winter, and the way
the kettle used to whistle us awake —
then watched the cursor blink, and let it go.

It lives there still, unsent, a small lit room
I visit when the house is dark and cold:
the words I almost gave you, folded neat,
the apology I practised and never told.

Some nights I open it to change one line,
as if the right arrangement might undo
the silence — as if a sentence, sent too late,
could still arrive before we both moved on.

But morning comes, and I press delete
on nothing. The draft stays. The draft remains.
What I could not say keeps saying it for me:
I loved you once. I never said it. That is all.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(POEM)
print(POEM, end="")
