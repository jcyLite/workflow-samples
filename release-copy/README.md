# Which changes should an older release see?

Run `python3 check.py` locally with Python 3. The script uses synthetic JSON data and never deploys anything.

1. Create a release whose one step says **check**, using package **1.4**.
2. Edit the draft in place to say **publish** and use package **1.5**. A shallow dictionary copy changes with it because the nested values are shared.
3. Compare two serialized release manifests. The first keeps the original step and package. The next uses the edits.
4. Change the tenant label from East to West. In this exercise that label is a runtime input, so both previews show West.

The example separates a selected set of saved fields from a value supplied at preview time. It does not model any provider's full variable resolution or an actual deployment. Made with Codex assistance.
