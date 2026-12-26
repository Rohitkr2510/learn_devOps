# Keeping tasks after restart simulation

Step through [the offline animation](../slides.html) with the arrow keys. Pause before the final frame and predict the outcome.

**Create** · `POST /tasks`

Submit a title and keep the returned task number.

**Restart** · `stop → start`

Process memory disappears when the worker exits.

**Read** · `GET /tasks`

Compare the exact row with the saved response.
