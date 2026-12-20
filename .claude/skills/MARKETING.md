# Marketing skills for the studio

Use the [IG coordinator](ig-agents/SKILL.md#specialist-handoffs) for the two pages.
Use [SEO audit](seo-audit/SKILL.md) separately for website search.

These five guides, supporting references and evaluation examples are local adaptations of
[Corey Haines' marketing skills](https://github.com/coreyhaines31/marketingskills/tree/90606af73c0848bc7d86e011a2e305c83961e0b3/skills).
The upstream versions were social 2.7.1, content-strategy 2.1.9, competitor-profiling 2.1.9,
customer-research 2.0.9 and seo-audit 2.3.1. The studio's approval, privacy, evidence and host
rules take priority. No external account integration or background job is included.

Keep the files in `.claude/skills/` and the project links in `.agents/skills/`.
For updates, compare the pinned source to a new release in a temporary directory.
Reconcile the changes locally so an upstream install cannot erase the studio rules.
Run `python3 -m unittest discover -s tools/ig` and check the Armenian prompts in each
`evals/evals.json` against its assertions. The unit tests validate the files and routing.
Prompt quality requires a separate review.

```text
MIT License

Copyright (c) 2025 Corey Haines

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
