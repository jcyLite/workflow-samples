# The link works. Where did the permit page go?

On a fictional town website, a visitor switches language while reading about permits. A link to the French home page loads successfully but drops the task. A second broken example lands on waste collection.

Run `python3 check.py` offline. Each generated page has a language, a shared service identifier and one switch link. The test injects four faults one at a time and checks the exact finding. The corrected set has three services in two languages.

The exercise uses six synthetic HTML snippets and no network requests. It checks destination identity and language metadata. It cannot judge translation quality or JavaScript navigation. AI assisted with code and documentation.
